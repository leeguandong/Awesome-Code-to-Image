"""Update the catalog in README.md using the checked-in CSV (Python 3.9+)."""

import argparse
import csv
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
BEGIN, END = "<!-- catalog:start -->", "<!-- catalog:end -->"
SECTIONS = {
    "draw": ("程序绘图", "Programmatic drawing"),
    "svg": ("矢量图形", "SVG generation"),
    "figures": ("科研图示", "Scientific figures"),
    "charts": ("数据可视化", "Charts and data"),
    "design": ("海报与页面设计", "Visual design"),
    "hybrid": ("程序草图与生成模型", "Code-guided synthesis"),
    "edit": ("重建与编辑", "Reconstruction and editing"),
    "eval": ("基准与评价方法", "Benchmarks and metrics"),
}
LINKS = {"repository": "仓库", "model": "模型", "data": "数据", "project": "项目"}
FIELDS = ["section", "name", "arxiv_v1", "task", "summary_zh", "paper", "title", *LINKS]


def load_catalog():
    seen = set()
    with (ROOT / "data/papers.csv").open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Expected CSV columns {FIELDS}")
        for line, row in enumerate(reader, start=2):
            if None in row or any(v is None or "|" in v or "\n" in v for v in row.values()):
                raise ValueError(f"Invalid CSV or Markdown cell on line {line}")
            if any(not row[key].strip() for key in FIELDS if key not in LINKS):
                raise ValueError(f"Missing required field on line {line}")
            if row["section"] not in SECTIONS:
                raise ValueError(f"Unknown section on line {line}")
            date.fromisoformat(row["arxiv_v1"])
            paper = row["paper"]
            if not re.fullmatch(r"https://arxiv\.org/abs/\d{4}\.\d{4,5}", paper):
                raise ValueError(f"Use the unversioned arXiv abstract URL on line {line}")
            if paper in seen:
                raise ValueError(f"Duplicate paper on line {line}: {paper}")
            seen.add(paper)
            for key in LINKS:
                url = row[key]
                parsed = urlsplit(url)
                if url and (parsed.scheme != "https" or not parsed.hostname or re.search(r"[\s()]", url)):
                    raise ValueError(f"Invalid {key} link on line {line}")
            yield row


def catalog(rows):
    counts = [f"{len(rows)} 篇论文"]
    for key, label in (("repository", "仓库"), ("model", "模型"), ("data", "数据")):
        counts.append(f"{len({row[key] for row in rows if row[key]})} 个{label}链接")
    lines = ["**" + " · ".join(counts) + "**", ""]
    lines.append(" · ".join(f"[{cn}](#{key})" for key, (cn, _) in SECTIONS.items()))
    for n, (section, (cn, en)) in enumerate(SECTIONS.items(), start=1):
        group = [row for row in rows if row["section"] == section]
        if not group:
            raise ValueError(f"Empty section: {section}")
        lines.extend(["", f'<a id="{section}"></a>', "", f"### {n}. {cn} / {en}", "",
                      "| 工作 ↗ 论文 | arXiv v1 | 任务 | 看点 | 资源 |",
                      "| --- | --- | --- | --- | --- |"])
        for row in sorted(group, key=lambda r: (r["arxiv_v1"], r["name"]), reverse=True):
            links = [f"[{label}]({row[k]})" for k, label in LINKS.items() if row[k]]
            cells = [f'**[{row["name"]}]({row["paper"]})**', row["arxiv_v1"][:7],
                     row["task"], row["summary_zh"], " · ".join(links) or "—"]
            lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing")
    args = parser.parse_args()
    old = README.read_text(encoding="utf-8")
    if old.count(BEGIN) != 1 or old.count(END) != 1:
        raise ValueError("Missing or repeated catalog delimiters")
    prefix, rest = old.split(BEGIN)
    _, suffix = rest.split(END)
    rows = list(load_catalog())
    new = prefix + BEGIN + "\n\n" + catalog(rows) + "\n\n" + END + suffix
    if new != old:
        if args.check:
            raise SystemExit("README is out of date. Run python3 scripts/catalog.py")
        README.write_text(new, encoding="utf-8")
    print(f"{len(rows)} papers in {len(SECTIONS)} sections")


if __name__ == "__main__":
    main()
