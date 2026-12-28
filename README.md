<h1 align="center">Awesome-Code-to-Image</h1>
<p align="center">
  <b>Code-driven image generation and editing · 代码生图与编辑资源精选</b>
</p>
<p align="center">
  <a href="https://github.com/leeguandong/Awesome-Code-to-Image/stargazers"><img src="https://img.shields.io/github/stars/leeguandong/Awesome-Code-to-Image.svg?style=popout-square" alt="GitHub stars"></a>
  <a href="https://github.com/leeguandong/Awesome-Code-to-Image/issues"><img src="https://img.shields.io/github/issues/leeguandong/Awesome-Code-to-Image.svg?style=popout-square" alt="GitHub issues"></a>
  <a href="https://github.com/leeguandong/Awesome-Code-to-Image/forks"><img src="https://img.shields.io/github/forks/leeguandong/Awesome-Code-to-Image.svg?style=popout-square" alt="GitHub forks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-blue.svg" alt="Apache 2.0"></a>
</p>

> A curated list of papers, models, datasets and benchmarks for making and editing images with executable programs. Follow the code from prompt to render, or from a reference image back to editable objects.

[![同一座雪山、湖面与帆船，在清晨、正午和傍晚呈现三种光色](examples/lake.svg)](examples/lake.py)

**一段程序，三种光线。** [打开源码](examples/lake.py)可以看到，三幅图共用山脊、树林和帆船的几何形状，只改变配色、太阳和倒影的位置。运行 `python3 examples/lake.py` 即可重绘。示例由手写代码生成，方便直接试改。

