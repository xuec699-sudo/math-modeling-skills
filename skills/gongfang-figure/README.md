# 科研工坊绘图 · 三合一完整版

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

共44个模板入口、9个辅助工具入口。默认宋体 / Times New Roman、四边框、内向刻度，输出600 dpi PNG；各图按真实数据选择布局。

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

> 使用 $gongfang-figure 绘制这份科研数据，按数据选择合适图型，采用确认版风格，输出600 dpi PNG。

```bash
python scripts/gongfang.py list
python scripts/gongfang.py prepare dumbbell-slope --project ./my-figure-project
python scripts/gongfang.py tool palette-audit -- --help
```

模板需接入本研究的真实数据、标签和公式；不得将内置演示数据作为论文结果。误差条、区间和显著性标注需有真实依据。

## 确认版示例

![比较图示例](preview.png)

示例只用于展示设计，不作为新研究的数据。

## 完整性与来源

`package-manifest.json`记录ZIP的SHA-256、文件数量和版本。压缩包内保留全部原始脚本、模块说明、参考资料和来源/哈希记录；这是个人本地整合版，不是科研工坊官方服务。各来源组件保留其原始声明。

44个模板已完成准备和导入检查，9个辅助工具入口已检查，并有代表性的真实数据与框架图渲染验证；并不表示所有模板已对任意数据完成验证。
