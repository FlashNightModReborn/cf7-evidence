"""Python 3.9+. Check hashes and recalculate per-room observations from the sanitized trace."""
from collections import Counter
from pathlib import Path
import hashlib, json, csv
here=Path(__file__).resolve().parent
def need(ok,msg):
    if not ok:raise ValueError(msg)
def summarize(rows,valid):
    if not valid:
        last=rows[-1]
        need(last['heroPress']=='1' or last['heroShot']=='1','unexpected technical stop')
        return {'excluded':True,'frame':int(last['frame']),'room':int(last['room']),
            'heroPress':int(last['heroPress']),'heroShot':int(last['heroShot']),'heroMask':int(last['heroMask']),
            'heroState':last['heroState'],'sampleCount':len(rows)}
    rooms={}
    after=[]
    born=[]
    for r in rows:
        need(r['heroAttached']=='0' and r['orphanTicks']=='0','player takeover or orphan update')
        if r['step'] in ('settlement','tiger-after-return') and r['combat']=='0' and r['present']=='1':
            after.append(r)
        if r['step']!='stage' or r['combat']!='1' or r['admitted']!='1' or int(r['room'])<1:continue
        k=r['room']
        rooms.setdefault(k,[])
        if r['hp'] and float(r['hp'])>0 and r['state']:rooms[k].append(r)
    need(after and rooms,'missing proof')
    end=after[-1]
    tail={k:int(end[k]) for k in ('births','ends','clean','oldDestroyed','orphanTicks','ticks')}
    need(tail['births']==tail['ends']==tail['clean']>0,'unbalanced lifecycle')
    out=[]
    for k,s in rooms.items():
        if not s:continue
        def correct(r):
            return all(r[m]=='1' for m in ('merc','ally','owner','unarmed','brain','machine','dataOwner','aiOwner','liveOwner')) and (
                r['uid']=='5652' and r['level']=='52' and r['name']=='虎妙' and r['control']=='-1' and r['controlTarget']=='0'
                and r['faction']=='ally' and r['helmet']=='真猫妖头套' and r['mode']=='空手' and r['zRange']=='20'
                and int(r['skillCount'])==24 and int(r['created'])==1 and int(r['created'])+int(r['reused'])==int(r['init']))
        ok=[r for r in s if correct(r)]
        need(len(ok)==len(s),'identity mismatch room '+k)
        moves=[r for r in ok if r['state'] in ('技能','战技','空手攻击','空手攻击1')]
        first=moves[0] if moves else None
        out.append(dict(room=int(k),samples=len(s),confirmed=len(ok),live=sum(r['paused']=='0' and r['foes']=='1' for r in ok),
            firstFrame=int(ok[0]['frame']),lastFrame=int(ok[-1]['frame']),initFrames=sorted(set(int(r['firstInit']) for r in ok)),
            maxInit=max(int(r['init']) for r in ok),minObservedHp=min(float(r['hp'])for r in ok),
            maxHp=max(float(r['maxHp'])for r in ok),states=dict(Counter(r['state']for r in ok)),
            skillSamples=dict(Counter(r['skill']for r in ok if r['skill'])),
            firstActionSample=None if not first else dict(frame=int(first['frame']),fromInit=int(first['frame'])-int(first['firstInit']),state=first['state'],skill=first['skill'])))
    return dict(rooms=out,totals={k:sum(x[k]for x in out)for k in ('samples','confirmed','live')},after=tail,returnSamples=len(after))
def read_trace(f):
    with f.open('r',encoding='utf-8-sig',newline='')as source:return list(csv.DictReader(source))
if __name__=='__main__':
    for row in (here/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        h,name=row.split('  ',1)
        need(Path(name).name==name and '/' not in name and '\\' not in name,'path')
        need(hashlib.sha256((here/name).read_bytes()).hexdigest()==h,name)
    meta=json.loads((here/'receipt.json').read_bytes())
    for case in meta['cases']:
        name=case['trace']
        need(Path(name).name==name and name.endswith('.csv'),'trace name')
        x=summarize(read_trace(here/name),case['result']['verified'])
        need(x==case['observation'],'different summaries '+name)
        print(name,x['totals'] if 'totals' in x else x,x.get('after',''))
    print('OK')