[三条研究路线与实测](docs/tracks.md) · [论文目录](#catalog) · [模型与数据](#data) · [渲染工具](#tools) · [相关清单](#related) · [CSV](data/papers.csv) · [研究笔记 · 2026-12-27](docs/research/2026-12-27.md)

## 三条研究路线 / Research tracks

| 路线 | 最终交付 | 从这里开始 |
| --- | --- | --- |
| [程序直接生图](docs/tracks.md#direct) | 可重复渲染的程序和成图 | 用 CVI 验证存档程序能否逐像素重放，比较 Pictor 和 MaLiang 的反馈方式。 |
| [代码与扩散模型协同](docs/tracks.md#hybrid) | 可调的草图、条件图或像素修改，以及最终图像 | 对比 CAGE、Vec2Pix 与 Code as Pixels 的控制位置，区分纯代码输出与生成模型融合。 |
| [可编辑图像生成](docs/tracks.md#editable) | 可单独操作的对象、图层或连接关系 | 移动一个对象，检查原位置和依赖关系。看下面这个例子。 |

[![左图是共同初稿。缆车右移后，中图保留完整太阳，右图露出底层缺口。](examples/occlusion.svg)](docs/tracks.md#editable)

两份 SVG 起初渲染得完全一样。把缆车右移后，一份露出完整的太阳，另一份缺了 **2,520 个像素**。[查看手写对照示例](examples/occlusion.py) · [复现步骤与验证范围](docs/tracks.md#editable)

## 怎样选第一篇 / Start here

**Code-to-Image** 研究怎样用可执行的程序或可渲染的图形描述来画图。选方法时先问一个问题，改完代码重新渲染，能得到最终图、用于控制构图的草稿，还是参考图的重建版本？

| 你的目标 | 推荐起点 | 先检查什么 |
| --- | --- | --- |
| 给一句话，让模型写程序直接画图 | [Pictor](https://codeimagegen.github.io/) · [GenByCode](https://arxiv.org/abs/2612.18142) | 保存程序后能否重新画出同一张图？ |
| 交付还能改的图标或插画 | [IntroSVG](https://github.com/gitcat-404/IntroSVG) · [OmniSVG](https://github.com/OmniSVG/OmniSVG) | 能否单独移动对象、修改颜色？ |
| 把论文方法画成图，或把草稿变成论文插图 | [FigArchitect](https://github.com/SGYSY/FigArchitect) · [DeTikZify](https://github.com/potamides/DeTikZify) | 连线端点、箭头方向、公式和标签是否正确？ |
| 按数据画图，或按图表反推代码 | [MatPlotAgent](https://github.com/thunlp/MatPlotAgent) · [ChartCoder](https://github.com/thunlp/ChartCoder) | 修改一个数据值后，刻度、图例和标注是否同步变化？ |
| 精确摆放对象，再生成材质与光影 | [GenClaw](https://github.com/yejy53/GenClaw) · [Code as Pixels](https://github.com/Hongyang-Du/code_as_pixels) | 对照程序草图和成图，数量、位置和文字保留了多少？ |
| 把已有图片变成可编辑文件 | [Unlimited SVG](https://huggingface.co/baidu/Unlimited-SVG) · [DrawAI](https://github.com/Renaissance-Mind/DrawAI) | 放大后是否清晰？文字、线条和图片能否分别选中？ |

**收录范围** · 程序要实际参与绘制、排版或修改图像。将图像转回代码的工作按重建任务标注，页面与三维场景只看静态出图环节。源码美化截图工具、单纯调用生图 API 的脚本、只把离散图像 token 称为 code 的生成器不进入主表。

<a id="catalog"></a>

## 论文目录 / Papers

点工作名称打开论文。日期取 arXiv 首版月份，完整标题和日期可在 [CSV](data/papers.csv) 中检索。**仓库**链接指向作者提供实现或评测材料的仓库，**项目**包含演示或说明页。**—** 表示本表暂未确认其他公开入口。资源链接不代表已经复现实验。

<!-- catalog:start -->

**77 篇论文 · 49 个仓库链接 · 17 个模型链接 · 26 个数据链接**

[程序绘图](#draw) · [矢量图形](#svg) · [科研图示](#figures) · [数据可视化](#charts) · [海报与页面设计](#design) · [程序草图与生成模型](#hybrid) · [重建与编辑](#edit) · [基准与评价方法](#eval)

<a id="draw"></a>

### 1. 程序绘图 / Programmatic drawing

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[GenByCode](https://arxiv.org/abs/2612.18142)** | 2026-12 | 文本、多轮指令 → 绘图程序 | DrawTrace 组合多种绘图方式，由独立的视觉评审检查成图。EaselBench 用 1,000 个任务对照编程智能体与生图模型。 | — |
| **[CVI](https://arxiv.org/abs/2612.14575)** | 2026-12 | 文本或图像 → Python 画笔指令 | 让模型编写独立程序，在固定画布上计算像素和绘制图形。作者给出了能在 CPU 上重放的几何图案。 | [仓库](https://github.com/River-Zhang/cvi-base-harness) · [数据](https://huggingface.co/datasets/RiverZ/CVI-Bench) · [项目](https://river-zhang.github.io/code-native-visual-intelligence/) |
| **[Pictor / CIG](https://arxiv.org/abs/2612.02434)** | 2026-12 | 文本 → JavaScript | Chrome 在空白画布上执行程序。比较奖励模型只看图、只读程序和同时看两者时的差异。 | [仓库](https://github.com/CodeImageGen/CodeImageGen) · [模型](https://huggingface.co/CodeImageGen/Pictor-27B) · [数据](https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k) · [项目](https://codeimagegen.github.io/) |
| **[CodeArtist](https://arxiv.org/abs/2611.38908)** | 2026-11 | 风格参考 → Python 绘画模块 | 把调色板、笔触和纹理写成可复用的函数。换场景时可以沿用同一套画法。 | — |
| **[MaLiang-Harness](https://arxiv.org/abs/2609.34309)** | 2026-09 | 文本与修订指令 → Canvas / SVG 等 | 把程序、素材、渲染证据与修订版本绑定。这里看静态图像任务，区分执行成功和构图正确。 | [仓库](https://github.com/gulucaptain/MaLiang-Harness) |
| **[SketchAgent](https://arxiv.org/abs/2411.17673)** | 2024-11 | 对话 → 笔画序列 | 用简明的绘画语言逐笔构造草图，允许人在中途补画或要求模型修改已有内容。 | [仓库](https://github.com/yael-vinker/sketchagent) |
| **[Spellburst](https://arxiv.org/abs/2308.03921)** | 2023-08 | 自然语言 ↔ 创意编程 | 用节点保留创作分支，允许在提示词、参数控件和手写代码之间切换，适合比较同一构图的多个版本。 | — |
| **[SPIRAL](https://arxiv.org/abs/1804.01118)** | 2018-04 | 生成策略 → 图形引擎指令 | 以判别器的反馈训练绘图策略，探索没有成对程序标注时如何学会按步骤作画。 | [仓库](https://github.com/google-deepmind/spiral) |

<a id="svg"></a>

### 2. 矢量图形 / SVG generation

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[Qwen-SVG · CodeImage](https://arxiv.org/abs/2612.15631)** | 2026-12 | 视觉内容 → SVG 路径与渐变 | 只看静态图像分支。轮廓和颜色由独立参数控制，文字可保留为字符或转成轮廓。 | [项目](https://github.com/QwenLM/Qwen-SVG) |
| **[Render-in-the-Loop](https://arxiv.org/abs/2604.20730)** | 2026-04 | 文本或图像 → SVG | 每次画出一部分就渲染当前画布，让模型在决定下一条路径时看到已有对象和遮挡。 | — |
| **[HiVG](https://arxiv.org/abs/2604.05072)** | 2026-04 | SVG 源码 ↔ 分层符号序列 | 将命令和参数组合成有几何约束的单元。比较压缩前后的序列长度、可解析性和重绘误差。 | [仓库](https://github.com/ximinng/HiVG) · [模型](https://huggingface.co/xingxm/HiVG-3B-Base) |
| **[IntroSVG](https://arxiv.org/abs/2603.09312)** | 2026-03 | 文本 → SVG → 修订版 SVG | 同一个视觉语言模型先画图，再看渲染结果写反馈和修改代码，可对照初稿与多轮结果。 | [仓库](https://github.com/gitcat-404/IntroSVG) · [模型](https://huggingface.co/gitcat404/IntroSVG-Qwen2.5-VL-7B) · [数据](https://huggingface.co/datasets/gitcat404/IntroSVG-train) |
| **[InternSVG](https://arxiv.org/abs/2510.11341)** | 2025-10 | 文本、图像或 SVG → SVG | 把生成、编辑和理解放在同一套任务中。用 SAgoge 训练，另有 SArena 评测。 | [仓库](https://github.com/hmwang2002/InternSVG) · [模型](https://huggingface.co/InternSVG/InternSVG-8B) · [数据](https://huggingface.co/datasets/InternSVG/SAgoge) |
| **[SGP-RL](https://arxiv.org/abs/2509.05208)** | 2025-09 | 文本 → SVG 程序 | 先检查输出能否渲染，再用视觉编码器衡量内容。SGP-GenBench 分开测试属性绑定、相对位置和计数。 | [仓库](https://github.com/Sphere-AI-Lab/SGP-RL) · [模型](https://huggingface.co/SphereLab/SGP-RL) · [数据](https://huggingface.co/datasets/SphereLab/SGP-Object) |
| **[SVGen](https://arxiv.org/abs/2508.09168)** | 2025-08 | 文本 → SVG 源码 | 用 SVG-1M 中的图文对训练模型，结合分阶段训练与强化学习。可对照使用渲染反馈的 IntroSVG。 | [仓库](https://github.com/gitcat-404/SVGen) · [模型](https://huggingface.co/gitcat-404/SVGen-Qwen2.5-Coder-7B-Instruct) · [数据](https://huggingface.co/datasets/gitcat-404/SVG-1M-Json) |
| **[OmniSVG](https://arxiv.org/abs/2504.06263)** | 2025-04 | 文本或图像 → SVG | 把命令与坐标编码为离散序列，覆盖图标与复杂插画。权重链接指向 1.1 版。 | [仓库](https://github.com/OmniSVG/OmniSVG) · [模型](https://huggingface.co/OmniSVG/OmniSVG1.1_8B) · [数据](https://huggingface.co/datasets/OmniSVG/MMSVG-Illustration) |
| **[Chat2SVG](https://arxiv.org/abs/2411.16602)** | 2024-11 | 文本 → 几何模板 → SVG | 语言模型先安排基本图元，再用扩散先验优化路径和控制点。交付物仍是矢量图。 | [仓库](https://github.com/kingnobro/chat2svg) |
| **[SVGDreamer](https://arxiv.org/abs/2312.16476)** | 2023-12 | 文本 → 路径与颜色 | 分开处理前景与背景，用分数蒸馏优化控制点和颜色，可与直接预测 SVG 序列的方法对照。 | [仓库](https://github.com/ximinng/SVGDreamer) |
| **[VectorFusion](https://arxiv.org/abs/2211.11319)** | 2022-11 | 文本 → 可优化路径 → SVG | 让像素扩散模型给可微渲染器提供优化信号，直接更新路径。可从采样图初始化，最终导出矢量图。 | [项目](https://ajayj.com/vectorfusion) |

<a id="figures"></a>

### 3. 科研图示 / Scientific figures

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[FigArchitect](https://arxiv.org/abs/2612.16979)** | 2026-12 | 科研文本 → SVG | 先规划区域和关系，再分别生成文字、图表和图形。依据预览修改局部，保留可单独选择的组件。 | [仓库](https://github.com/SGYSY/FigArchitect) |
| **[FigTree](https://arxiv.org/abs/2609.01006)** | 2026-09 | 论文 → SVG | 递归拆分版面，为子图各写一段短程序，再组装并检查跨区域的连接与位置。 | [仓库](https://github.com/yepengliu/FigTree) |
| **[Crafter / CraftEditor](https://arxiv.org/abs/2605.30611)** | 2026-05 | 科研素材 → 位图 → SVG | Crafter 生成和评审插图，CraftEditor 将位图转成 SVG。后者另需 SAM3 服务，适合检查生成与重建各自的误差。 | [仓库](https://github.com/HaozheZhao/Crafter) · [数据](https://huggingface.co/datasets/BleachNick/CraftBench) |
| **[OmniDiagram](https://arxiv.org/abs/2604.05514)** | 2026-04 | 多种图示任务 → 图示代码 | 对渲染结果提出针对结构的问题，以答案指导训练。这里提供 7B 强化学习权重和训练集。 | [仓库](https://github.com/Haoyue-Yang/OmniDiagram) · [模型](https://huggingface.co/Y36521478Y/omnidiagram_7B_rl) · [数据](https://huggingface.co/datasets/Y36521478Y/omnidiagram_train_rl) |
| **[AutoFigure](https://arxiv.org/abs/2602.03828)** | 2026-02 | 科研长文 → SVG / mxGraph XML | 先提取和组织论文内容，再规划、渲染与修订图示。仓库列出两种输出格式，可按后续编辑工具选择。 | [仓库](https://github.com/ResearAI/AutoFigure) · [数据](https://huggingface.co/datasets/WestlakeNLP/FigureBench) |
| **[ImgCoder / SciGenBench](https://arxiv.org/abs/2601.17027)** | 2026-01 | 科学问题 → Python 或 TikZ | 先理解科学关系并规划绘法，再编程渲染。SciGenBench 关注图中的信息能否支持下游推理。 | [仓库](https://github.com/SciGenBench/SciGenBench) |
| **[DeTikZify](https://arxiv.org/abs/2405.15306)** | 2024-05 | 草图或原图 → TikZ | 从草图恢复可编译的绘图程序，利用树搜索比较候选渲染与参考图。 | [仓库](https://github.com/potamides/DeTikZify) · [模型](https://huggingface.co/nllg/detikzify-v2-8b) · [数据](https://huggingface.co/datasets/nllg/datikz-v2) |
| **[AutomaTikZ](https://arxiv.org/abs/2310.00367)** | 2023-09 | 文本 → TikZ | 直接根据描述生成可编译的科研插图，适合观察节点、连线和数学符号如何转为绘图命令。 | [仓库](https://github.com/potamides/AutomaTikZ) |

<a id="charts"></a>

### 4. 数据可视化 / Charts and data

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[VisCoder2](https://arxiv.org/abs/2510.23642)** | 2025-10 | 绘图需求 → 多语言绘图代码 | 跨 Python、Vega-Lite 等表示生成并调试图表，可用 VisPlotBench 分别比较首次执行与修复效果。 | [仓库](https://github.com/TIGER-AI-Lab/VisCoder2) · [数据](https://huggingface.co/datasets/TIGER-Lab/VisCode-Multi-679K) |
| **[MatPlotAgent](https://arxiv.org/abs/2402.11453)** | 2024-02 | 数据与指令 → Python | 把需求解析、运行报错修复和看图纠错分开，适合诊断代码运行成功但坐标轴画错的问题。 | [仓库](https://github.com/thunlp/MatPlotAgent) |
| **[LIDA](https://arxiv.org/abs/2303.02927)** | 2023-03 | 数据 → 目标 → 绘图程序 | 先概括数据并提出分析目标，再生成和执行可视化代码。适合研究图表选择与实现之间的关系。 | [仓库](https://github.com/microsoft/lida) |
| **[Data2Vis](https://arxiv.org/abs/1804.03126)** | 2018-04 | 表格 → Vega-Lite | 将数据到图表规格视作序列翻译。可以直接检查数据字段映射到了哪个视觉通道。 | [仓库](https://github.com/victordibia/data2vis) |

<a id="design"></a>

### 5. 海报与页面设计 / Visual design

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[Nemotron-Labs-VisionCode](https://arxiv.org/abs/2611.31358)** | 2026-11 | 多模态指令 → 可渲染代码 | 只收录 VisualCreation 中处理矢量图、文档和网页的结构化分支。离散图像 token 分支另计。 | — |
| **[Editable Visual Design](https://arxiv.org/abs/2609.04034)** | 2026-09 | 需求与素材 → HTML/CSS | 按需生成独立素材，以原生网页代码排版。可分别调整文字、位置和素材，检查重渲染后的版面。 | [仓库](https://github.com/yejy53/Editable-Design) |
| **[DeepSlides](https://arxiv.org/abs/2605.26451)** | 2026-04 | 内容 → 页面设计 → PPTX | 先决定单页的视觉设计，再用代码构建幻灯片。这里关注静态页面的排版和对象。 | [仓库](https://github.com/sxswz213/DeepSlides) |

<a id="hybrid"></a>

### 6. 程序草图与生成模型 / Code-guided synthesis

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[VisCode](https://arxiv.org/abs/2612.32791)** | 2026-12 | 生成草图 → SVG → 图像 | 从初始图像提取视觉先验，改写 SVG 构图，用参考特征引导去噪。可对比结构和最终材质。 | — |
| **[Code as Pixels](https://arxiv.org/abs/2612.17346)** | 2026-12 | 指令或参考图 → Python → 像素 | 用 Python 修补像素草稿，再用 Flow 模型融合。仓库也提供直接交付像素的 code_only 路径。 | [仓库](https://github.com/Hongyang-Du/code_as_pixels) · [数据](https://huggingface.co/datasets/Hongyang-Du/code-as-pixels) · [项目](https://hongyang-du.github.io/code_as_pixels/) |
| **[Code-As-Policy](https://arxiv.org/abs/2612.06940)** | 2026-12 | 场景状态与变化 → 程序草稿 | 将物体的位置、数量及变化写进程序，用渲染结果引导生成或编辑。可以分开检查定位、评审和修改。 | — |
| **[MAGPIE](https://arxiv.org/abs/2611.32462)** | 2026-11 | 多参考图 → Blender → 图像 | 用代理场景显式放置各个参考对象，调整相机和空间关系，再将渲染图交给图像生成器。 | — |
| **[GenClaw](https://arxiv.org/abs/2605.30248)** | 2026-05 | 文本 → SVG / HTML / Three.js → 图像 | 先构建可执行草图，用渲染结果控制构图和文字位置，最后调用图像模型完成外观。 | [仓库](https://github.com/yejy53/GenClaw) |
| **[CAGE](https://arxiv.org/abs/2604.09691)** | 2026-04 | 教学描述 → 程序图 → ControlNet | 先执行程序绘制包含标签的教学图，再用条件扩散改善外观。可逐项比较美化前后的标签和几何结构。 | — |
| **[CoCo](https://arxiv.org/abs/2603.08652)** | 2026-03 | 文本 → 程序预览 → 图像 | 先执行布局程序得到确定的预览，再让图像编辑模型细化细节。可检查稀有概念和密集文字的布局。 | — |
| **[Vec2Pix](https://arxiv.org/abs/2602.14443)** | 2026-02 | 分层 SVG → 生成图像 | 用简化的矢量图控制对象形状、颜色和语义，并预测初始噪声。改动某一层后可检查成图能否保留其余对象。 | [项目](https://guolanqing.github.io/Vec2Pix/) |
| **[Pro-DG](https://arxiv.org/abs/2504.01571)** | 2025-04 | 建筑立面 → 程序化规则 → 控制图 | 从立面和分割图恢复楼层与窗格的层次关系。通过复制楼层、重排窗户生成控制图，再由 ControlNet 引导合成。 | — |

<a id="edit"></a>

### 7. 重建与编辑 / Reconstruction and editing

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[Unlimited SVG](https://arxiv.org/abs/2612.24780)** | 2026-12 | 参考图 → SVG | 将位图重绘为矢量表示。论文还给出覆盖 15 类图像的 Unlimited SVG Bench，可检查细节保留。 | [模型](https://huggingface.co/baidu/Unlimited-SVG) |
| **[StruC](https://arxiv.org/abs/2612.15910)** | 2026-12 | 位图 → 分层轮廓 → SVG | 分别恢复绘制顺序、轮廓区域与局部几何，支持开放描边、封闭形状和复合填充。 | [项目](https://mingrui-zhao.github.io/StruC/) |
| **[GroundedPPT](https://arxiv.org/abs/2612.06764)** | 2026-12 | 幻灯片图像 → 原生 PPTX | 先恢复包含关系、连接点与层级。逐个隐藏对象观察渲染变化，缩小修复范围并保护其他区域。 | — |
| **[Pixel2Primitives](https://arxiv.org/abs/2612.05044)** | 2026-12 | 科研位图 → 原生 PPTX 图元 | 将轮廓和连接线分解成部件、路径与采样点，再拟合成可调整的曲线和图元。可检查箭头是否还能独立修改。 | — |
| **[Who Drew That Pixel?](https://arxiv.org/abs/2612.00307)** | 2026-11 | 渲染区域 → SVG / TikZ / HTML 语句 | 将局部误差追溯到具体代码，既能给训练分配反馈，也能帮助智能体缩小修改范围。 | [仓库](https://github.com/render-attribution/render-attribution) |
| **[CodingDINO](https://arxiv.org/abs/2611.40817)** | 2026-11 | 参考图 → SVG / HTML / 三维程序 | 反复执行生成的程序并比对观察结果，从重建反馈中学习。这里只关注静态图像分支。 | [仓库](https://github.com/Skywalker-yqz/CodingDINO) · [模型](https://huggingface.co/Skywalker0410/CodingDINO) |
| **[Underdraw](https://arxiv.org/abs/2611.36075)** | 2026-11 | 可见轮廓 → 补全或保留原曲线 | 预测被前景遮住的路径，也允许保留原状。移开遮挡物后检查轮廓是否完整，以及真实缺口是否被误填。 | — |
| **[Lang-SVG](https://arxiv.org/abs/2611.15941)** | 2026-11 | 位图 → 带语义层级的 SVG | 用父子节点组织对象与部件，为节点添加语义名称。可分别检查整组移动和局部改色。 | [项目](https://xiliu8006.github.io/Lang-SVG/) |
| **[Back2Struct](https://arxiv.org/abs/2609.37016)** | 2026-09 | 结构图 → SVG / XML | 恢复文字、几何图形、连接关系与布局。训练奖励同时考虑可编译性、代码长度和重绘结果。 | — |
| **[VectorHarness](https://arxiv.org/abs/2609.13294)** | 2026-09 | 科研图 → 可编辑对象 | 为公式、图表、连接线和照片选择不同表示。评测包含位图替代比例、能否执行编辑和关系是否保留。 | — |
| **[MM-SVGEdit](https://arxiv.org/abs/2609.06116)** | 2026-09 | 指令或交互 → 修改 SVG | 先定位 UI 中要改的元素，再执行修改。支持语言要求和鼠标、键盘操作。 | — |
| **[EdiTikZ](https://arxiv.org/abs/2609.01409)** | 2026-09 | 科研插图与修订要求 → TikZ | 从真实版本变化中提取编辑样本，同时学习重建和按指令修改。可用同一组修订前后图核对改动。 | [仓库](https://github.com/NL2G/EdiTikZ) · [模型](https://huggingface.co/nllg/EdiTikZ-4B-RL) · [数据](https://huggingface.co/datasets/nllg/DaEdiTikZ) |
| **[DrawAI](https://arxiv.org/abs/2608.00548)** | 2026-08 | 位图 → SVG / PPTX | 先解析内容与结构，再通过编程和渲染反复校正。分别检查视觉还原和对象可编辑性。数据链接为 Lite 版。 | [仓库](https://github.com/Renaissance-Mind/DrawAI) · [数据](https://huggingface.co/datasets/caopu/DrawAI-Bench-Lite) |
| **[VFIG](https://arxiv.org/abs/2603.24575)** | 2026-03 | 论文图示 → SVG | 从简到繁学习图示重建，并使用渲染奖励。VFIG-Bench 关注断开的连线和错放的箭头等结构错误。 | [仓库](https://github.com/RAIVNLab/VFig) · [模型](https://huggingface.co/XunmeiLiu/VFIG-4B) · [数据](https://huggingface.co/datasets/QijiaHe/VFIG-Data) |
| **[APEX](https://arxiv.org/abs/2601.04794)** | 2026-01 | 海报和指令 → 修改 PPTX | 把海报解析成可操作的对象，通过编辑 API 调整内容和布局，再检查改动。 | [仓库](https://github.com/Breesiu/APEX) |
| **[SliDer](https://arxiv.org/abs/2511.13478)** | 2025-11 | 幻灯片截图 → SVG | 从整页截图恢复独立文字与图像对象，保留高层结构。作者提供了 slide2svg 数据。 | [数据](https://huggingface.co/datasets/ahazimeh/slide2svg) · [项目](https://github.com/adamhazimeh/SliDer) |
| **[LayerPeeler](https://arxiv.org/abs/2505.23740)** | 2025-05 | 位图 → 分层矢量图 | 逐层剥离最上方的对象并恢复底下被遮住的内容。移动前景可以检查底层路径的完整性。 | [仓库](https://github.com/kingnobro/LayerPeeler) · [模型](https://huggingface.co/kingno/LayerPeeler) |
| **[ChartCoder](https://arxiv.org/abs/2501.06598)** | 2025-01 | 图表图像 → 绘图代码 | 分段生成绘图代码，重点观察重绘时的数值、样式和图表细节。 | [仓库](https://github.com/thunlp/ChartCoder) · [模型](https://huggingface.co/xxxllz/ChartCoder) · [数据](https://huggingface.co/datasets/xxxllz/Chart2Code-160k) |
| **[StarVector](https://arxiv.org/abs/2312.11556)** | 2023-12 | 参考图 → SVG 源码 | 直接预测椭圆、多边形和文本等原生图元，便于检查输出是否保留了有意义的对象。 | [仓库](https://github.com/joanrod/star-vector) · [模型](https://huggingface.co/starvector/starvector-8b-im2svg) · [数据](https://huggingface.co/datasets/starvector/svg-stack) |
| **[Learning to Infer Graphics Programs](https://arxiv.org/abs/1707.09627)** | 2017-07 | 手绘图 → LaTeX 绘图子集 | 从重复图形恢复带变量和循环的程序。可以修改重复次数，检验模型是否学到了生成规则。 | — |

<a id="eval"></a>

### 8. 基准与评价方法 / Benchmarks and metrics

| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |
| --- | --- | --- | --- | --- |
| **[SVGFaith](https://arxiv.org/abs/2611.06048)** | 2026-11 | 文本与 SVG 渲染图 | 把提示拆成有依赖关系的视觉条件，检查评测器能否从成对样本中选出更符合描述的一项。 | [仓库](https://github.com/Yukinonooo/SVGFaith) · [数据](https://huggingface.co/datasets/Yukinonooo/SVGFaith) |
| **[AgentDrawBench](https://arxiv.org/abs/2610.19025)** | 2026-10 | 文本 → 绘图程序 | 用 200 条指令观察通用编程智能体的绘画能力。按题材看构图准确性与视觉表现的差别。 | — |
| **[VAO-Bench](https://arxiv.org/abs/2610.16444)** | 2026-10 | 参考图与编辑指令 | 1,573 个任务同时检查要求的改动、伴随更新和无关内容保持。受测系统只拿到图像与指令。 | [仓库](https://github.com/BearGry/VAO-Bench) |
| **[SVG-Score](https://arxiv.org/abs/2609.03806)** | 2026-09 | 文本 → SVG | 通过颜色、数量和方位扰动测试打分器，比较专用模型和人类对语义一致性的判断。 | — |
| **[TurtleAI](https://arxiv.org/abs/2606.03626)** | 2026-06 | 几何图案 → Python Turtle | 823 道视觉编程题。可通过绘制轨迹分析图案重复、转角、相对位置等错误。 | [仓库](https://github.com/machine-teaching-group/acl2026-turtleai) |
| **[VCG-Bench](https://arxiv.org/abs/2605.15677)** | 2026-05 | 图示 → mxGraph XML → 编辑 | 分别评估图示重建和对已有代码的修改，检查 XML 能否执行以及图结构能否保留。 | — |
| **[Vision2Code](https://arxiv.org/abs/2605.11307)** | 2026-05 | 跨领域参考图 → 程序 | 没有标准源码也能测。执行候选程序，再根据领域要求对照原图评判。 | [仓库](https://github.com/image2code/vision2code) · [项目](https://image2code.github.io/vision2code/) |
| **[Visual-ERM](https://arxiv.org/abs/2603.13224)** | 2026-03 | 参考图与重绘图 | 以图表、表格与 SVG 等任务的视觉等价性为奖励，定位重绘结果中的差异。 | [仓库](https://github.com/InternLM/Visual-ERM) · [模型](https://huggingface.co/internlm/Visual-ERM) · [数据](https://huggingface.co/datasets/internlm/VC-RewardBench) |
| **[SVGenius](https://arxiv.org/abs/2506.03139)** | 2025-06 | SVG 理解、编辑与生成 | 按任务和复杂度分组。关注生成能力时需单列生成子集，避免理解题主导总分。 | [仓库](https://github.com/ZJU-REAL/SVGenius) · [数据](https://huggingface.co/datasets/xiaoooobai/SVGenius) |
| **[ScImage](https://arxiv.org/abs/2412.02368)** | 2024-12 | 多语言描述 → 科研图形 | 包含中文，对比 Python、TikZ 与像素生成，分别考查空间关系、数量和属性。 | [仓库](https://github.com/leixin-zhang/scimage) · [数据](https://huggingface.co/datasets/casszhao/ScImage) |
| **[ChartMimic](https://arxiv.org/abs/2406.09961)** | 2024-06 | 科研图表与指令 → 代码 | 联合检验源码和渲染图。使用 4,800 组三元组的版本时，注意区分旧版评测文件。 | [仓库](https://github.com/ChartMimic/ChartMimic) · [数据](https://huggingface.co/datasets/ChartMimic/ChartMimic) |
| **[Plot2Code](https://arxiv.org/abs/2405.07990)** | 2024-05 | 图或描述 → Matplotlib | 以 132 张精选图为基础，分开看执行、文字匹配与图像相似性。 | [仓库](https://github.com/TencentARC/Plot2Code) · [数据](https://huggingface.co/datasets/TencentARC/Plot2Code) |
| **[SVGEditBench](https://arxiv.org/abs/2404.13710)** | 2024-04 | 原始 SVG 与指令 → 修订版 SVG | 六类编辑题提供修改前的代码、提示和目标图。评估时可以把指令执行与从位图重建代码的误差分开。 | [仓库](https://github.com/mti-lab/SVGEditBench) |
| **[Design2Code](https://arxiv.org/abs/2403.03163)** | 2024-03 | 网页截图 → HTML/CSS | 以 484 个网页样例检查浏览器渲染的还原程度。只讨论静态画面，不从截图推断交互正确性。 | [仓库](https://github.com/NoviScl/Design2Code) · [数据](https://huggingface.co/datasets/SALT-NLP/Design2Code-hf) |

<!-- catalog:end -->

<a id="data"></a>

## 模型与数据 / Models and datasets

表中区分训练数据、评测题与运行记录。模型链接指向相应版本，使用前请查看各自的模型卡和数据许可。

| 路线 | 模型或实现 | 训练或重建数据 | 评测或运行记录 |
| --- | --- | --- | --- |
| JavaScript 绘图 | [Pictor-27B](https://huggingface.co/CodeImageGen/Pictor-27B) | [Pictor-SFT-35k](https://huggingface.co/datasets/CodeImageGen/Pictor-SFT-35k) | [CIG 实例与评测](https://codeimagegen.github.io/) |
| SVG 生成与反馈 | [IntroSVG 7B](https://huggingface.co/gitcat404/IntroSVG-Qwen2.5-VL-7B) | [IntroSVG-train](https://huggingface.co/datasets/gitcat404/IntroSVG-train) | [SVGFaith](https://huggingface.co/datasets/Yukinonooo/SVGFaith) |
| SVG 多任务 | [InternSVG 8B](https://huggingface.co/InternSVG/InternSVG-8B) | [SAgoge](https://huggingface.co/datasets/InternSVG/SAgoge) | [SArena](https://huggingface.co/datasets/InternSVG/SArena) |
| 矢量插画 | [OmniSVG 1.1 8B](https://huggingface.co/OmniSVG/OmniSVG1.1_8B) | [MMSVG-Illustration](https://huggingface.co/datasets/OmniSVG/MMSVG-Illustration) | [MMSVGBench](https://huggingface.co/datasets/OmniSVG/MMSVGBench) |
| 图表生成与调试 | [VisCoder2](https://github.com/TIGER-AI-Lab/VisCoder2) | [VisCode-Multi-679K](https://huggingface.co/datasets/TIGER-Lab/VisCode-Multi-679K) | [VisPlotBench](https://huggingface.co/datasets/TIGER-Lab/VisPlotBench) |
| 图表重绘 | [ChartCoder](https://huggingface.co/xxxllz/ChartCoder) | [Chart2Code-160k](https://huggingface.co/datasets/xxxllz/Chart2Code-160k) | [ChartMimic](https://huggingface.co/datasets/ChartMimic/ChartMimic) · [Plot2Code](https://huggingface.co/datasets/TencentARC/Plot2Code) |
| 像素草稿与生成 | [Code as Pixels](https://github.com/Hongyang-Du/code_as_pixels) | — | [输出、修改轨迹和评审记录](https://huggingface.co/datasets/Hongyang-Du/code-as-pixels) |

同一行给出可搭配阅读的资源。评测列包含独立基准，具体论文采用的协议请查原文。

<a id="tools"></a>

## 渲染工具 / Rendering tools

| 表示 | 常用工具 | 复现时要固定的条件 |
| --- | --- | --- |
| JavaScript、HTML/CSS | [Playwright](https://github.com/microsoft/playwright) · [p5.js](https://github.com/processing/p5.js) | 浏览器版本、视口、像素比、字体加载和截图时刻 |
| SVG | [resvg](https://github.com/linebender/resvg) | 画布尺寸、字体、外部素材和渲染器支持的特性 |
| 科学图与数据图表 | [PGF/TikZ](https://github.com/pgf-tikz/pgf) · [Matplotlib](https://github.com/matplotlib/matplotlib) · [Vega-Lite](https://github.com/vega/vega-lite) | 输入数据、坐标范围、排版引擎、导出尺寸与 DPI |
| 流程与关系图 | [Mermaid](https://github.com/mermaid-js/mermaid) | 布局引擎、节点间距、连线和标签换行 |

**怎样比较** · 先统计所有样本里成功渲染的比例，再检查数量、文字与空间关系。对可编辑性，额外做一次局部修改，区分目标变化、应当联动的变化和意外改动。混合方法要分别保留草图与成图。见[可复用的测试题与记录表](docs/research/2026-12-27.md#test)。

<a id="related"></a>

## 相关清单 / Related lists

| GitHub | 适合继续查找的内容 |
| --- | --- |
| [Awesome-Code-to-Image · lyc61c](https://github.com/lyc61c/Awesome-Code-to-Image) | 按生成范式索引代码生图论文、示例图与 BibTeX 引用 |
| [Awesome-Code2Generation](https://github.com/boyuh/Awesome-Code2Generation) | 代码生成图像、视频和音频的全景索引 |
| [Awesome-SVG-Generation](https://github.com/sdnylc/Awesome-SVG-Generation) | 矢量结构、路径表示和 SVG 生成 |
| [Awesome-Visual-Coding](https://github.com/kissshhot/Awesome-Visual-Coding) | 截图还原、设计转代码、视觉反馈与评测 |
| [Awesome-LLM-for-Chart](https://github.com/rongzizi/Awesome-LLM-for-Chart) | 图表理解、生成和推理 |
| [Awesome Visual Document Generation](https://github.com/CIawevy/awesome-visual-document-generation) | 幻灯片、海报和文档生成 |
| [Awesome-Code-World-Models](https://github.com/pinglmlcv/Awesome-Code-World-Models) | 用程序表示场景状态及变化 |

**同系列** · [代码生视频](https://github.com/leeguandong/Awesome-Code-to-Video) · [中文图像生成](https://github.com/leeguandong/Awesome-Chinese-Stable-Diffusion) · [图像文字编辑](https://github.com/leeguandong/Awesome-Text-Editing) · [主体定制](https://github.com/leeguandong/Awesome-ID-Customization) · [DiT Cache](https://github.com/leeguandong/Awesome-DIT-Cache)

## Contributing

欢迎通过 [Issues](https://github.com/leeguandong/Awesome-Code-to-Image/issues) 或 PR 补充论文和公开资源，也欢迎报告失效链接。请附论文原文、代码表示、最终产物和作者链接，详见 [贡献指南](CONTRIBUTING.md)。

## License

本仓库原创内容采用 [Apache License 2.0](LICENSE)。所链接的论文、代码、模型与数据集遵循各自的许可。
