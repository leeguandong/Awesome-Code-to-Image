# Contributing to Awesome-Code-to-Image

欢迎通过 Issue 提供论文或修正链接。请给出论文标题、作者来源、输入、由程序实际控制的视觉元素，以及运行后能拿到的文件。中文或英文均可。

## 新增论文

1. 先按标题、项目名和 arXiv 编号在 [论文表](data/papers.csv) 查重。每篇论文保留一个主条目，版本更新沿用同一行。
2. 在 CSV 添加一行。分类从 `draw`、`svg`、`figures`、`charts`、`design`、`hybrid`、`edit`、`eval` 中选择。跨类别工作按主要任务放置，在摘要里写明其他路径。
3. 在仓库根目录使用 Python 3.9 或更高版本生成并检查首页，无需额外依赖。

```sh
python3 scripts/catalog.py
python3 scripts/catalog.py --check
git diff --check
```

把 CSV 和 README 的变化一起提交。程序只更新 README 中两个 `catalog` 标记之间的内容。精选导航、工具和研究笔记独立维护，补充代表性工作时可同步修改。若资料只有项目页或会议论文，欢迎先提 Issue，附可核实的来源，无需填写虚构的 arXiv 编号。

## 字段与来源

| 字段 | 填写方式 |
| --- | --- |
| `section`, `name` | 主分类和简明名称 |
| `arxiv_v1` | 论文摘要页第一次提交的日期，使用 YYYY-MM-DD |
| `task`, `summary_zh` | 输入与输出、程序在哪里参与绘制或编辑，简述读者可验证的特点 |
| `paper`, `title` | 不带版本号的 arXiv 摘要链接、完整英文标题 |
| `repository` | 作者提供代码或评测材料的仓库 |
| `model`, `data` | 作者发布的具体模型和数据页面，注明版本、子集或用途 |
| `project` | 项目页、演示、只包含说明的仓库 |

- 资源字段可留空。请检查链接实际内容，只有说明或待发布计划的页面放入 `project`。
- 公开链接与使用许可分别核对。请勿提交模型权重、受限数据或未经许可的图像。
- 对图像重建工作，请说明怎样执行或渲染输出。通用界面编程、代码截图美化和仅调用图像 API 的脚本超出本表的范围。
- 有英文逗号的 CSV 单元格请用双引号包裹。表格内容保持单行并避开竖线字符。
- 修改 [绘图示例](examples/lake.py) 后运行 `python3 examples/lake.py`，同时更新 SVG 并检查浏览器预览。

## 三条路线的维护

新增或更新条目时，检查 [研究路线](docs/tracks.md) 是否需要调整。可重放的程序、正式权重和演示页要分别标注。报告实验时写清上游版本、输入、运行环境、实际观测值与验证边界。仅执行示例或单元测试时，避免把结果写成模型性能。

修改遮挡对照示例后运行 `python3 examples/occlusion.py`，安装 Pillow 和 librsvg 的命令行工具后用 `python3 examples/occlusion.py --check` 验证。其他论文更新只需执行上面的目录检查。
