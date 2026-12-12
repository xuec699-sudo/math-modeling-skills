# 科研工坊绘图 · 原版模板复刻

这是 `gongfang-figure` 的完整可安装技能包，整合科研结果图、科学可视化和图型模板三个模块，并包含框架图所需引擎。

## 下载

**[下载完整技能包 gongfang-figure.zip](gongfang-figure.zip)**

请下载并解压此 ZIP，而不是只复制本页文字。压缩包内含一个完整的 `gongfang-figure/` 文件夹。

## 包含能力

| 模块 | 内容 |
| --- | --- |
| 科研结果图 | 选图、比较逻辑、多面板组织、数据检查与4个组图模板 |
| 科学可视化 | 配色、版式、可编辑示意图、图片元数据与导出检查 |
| 图型模板 | 38种模板，包括森林图、云雨图、敏感性图、桑基图、ROC与热图等 |
| 框架图引擎 | 结构/公式/真实数据小图，以及2个框架图模板 |

共44个模板入口、9个辅助工具入口。默认`app`模式保留科研工坊各模板原有的配色、布局和导出设置；先前确认的600 dpi风格可通过`--mode confirmed`选择。

2026-12-12使用科研工坊安装版的原始脚本和绘图引擎逐一对照，44/44种内置模板的演示PNG逐像素一致。核验记录在压缩包内的`references/app-parity-validation.json`，复核脚本为`scripts/verify_app_parity.py`。这项核验针对相同演示输入和运行环境；接入新数据后仍需逐图核对。

## 安装

1. 下载上面的 ZIP 并解压。
2. 把 `gongfang-figure/` 文件夹放到：
   - Windows：`%USERPROFILE%\.codex\skills\gongfang-figure\`
   - macOS / Linux：`~/.codex/skills/gongfang-figure/`
3. 在该技能文件夹中安装依赖并检查：

```bash
python -m pip install -r requirements.txt
python scripts/gongfang.py doctor
```

使用Python 3.10或更高版本，宋体和Times New Roman需由操作系统提供。新对话中使用该skill，必要时让Codex先读取它的SKILL.md。

## 调用示例

> 使用 $gongfang-figure 绘制这份科研数据，按数据选择合适图型，采用科研工坊原版模板效果。

```bash
python scripts/gongfang.py list
python scripts/gongfang.py prepare dumbbell-slope --project ./my-figure-project
python scripts/gongfang.py prepare dumbbell-slope --project ./my-confirmed-project --mode confirmed
python scripts/gongfang.py tool palette-audit -- --help
```

模板需接入本研究的真实数据、标签和公式；不得将内置演示数据作为论文结果。误差条、区间和显著性标注需有真实依据。

## 先前确认版示例

![比较图示例](preview.png)

示例只用于展示设计，不作为新研究的数据。

## 完整性与来源

`package-manifest.json`记录ZIP的SHA-256、文件数量和版本。压缩包内保留全部原始脚本、模块说明、参考资料和来源/哈希记录；这是个人本地整合版，不是科研工坊官方服务。各来源组件保留其原始声明。

44个内置模板的原版演示输出已完成逐像素对照。普通散点和小提琴代码片段可参考压缩包内的`modules/scientific-visualization/references/matplotlib_examples.md`；这些片段不计入44个可直接运行模板的核验。真实任务需替换演示数据和研究标签，并根据其统计含义检查成图。
