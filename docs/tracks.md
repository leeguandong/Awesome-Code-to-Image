# Code-to-Image 的三条研究路线

[返回论文目录](../README.md#catalog) · [完整 CSV](../data/papers.csv) · [编辑试题](research/2026-12-27.md#test)

**2026-12-27 核验** · 选方法时，先确定要交付哪一种文件。要重画同一张图，先看[程序重放](#direct)。要同时控制结构和材质，先看[代码与扩散模型协同](#hybrid)。交付后还要继续修改，优先看[可编辑性](#editable)。

| 本次检查 | 实际观测 | 能回答的问题 |
| --- | --- | --- |
| CVI 官方存档程序 | 3,179 笔，1024 × 1024，RGB 校验通过 | 给定同一段程序，能否重放存档结果？ |
| Code as Pixels 的纯代码分支 | 两项上游测试通过。局部、全局两种模式的模型求值次数均为 0 | 编辑草稿能否绕过生成模型，以及蒙版在何处生效？ |
| 缆车遮挡对照 | 移动前相差 0 个像素，移动后相差 2,520 个像素 | 初稿完全一致时，怎样检查隐藏的几何结构？ |

三项均在 CPU 上执行，使用不同的输入和判据。没有重新调用语言模型、加载扩散权重或对三条路线做性能排名。

<a id="direct"></a>

## 1. 程序直接生图 / Programmatic rendering

**先看程序能否重放，再判断是否符合需求。** 一张图可以完全重现，也可以每次都少画一只鸟。应分别记录渲染成功率和对象数量、颜色、文字等内容要求。

| 方法 | 程序载体 | 值得比较的变量 |
| --- | --- | --- |
| [Pictor](https://codeimagegen.github.io/) | 浏览器执行 JavaScript | 给评审看程序、成图或两者，能发现哪些不同错误？ |
| [CVI](https://arxiv.org/abs/2612.14575) | Python 在固定画布调用画笔 | 模型不调用外部视觉模型时，程序能表达哪些图形操作？ |
| [MaLiang-Harness](https://github.com/gulucaptain/MaLiang-Harness) | Canvas、SVG 等多种绘图程序 | 保存修改历史和对应预览后，能否定位第一次画错的步骤？ |
| [SketchAgent](https://github.com/yael-vinker/sketchagent) | 对话中逐步增加的笔画 | 中途追加要求时，已有笔画能否保留？ |

### 重放 CVI 的几何图案

[上游固定版本](https://github.com/River-Zhang/cvi-base-harness/tree/eaf55446ce8973275dbfc23cebfb60991afefadd)提供了一个要求画十个三角形和五个正方形的存档程序。从这个仓库的根目录运行以下命令，或使用该版本已有的本地副本。

```sh
git clone https://github.com/River-Zhang/cvi-base-harness.git ../cvi-base-harness
git -C ../cvi-base-harness checkout --detach eaf55446ce8973275dbfc23cebfb60991afefadd
cd ../cvi-base-harness
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python replay_example.py
```

本次使用 Python 3.11.13、Pillow 10.4.0、NumPy 1.26.4 和 SciPy 1.15.2，核对了固定版本的示例与渲染源码。排除黑色背景后，笔画记录里有十个三顶点和五个四顶点多边形。作者的重放脚本对解码后的 RGB 字节计算 SHA-256，实测值与存档相同。

```text
569330f4e2af44bd6a8dff151d40f8ba79f1fe49075a2abb19fe319bbd093b70
```

这里重放的是作者保留的那一次输出。重新输入提示词还会涉及模型版本、采样随机性和提示模板。

<a id="hybrid"></a>

## 2. 代码与扩散模型协同 / Code + Diffusion

**先确定代码在哪里生效。** 如果草图中已经少了一个对象，应先修正程序。如果草图正确、生成后出错，再检查图像模型的条件强度、保留区域和采样过程。

| 工作 | 代码或图形描述的作用 | 建议对照 |
| --- | --- | --- |
| [CAGE](https://arxiv.org/abs/2604.09691) | 用程序绘制教学图，再用 ControlNet 控制扩散美化 | 草图与成图的文字、标记位置和连线 |
| [Pro-DG](https://arxiv.org/abs/2504.01571) | 楼层、窗户等程序化规则生成控制图 | 改一层窗户后，其他楼层的数量与排列 |
| [Vec2Pix](https://guolanqing.github.io/Vec2Pix/) | 分层 SVG 提供几何、颜色和语义条件，并参与初始噪声预测 | 改变一个图层后目标颜色和背景结构 |
| [Code as Pixels](https://arxiv.org/abs/2612.17346) | Python 修改像素草稿，可交给 Flow 模型做局部融合 | 同一份草稿对照直接输出、融合输出与源图 |
| [VectorFusion](https://ajayj.com/vectorfusion) | 扩散模型提供优化信号，最终导出矢量图 | 路径复杂度、放大后的轮廓与局部修改难度 |

### 实测 Code as Pixels 的纯代码分支

使用 [上游版本 b6ba06e](https://github.com/Hongyang-Du/code_as_pixels/tree/b6ba06eb1b5cb0023f380eb6eba50ba6d298f7f9) 和 Python 3.11.13、PyTorch 2.8.0、NumPy 1.26.4、OpenCV 4.10.0。以下命令从本仓库根目录执行，假定同级目录已检出上述版本，当前 Python 环境已按上游说明安装依赖和 pytest。

```sh
export CUDA_VISIBLE_DEVICES="" HF_HUB_OFFLINE=1
export PYTHONPATH="$(cd ../code_as_pixels/src && pwd)"
python3 -m pytest -q ../code_as_pixels/tests/test_core.py::test_run_pixel_code_standard_and_extended \
  ../code_as_pixels/tests/test_core.py::test_region_masks_and_semantic_masks
python3 examples/check_code_only.py
```

上游两项测试分别覆盖编辑程序执行和区域蒙版处理。另用[本仓库的检查脚本](../examples/check_code_only.py)直接调用 `render_unified_4knob`。输入是四通道、8 × 8 的全零张量，草稿全为 1，中央 4 × 4 为编辑区，未提供模型实例。

| 模式 | 实测变化的张量元素数 | 模型求值次数 |
| --- | ---: | ---: |
| 局部 `code_only` | 4 × 4 × 4 = 64 | 0 |
| 全局 `code_only` | 8 × 8 × 4 = 256 | 0 |

两种输出都逐元素符合预期。这里的计数单位是张量元素。此检查没有经过图像编解码，也没有测试 `flowedit_fresh` 和 `unified_lambda` 的融合质量。分析真实案例可使用作者公开的[成图与轨迹](https://huggingface.co/datasets/Hongyang-Du/code-as-pixels)。

<a id="editable"></a>

## 3. 可编辑图像生成 / Editability

[![缆车挡住太阳。向右移动后，完整背景正常显示，缺失背景则露出矩形空洞。](../examples/occlusion.svg)](../examples/occlusion.py)

**左图**是两份 SVG 的共同初稿。**中图**把缆车右移 116 个画布单位，露出完整的太阳。**右图**对另一份 SVG 做同样的修改，原来被挡住的地方露出缺口。

这组手写对照受 [Underdraw](https://arxiv.org/abs/2611.36075) 对遮挡轮廓的研究启发。两份文件唯一的结构差别是右图的太阳缺了一个 60 × 42 的矩形。初稿中该处被缆车完全遮住。示例没有使用论文模型或作者图像。

```sh
python3 examples/occlusion.py
python3 examples/occlusion.py --check
```

生成 SVG 只用 Python 标准库。检查需要 Pillow 和 `rsvg-convert`，实测版本分别为 10.4.0 和 2.58.4。脚本在 320 × 200 的独立画布上比较两份渲染图，避免拼图间距干扰。变化区域的左上角为 (90, 64)，右下界为 (150, 106)，右侧和下侧不包含在内。差异正好覆盖 2,520 个像素。

### 拿到文件后试改什么

| 交付要求 | 动作与验收条件 | 相关方法 |
| --- | --- | --- |
| 图层完整 | 移开前景，查看原本被挡住的对象。另测真实缺口，避免模型自动补上本来就该空着的位置。 | [LayerPeeler](https://github.com/kingnobro/LayerPeeler) · [Underdraw](https://arxiv.org/abs/2611.36075) |
| 对象可选 | 先移动整组图形，再只改一个部件的颜色，检查选择范围是否正确。 | [Lang-SVG](https://arxiv.org/abs/2611.15941) · [StruC](https://arxiv.org/abs/2612.15910) |
| 关系可保留 | 移动流程图节点，检查箭头是否跟随、方向是否保持。 | [VectorHarness](https://arxiv.org/abs/2609.13294) · [GroundedPPT](https://arxiv.org/abs/2612.06764) |
| 指令可执行 | 给已有源码一次修改要求，分别检查目标改动与其他内容保留。 | [SVGEditBench](https://github.com/mti-lab/SVGEditBench) · [EdiTikZ](https://github.com/NL2G/EdiTikZ) |

## 下一轮核验清单

| 观察对象 | 2026-12-27 的公开材料 | 什么变化值得更新 |
| --- | --- | --- |
| [CVI](https://github.com/River-Zhang/cvi-base-harness) | 存档绘图程序、渲染器和 [CVI-Bench](https://huggingface.co/datasets/RiverZ/CVI-Bench) | 渲染器或协议变化时，保留旧版本并重放相同样例 |
| [Vec2Pix](https://guolanqing.github.io/Vec2Pix/) | 项目页标注代码待发布 | 出现可运行的推理入口后，核对 SVG 输入要求和权重 |
| [StruC](https://mingrui-zhao.github.io/StruC/) | 项目页标注代码等待批准 | 核验是否提供可导出路径与绘制顺序的实现 |
| [SliDer](https://github.com/adamhazimeh/SliDer) | 已有 [Slide2SVG](https://huggingface.co/datasets/ahazimeh/slide2svg) 数据，仓库将实现标为待发布 | 核实源码、模型和可编辑文本的示例 |
| [Code as Pixels](https://github.com/Hongyang-Du/code_as_pixels) | 已有实现与运行轨迹 | 新增采样方式或主干支持时，区分单元检查与完整推理 |

**扩展阅读** · [Vector Graphics Generation 综述](https://arxiv.org/abs/2612.27804)讨论程序结构、反馈与评价。[Awesome-Code-to-Image · lyc61c](https://github.com/lyc61c/Awesome-Code-to-Image) 和 [Awesome-Code2Generation](https://github.com/boyuh/Awesome-Code2Generation) 适合交叉检索候选。清单中的论文日期、实现和数据分别向原始来源核对。
