# 佣兵 AI 0.13 实机证据归档

[游戏提交 b3f180f434e](https://github.com/FlashNightModReborn/CrazyFlashNight/commit/b3f180f434e1414a76543e07ff19793026f03e51) · [主仓实验说明](https://github.com/FlashNightModReborn/CrazyFlashNight/blob/b3f180f434e1414a76543e07ff19793026f03e51/docs/reports/mercenary-ai-013-2026-12-14.md) · [下载全部附件](https://github.com/FlashNightModReborn/cf7-evidence/releases/tag/mercenary-ai-20261214-v013)

**内战有改善信号，单佣刷关没有稳定提升。** 最终策略对 0.9 的同体换边测试共 32 场，16 胜、10 负、3 平、3 超时。单佣主测 36 组中，0.9 通过 14 组，0.13 通过 13 组。三图主测和额外复跑、双佣共用基线，每版的 47 对已包含 36 对主测。技术失败与战斗失败单列。

斗兽和关卡记录均来自合入上游前的隔离实验。基线 e217fee450c，最终实机对照为 q13g2 和 t13l2。主仓以更新后的源码重编三包并核验技能目录、配置和时序，未在重编产物上重跑整套矩阵。该记录不代表正式运行时部署或虎妙专用 AI 的总体验收。

|附件|用途|
|---|---|
|[mercenary-ai-0.13-evidence.zip](https://github.com/FlashNightModReborn/cf7-evidence/releases/download/mercenary-ai-20261214-v013/mercenary-ai-0.13-evidence.zip)|合并前的开发证据与离线复核脚本|
|[manifest.json](https://github.com/FlashNightModReborn/cf7-evidence/releases/download/mercenary-ai-20261214-v013/manifest.json)|逐件 SHA-256、大小和用途|
|[combos.html](https://github.com/FlashNightModReborn/cf7-evidence/releases/download/mercenary-ai-20261214-v013/combos.html)|突进、短招与撤步采样|
|[stages.html](https://github.com/FlashNightModReborn/cf7-evidence/releases/download/mercenary-ai-20261214-v013/stages.html)|同关卡同构筑 47 对比较|
|[integration.json](https://github.com/FlashNightModReborn/cf7-evidence/releases/download/mercenary-ai-20261214-v013/integration.json)|合入后重编与验证边界|
|[SHA256SUMS.txt](https://github.com/FlashNightModReborn/cf7-evidence/releases/download/mercenary-ai-20261214-v013/SHA256SUMS.txt)|Release 附件摘要|

下载 HTML 后可直接离线查看。解压证据包，在解压得到的 mercenary-ai-0.13 目录下运行 python -B -X utf8 verify.py。命令只读审核归档，不连接游戏或主机。

## 推送后复核

首次原生审计发现技能目录工作流缺少策略登记。[后续提交 b143b4ec98b](https://github.com/FlashNightModReborn/CrazyFlashNight/commit/b143b4ec98b447326601dc71d7e4be3cae6ef5d6) 仅更新 config/build/runtime-inputs.v2.json，三包及本页附件摘要均未变化。合并前上游 275fa48ad79 到最终提交的本机审计结果为 source-ahead，部署字节未变化。最终提交的 [Runtime native audit](https://github.com/FlashNightModReborn/CrazyFlashNight/actions/runs/49306059338) 和 [Path budget](https://github.com/FlashNightModReborn/CrazyFlashNight/actions/runs/49306058887) 通过。6 个发布附件均重新下载并核对 SHA-256。
