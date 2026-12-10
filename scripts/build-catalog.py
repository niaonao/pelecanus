import argparse
from collections import defaultdict
from datetime import date
from html import escape
from itertools import groupby, islice
import json
from pathlib import Path
import re
from urllib.parse import quote


ROOT = Path(__file__).resolve().parent.parent
SITE = "https://niaonao.github.io/pelecanus/"


def load_catalog():
    catalog = json.loads((ROOT / "works.json").read_text(encoding="utf-8"))
    works = sorted(catalog["works"], key=lambda work: work["model"].casefold())
    works.sort(key=lambda work: work.get("addedOn") or "", reverse=True)
    by_id = {}
    paths = set()
    for work in works:
        work_id, path = work["id"], work["path"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", work_id) or work_id in by_id:
            raise ValueError(f"Invalid or duplicate work ID: {work_id}")
        if not re.fullmatch(r"html/[^/]+\.html", path) or path in paths or not (ROOT / path).is_file():
            raise ValueError(f"Missing, invalid or duplicate work path: {path}")
        if work.get("image") and (not work["image"].startswith("img/works/") or not (ROOT / work["image"]).is_file()):
            raise ValueError(f"Missing preview image for {work_id}: {work['image']}")
        if work.get("addedOn") and date.fromisoformat(work["addedOn"]).isoformat() != work["addedOn"]:
            raise ValueError(f"Invalid inclusion date for {work_id}: {work['addedOn']}")
        duration = work.get("durationSeconds")
        if duration is not None and (type(duration) not in (int, float) or not 0 < duration < float("inf")):
            raise ValueError(f"Invalid execution duration for {work_id}: {duration}")
        qualifier = work.get("durationQualifier")
        if qualifier is not None and (duration is None or qualifier not in ("approximate", "atLeast")):
            raise ValueError(f"Invalid duration qualifier for {work_id}: {qualifier}")
        by_id[work_id] = work
        paths.add(path)
    expected = {path.relative_to(ROOT).as_posix() for path in (ROOT / "html").glob("*.html")}
    if paths != expected:
        raise ValueError(f"Unlisted HTML works: {', '.join(sorted(expected - paths))}")
    featured = by_id[catalog["featured"]["id"]]
    if not featured.get("image"):
        raise ValueError("The featured work needs a preview image.")
    demo = catalog["featured"].get("demo")
    if demo and not (ROOT / demo).is_file():
        raise ValueError(f"Missing featured demo: {demo}")
    a, b = catalog["example"]
    if a == b or a not in by_id or b not in by_id:
        raise ValueError("The example comparison needs two distinct works.")
    return catalog, works, featured


def display_name(work):
    return " · ".join(filter(None, (work["model"], work.get("effort"), work.get("tool"))))


def duration_label(work, language):
    duration = work.get("durationSeconds")
    if duration is None:
        return ""
    minutes, seconds = divmod(duration, 60)
    hours, minutes = divmod(int(minutes), 60)
    units = ("小时", "分", "秒") if language == "zh" else ("h", "m", "s")
    parts = [f"{value:g} {unit}" for value, unit in zip((hours, minutes, seconds), units) if value]
    prefixes = {
        "approximate": "约 " if language == "zh" else "≈ ",
        "atLeast": "≥ ",
    }
    return prefixes.get(work.get("durationQualifier"), "") + " ".join(parts)


def preview(work, eager=False):
    image = work.get("image")
    if image:
        loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
        return f'<img src="{escape(quote(image))}" alt="" width="1200" height="675" {loading} decoding="async">'
    return '<span class="preview-empty" data-zh="暂无预览">Preview unavailable</span>'


def cards(works):
    result = []
    for work in works:
        model, title = escape(work["model"]), escape(work["title"])
        settings = " · ".join(filter(None, (work.get("effort"), work.get("tool"))))
        date_label = f'<time datetime="{work["addedOn"]}">{work["addedOn"]}</time>' if work.get("addedOn") else ""
        duration = duration_label(work, "en")
        duration_meta = ""
        if duration:
            duration_zh = duration_label(work, "zh")
            duration_meta = (
                '<span><span data-zh="耗时">Time</span> '
                f'<span class="work-duration" data-zh="{duration_zh}">{duration}</span></span>'
            )
        settings_meta = f'<span>{escape(settings)}</span>' if settings else ""
        metadata = " ".join(filter(None, (settings_meta, duration_meta, date_label)))
        href = escape(quote(work["path"]))
        result.append(f'''          <li class="work-card" data-id="{work["id"]}" data-family="{escape(work["family"])}" data-tool="{escape(work.get("tool", ""))}" data-effort="{escape(work.get("effort", ""))}">
            <div class="preview-stage">
              <a class="work-cover" href="{href}" target="_blank" rel="noopener" aria-label="{escape(display_name(work))} — {title}">{preview(work)}</a>
            </div>
            <div class="work-info">
              <p class="work-meta">{metadata}</p>
              <h3><a class="work-model" href="{href}">{model}</a></h3>
              <p class="work-title">{title}</p>
              <div class="work-actions">
                <button class="preview-interact js-only" type="button" data-zh="在此交互">Interact here</button>
                <a class="text-link work-open" href="{href}" target="_blank" rel="noopener" data-zh="完整场景 ↗">Full scene ↗</a>
                <button class="add-work js-only" type="button" aria-pressed="false" data-zh="加入对照">Add to compare</button>
              </div>
            </div>
          </li>''')
    return "\n".join(result)


def html_sections(catalog, works, featured):
    settings = catalog["featured"]
    model, title = escape(featured["model"]), escape(featured["title"])
    description = settings["description"]
    href = escape(quote(featured["path"]))
    families = sorted({work["family"] for work in works}, key=str.casefold)
    a, b = catalog["example"]
    return {
        "FEATURED": f'''        <figure class="featured">
          <div class="preview-stage">
            <a class="featured-cover" href="{href}" target="_blank" rel="noopener" aria-label="{model} — {title}">{preview(featured, eager=True)}</a>
          </div>
          <figcaption class="featured-caption">
            <div>
              <p class="label" data-zh="精选作品">Featured work</p>
              <p class="featured-title">{model} <span>· {title}</span></p>
              <p class="featured-note" data-zh="{escape(description["zh"])}">{escape(description["en"])}</p>
            </div>
            <div class="featured-actions">
              <button class="preview-interact js-only" type="button" data-zh="在此交互">Interact here</button>
              <a class="text-link" href="{href}" target="_blank" rel="noopener" data-zh="完整场景 ↗">Full scene ↗</a>
            </div>
          </figcaption>
        </figure>''',
        "TOTAL": f'        <p id="results-status" class="label" role="status">{len(works)} works</p>',
        "FAMILIES": "\n".join(f'              <option value="{escape(family)}">{escape(family)}</option>' for family in families),
        "CARDS": cards(works),
        "EXAMPLE": f'          <a id="example-comparison" class="text-link js-only" href="?compare={a},{b}#worlds" data-zh="查看示例对照 →">View an example →</a>',
    }


def md_text(value):
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")


def readme_sections(catalog, works, featured):
    settings = catalog["featured"]
    href = SITE + quote(featured["path"])
    dated_works = (work for work in works if work.get("addedOn"))
    batches = groupby(dated_works, key=lambda work: work["addedOn"])
    lines = []
    for added_on, batch in islice(batches, 3):
        links = "、".join(f'[{md_text(display_name(work))}]({SITE + quote(work["path"])})' for work in batch)
        lines.append(f"- **{added_on}** · {links}")
    media = settings.get("demo") or featured["image"]
    featured_lines = [
        f'**{md_text(featured["model"])} · {md_text(featured["title"])}**',
        "",
        f'{settings["description"]["zh"]}[打开交互作品]({href})',
        "",
        f'[![{md_text(featured["model"])} 的 3D 场景实录](./{quote(media)})]({href})',
    ]
    return {"FEATURED": "\n".join(featured_lines), "LATEST": "\n".join(lines)}


def works_markdown(works):
    families = defaultdict(list)
    for work in works:
        families[work["family"]].append(work)
    sections = [
        "# 作品索引",
        f'[可搜索的在线画廊]({SITE}#gallery) · [项目说明](./README.md)',
        f'共 {len(works)} 件作品。日期为作品收录时间。',
        'Codex 耗时根据生成和续跑轮次的计时记录汇总。Antigravity 耗时取主会话中生成和续跑时段，扣除中断后等待恢复的时间。会话耗时按秒取整。≥ 表示只有续跑轮次的耗时可核实。历史数据见[掘金测评文章](https://juejin.cn/post/7684937171811221513)。',
        " · ".join(f'[{family}](#{family.lower().replace(" ", "-")})' for family in sorted(families, key=str.casefold)),
    ]
    for family in sorted(families, key=str.casefold):
        lines = [f"## {family}", "", "| 模型 | 运行工具 | 推理档位 | 执行耗时 | 收录日期 | 作品 |", "| --- | --- | --- | --- | --- | --- |"]
        for work in families[family]:
            path = quote(work["path"])
            columns = [md_text(work.get(field) or "—") for field in ("model", "tool", "effort")]
            columns.extend((duration_label(work, "zh"), work.get("addedOn") or "—"))
            columns.append(f'[体验]({SITE + path}) · [HTML](./{path})')
            lines.append("| " + " | ".join(columns) + " |")
        sections.append("\n".join(lines))
    return "\n\n".join(sections) + "\n"


def fill_sections(text, sections):
    for name, content in sections.items():
        pattern = rf"(<!-- CATALOG:{name} -->\n).*?(\n[ \t]*<!-- /CATALOG:{name} -->)"
        text, count = re.subn(pattern, lambda match: match[1] + content + match[2], text, flags=re.DOTALL)
        if count != 1:
            raise ValueError(f"Expected one generated block named {name}, got {count}")
    return text


def main():
    parser = argparse.ArgumentParser(description="Generate the Pelecanus gallery and GitHub works index.")
    parser.add_argument("--check", action="store_true", help="Check whether the catalog outputs are current.")
    args = parser.parse_args()
    catalog, works, featured = load_catalog()
    readme, index, archive = (ROOT / name for name in ("README.md", "index.html", "WORKS.md"))
    outputs = {
        readme: fill_sections(readme.read_text(encoding="utf-8"), readme_sections(catalog, works, featured)),
        index: fill_sections(index.read_text(encoding="utf-8"), html_sections(catalog, works, featured)),
        archive: works_markdown(works),
    }
    stale = [path for path, output in outputs.items() if not path.exists() or path.read_text(encoding="utf-8") != output]
    if args.check:
        if stale:
            parser.exit(1, f"Regenerate the catalog: {', '.join(path.name for path in stale)}\n")
        print(f"Catalog is current ({len(works)} works).")
        return
    for path in stale:
        path.write_text(outputs[path], encoding="utf-8", newline="\n")
    print(f"Catalog generated ({len(works)} works).")


if __name__ == "__main__":
    main()
