import argparse
from collections import defaultdict
from datetime import date
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import quote


ROOT = Path(__file__).resolve().parent.parent
SITE = "https://niaonao.github.io/pelecanus/"


def source_link(work):
    return f'<a class="text-link source" href="https://github.com/niaonao/pelecanus/blob/main/{quote(work["path"])}" target="_blank" rel="noopener" data-zh="源码">Source</a>'


def load_catalog():
    catalog = json.loads((ROOT / "works.json").read_text(encoding="utf-8"))
    works = sorted(catalog["works"], key=lambda work: work["model"].casefold())
    works.sort(key=lambda work: work.get("addedOn") or work.get("testedOn") or "", reverse=True)
    by_id = {}
    paths = set()
    for work in works:
        work_id, path = work["id"], work["path"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", work_id) or work_id in by_id:
            raise ValueError(f"Invalid or duplicate work ID: {work_id}")
        prefix, images = "", "img/works/"
        if "challenge" in work:
            challenge = work["challenge"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", challenge):
                raise ValueError(f"Invalid challenge: {challenge}")
            prefix = f"world/{challenge}/"
            images = prefix + "img/"
            prompt = work["prompt"]
            if not re.fullmatch(r"[a-z]+", prompt) or not (ROOT / prefix / f"prompt.{prompt}.md").is_file():
                raise ValueError(f"Invalid or missing prompt for {work_id}: {prompt}")
        if not re.fullmatch(prefix + r"html/[^/]+\.html", path) or path in paths or not (ROOT / path).is_file():
            raise ValueError(f"Missing, invalid or duplicate work path: {path}")
        for image in filter(None, [work.get("image"), work.get("cover"), work.get("demo"), *work.get("stills", [])]):
            if not image.startswith(images) or not (ROOT / image).is_file():
                raise ValueError(f"Missing preview image for {work_id}: {image}")
        for key in ("addedOn", "testedOn"):
            if work.get(key) and date.fromisoformat(work[key]).isoformat() != work[key]:
                raise ValueError(f"Invalid {key} for {work_id}: {work[key]}")
        duration = work.get("durationSeconds")
        if duration is not None and (type(duration) not in (int, float) or not 0 < duration < float("inf")):
            raise ValueError(f"Invalid execution duration for {work_id}: {duration}")
        qualifier = work.get("durationQualifier")
        if qualifier is not None and (duration is None or qualifier not in ("approximate", "atLeast")):
            raise ValueError(f"Invalid duration qualifier for {work_id}: {qualifier}")
        by_id[work_id] = work
        paths.add(path)
    expected = {path.relative_to(ROOT).as_posix() for path in (ROOT / "html").glob("*.html")}
    expected.update(path.relative_to(ROOT).as_posix() for path in ROOT.glob("world/*/html/*.html"))
    if paths != expected:
        raise ValueError(f"Unlisted HTML works: {', '.join(sorted(expected - paths))}")
    featured = by_id[catalog["featured"]["id"]]
    if "challenge" in featured or not featured.get("image"):
        raise ValueError("The featured cycling work needs a preview image.")
    demo = catalog["featured"].get("demo")
    if demo and not (ROOT / demo).is_file():
        raise ValueError(f"Missing featured demo: {demo}")
    a, b = catalog["example"]
    cycling = [work for work in works if "challenge" not in work]
    world = [work for work in works if "challenge" in work]
    if a == b or by_id.get(a) not in cycling or by_id.get(b) not in cycling:
        raise ValueError("The example comparison needs two distinct cycling works.")
    lead = by_id.get(catalog["worldFeatured"])
    if lead not in world or not lead.get("image"):
        raise ValueError("The featured Pelican World work needs a preview image.")
    return catalog, cycling, featured, world, lead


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


def duration_html(work):
    duration = duration_label(work, "en")
    if not duration:
        return ""
    return (
        '<span><span data-zh="耗时">Time</span> '
        f'<span class="work-duration" data-zh="{duration_label(work, "zh")}">{duration}</span></span>'
    )


def submission_credit(work, indent):
    submission = work.get("submission")
    if not submission:
        return ""
    author = submission["author"]
    discussion = submission["discussion"]
    return (
        f'\n{indent}<p class="work-credit"><span data-zh="投稿作者">Submitted by</span> '
        f'<a href="https://github.com/niaonao/pelecanus/discussions/{discussion}" '
        f'target="_blank" rel="noopener">@{escape(author)}</a></p>'
    )


def preview(work):
    image = work.get("image")
    if image:
        return f'<img src="{escape(quote(image))}" alt="" width="1200" height="675" loading="lazy" decoding="async">'
    return '<span class="preview-empty" data-zh="暂无预览">Preview unavailable</span>'


def cards(works):
    result = []
    for work in works:
        model, title = escape(work["model"]), escape(work["title"])
        settings = " · ".join(filter(None, (work.get("effort"), work.get("tool"))))
        date_label = f'<time datetime="{work["addedOn"]}">{work["addedOn"]}</time>' if work.get("addedOn") else ""
        settings_meta = f'<span>{escape(settings)}</span>' if settings else ""
        metadata = " ".join(filter(None, (settings_meta, duration_html(work), date_label)))
        href = escape(quote(work["path"]))
        result.append(f'''          <li class="work-card" data-id="{work["id"]}" data-family="{escape(work["family"])}" data-tool="{escape(work.get("tool", ""))}" data-effort="{escape(work.get("effort", ""))}">
            <div class="preview-stage">
              <a class="work-cover" href="{href}" target="_blank" rel="noopener" aria-label="{escape(display_name(work))} — {title}">{preview(work)}</a>
            </div>
            <div class="work-info">
              <p class="work-meta">{metadata}</p>
              <div class="work-heading">
                <h3><a class="work-model" href="{href}">{model}</a></h3>
                {source_link(work)}
              </div>
              <p class="work-title">{title}</p>{submission_credit(work, "              ")}
              <div class="work-actions">
                <button class="preview-interact js-only" type="button" data-zh="试玩">Play here</button>
                <a class="text-link work-open" href="{href}" target="_blank" rel="noopener" data-zh="完整场景 ↗">Full scene ↗</a>
                <button class="add-work js-only" type="button" aria-pressed="false" data-zh="加入对照">Add to compare</button>
              </div>
            </div>
          </li>''')
    return "\n".join(result)


def html_sections(catalog, works, featured, lead):
    settings = catalog["featured"]
    model, title = escape(featured["model"]), escape(featured["title"])
    description = settings["description"]
    href = escape(quote(featured["path"]))
    families = sorted({work["family"] for work in works}, key=str.casefold)
    a, b = catalog["example"]
    scene = quote(lead["path"])
    cover = quote(lead.get("cover") or lead["image"])
    shots = [cover, *(quote(path) for path in lead.get("stills", []))]
    frames = "\n".join(
        f'            <img src="{shot}" alt="" width="1440" height="810" '
        + ('fetchpriority="high">' if not i else 'loading="lazy" hidden>')
        for i, shot in enumerate(shots)
    )
    return {
        "POSTMAN": f'''      <figure class="featured spotlight">
        <div class="preview-stage">
          <a class="featured-cover" href="{scene}" target="_blank" rel="noopener" aria-label="{escape(display_name(lead))} — The Pelican Postman">
{frames}
          </a>
        </div>
        <figcaption class="container spotlight-content">
          <div class="spotlight-copy">
            <p class="eyebrow">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 9 5v10l-9 5-9-5V7Zm0 20V12m-9-5 9 5 9-5"/></svg>
              <span data-zh="精选场景">Featured scene</span>
              <span class="spotlight-model">{escape(lead["model"])}</span>
            </p>
            <h1 id="hero-title" data-zh="鹈鹕邮差">The Pelican Postman</h1>
            <p class="synopsis" data-zh="海港建在迁徙的巨鲸背上。邮差晚到了几秒，收件人住的整条街都游走了。">A harbor built on migrating whales. A postman just seconds late. An entire street that’s already swum away.</p>
          </div>
          <div class="spotlight-actions">
            <button class="preview-interact js-only" type="button" data-zh="进入场景">Play scene</button>
            <a class="secondary series-link" href="world/{lead["challenge"]}/index.html">
              <span data-zh="邮差画廊">Postman gallery</span>
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16m-7-7 7 7-7 7"/></svg>
            </a>
            <a class="expand" href="{scene}" target="_blank" rel="noopener" aria-label="Open full scene" data-zh-label="打开完整场景">
              <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4h6v6m0-6-6 6m-4 10H4v-6m0 6 6-6"/></svg>
            </a>
          </div>
          <div class="shot-controls js-only" role="group" aria-label="Scene stills" data-zh-label="场景剧照">
            <span class="shot-index" aria-live="polite">01</span>
            <span class="shot-progress" aria-hidden="true"></span>
            <span>{len(shots):02}</span>
            <button type="button" aria-label="Previous still" data-zh-label="上一张"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14 5-7 7 7 7"/></svg></button>
            <button type="button" aria-label="Next still" data-zh-label="下一张"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m10 5 7 7-7 7"/></svg></button>
          </div>
        </figcaption>
      </figure>''',
        "FEATURED": f'''        <figure class="featured">
          <div class="preview-stage">
            <a class="featured-cover" href="{href}" target="_blank" rel="noopener" aria-label="{model} — {title}">{preview(featured)}</a>
          </div>
          <figcaption class="featured-caption">
            <div>
              <p class="label" data-zh="骑行 3D 精选">Featured · 3D cycling</p>
              <p class="featured-title">{model} <span>· {title}</span></p>
              <p class="featured-note" data-zh="{escape(description["zh"])}">{escape(description["en"])}</p>
            </div>
            <div class="featured-actions">
              <button class="preview-interact js-only" type="button" data-zh="试玩">Play here</button>
              <a class="text-link" href="{href}" target="_blank" rel="noopener" data-zh="完整场景 ↗">Full scene ↗</a>
            </div>
          </figcaption>
        </figure>''',
        "TOTAL": f'            <p id="results-status" class="label" role="status">{len(works)} works</p>',
        "FAMILIES": "\n".join(f'              <option value="{escape(family)}">{escape(family)}</option>' for family in families),
        "CARDS": cards(works),
        "EXAMPLE": f'          <a id="example-comparison" class="text-link js-only" href="?compare={a},{b}#worlds" data-zh="查看示例对照 →">View an example →</a>',
    }


def md_text(value):
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|")


def readme_sections(catalog, featured, world, lead, language):
    zh = language == "zh"
    cycling_name = "鹈鹕骑行 3D" if zh else "3D cycling"
    postman_name = "鹈鹕邮差" if zh else "The Pelican Postman"
    total = len(catalog["works"])
    comparison = SITE + "?compare=" + ",".join(catalog["example"]) + "#worlds"
    summary = f"共 {total} 件作品" if zh else f"{total} scenes"
    compare = "打开示例对照" if zh else "Compare two rides"

    def cover(work, label):
        image = quote(work.get("cover") or work["image"])
        return f'[<img src="./{image}" alt="{label}" width="480">]({SITE + quote(work["path"])})'

    def links(work, demo):
        path = quote(work["path"])
        name = md_text(work["model"])
        source = "源码" if zh else "Source"
        links = f'[{name}]({SITE + path}) · [{source}](./{path})'
        if demo:
            links += f' · [GIF](./{quote(demo)})'
        return links

    featured_lines = [
        f'| [{cycling_name} · {total - len(world)}]({SITE}#gallery) | [{postman_name} · {len(world)}]({SITE}world/{lead["challenge"]}/) |',
        "| :---: | :---: |",
        f'| {cover(featured, cycling_name)} | {cover(lead, postman_name)} |',
        f'| {links(featured, catalog["featured"].get("demo"))} | {links(lead, lead.get("demo"))} |',
        "",
        f'<p align="center"><a href="{comparison}"><strong>{compare} →</strong></a> · '
        f'<a href="./WORKS.md">{summary}</a> · <a href="./LICENSE">Apache 2.0</a></p>',
    ]
    batches = defaultdict(lambda: defaultdict(list))
    for work in catalog["works"]:
        if work.get("addedOn"):
            topic = cycling_name
            if "challenge" in work:
                topic = md_text(work["title"]) if zh else postman_name
            batches[work["addedOn"]][topic].append(f'[{md_text(display_name(work))}]({SITE + quote(work["path"])})')
    lines = []
    separator = "、" if zh else ", "
    for added_on in sorted(batches, reverse=True)[:3]:
        for topic, items in batches[added_on].items():
            lines.append(f"- **{added_on}** · {topic} · {separator.join(items)}")
    return {"FEATURED": "\n".join(featured_lines), "LATEST": "\n".join(lines)}


def world_card(work):
    prefix = f'world/{work["challenge"]}/'
    href = quote(work["path"].removeprefix(prefix))
    images = [quote(image.removeprefix(prefix)) for image in work.get("stills", [])]
    if work.get("image"):
        images.insert(0, quote(work["image"].removeprefix(prefix)))
    cover = f'<img src="{images[0]}" alt="" width="1440" height="810" loading="lazy">' if images else preview(work)
    thumbs = ""
    if len(images) > 1:
        shot_names = ["The Pelican Postman", "The Long Street at Sea", "A Giant Shadow in the Deep", "The Grand Migration of Countless Whales"]
        buttons = []
        for i, src in enumerate(images, 1):
            label = shot_names[i - 1] if len(images) == 4 else f"{i} / {len(images)}"
            buttons.append(
                f'<button type="button" aria-pressed="{str(i == 1).lower()}" aria-label="{label}" title="{label}"><img src="{src}" alt="" loading="lazy"></button>'
            )
        thumbs = '<div class="stills js-only">' + "".join(buttons) + "</div>"
    info = " · ".join(filter(None, [work.get("effort"), work.get("tool"), work["prompt"].upper()]))
    metadata = "<br>".join(filter(None, [escape(info), duration_html(work)]))
    day = work.get("testedOn") or ""
    return f'''    <article class="postcard" id="{work["id"]}">
      <div class="scene">
        <a href="{href}" aria-label="{escape(display_name(work))}">{cover}</a>
      </div>
      <div class="postcard-info">
        <div>
          <div class="work-heading"><time class="label">{day}</time>{source_link(work)}</div>
          <h2>{escape(work["model"])}</h2>
          <p class="settings">{metadata}</p>{submission_credit(work, "          ")}
        </div>
        {thumbs}
        <div class="world-actions">
          <a class="primary" href="{href}" target="_blank" rel="noopener" data-zh="打开作品 ↗">Open work ↗</a>
          <button class="secondary js-only" type="button" aria-pressed="false">
            <span data-zh="试玩">Play here</span>
            <span hidden data-zh="退出交互">Exit interaction</span>
          </button>
        </div>
      </div>
    </article>'''


def world_table(world):
    lines = ["| 题目 | 模型与设置 | 执行耗时 | 投测日期 | 提示词 | 作品 |", "| --- | --- | --- | --- | --- | --- |"]
    for work in world:
        path = quote(work["path"])
        language = work["prompt"]
        prompt = f'./world/{work["challenge"]}/prompt.{language}.md'
        columns = [
            md_text(work["title"]), md_text(display_name(work)), duration_label(work, "zh") or "—",
            work.get("testedOn") or "—",
            f"[{language.upper()}]({prompt})",
            f"[体验]({SITE + path}) · [HTML](./{path})",
        ]
        lines.append("| " + " | ".join(columns) + " |")
    return "\n".join(lines)


def works_markdown(works, world):
    families = defaultdict(list)
    for work in works:
        families[work["family"]].append(work)
    sections = [
        "# Pelecanus 作品索引",
        f'[项目说明](./README.md) · [鹈鹕世界](#鹈鹕世界) · [鹈鹕骑行 3D](#鹈鹕骑行-3d) · [在线画廊]({SITE})',
        f'共 {len(works) + len(world)} 件作品，鹈鹕世界 {len(world)} 件，鹈鹕骑行 3D {len(works)} 件。',
        'Codex 执行耗时按作品生成和续跑各轮的计时相加，合计后四舍五入到秒。轮次之间的等待和后续视频制作不计入。≥ 表示只有续跑轮次的耗时可核实。',
        "## 鹈鹕世界",
        world_table(world),
        "## 鹈鹕骑行 3D",
        f'[浏览骑行画廊]({SITE}#gallery) · [并排对照]({SITE}#worlds)',
        'Antigravity 耗时取主会话中生成和续跑时段，扣除中断后等待恢复的时间，按秒取整。历史数据见[掘金测评文章](https://juejin.cn/post/7684937171811221513)。',
        " · ".join(f'[{family}](#{family.lower().replace(" ", "-")})' for family in sorted(families, key=str.casefold)),
    ]
    for family in sorted(families, key=str.casefold):
        lines = [f"### {family}", "", "| 模型 | 运行工具 | 推理档位 | 执行耗时 | 收录日期 | 作品 |", "| --- | --- | --- | --- | --- | --- |"]
        for work in families[family]:
            path = quote(work["path"])
            columns = [md_text(work.get(field) or "—") for field in ("model", "tool", "effort")]
            columns.extend((duration_label(work, "zh") or "—", work.get("addedOn") or "—"))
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
    catalog, works, featured, world, lead = load_catalog()
    counts = f"{len(world)} world, {len(works)} cycling"
    index, archive = ROOT / "index.html", ROOT / "WORKS.md"
    outputs = {
        index: fill_sections(index.read_text(encoding="utf-8"), html_sections(catalog, works, featured, lead)),
        archive: works_markdown(works, world),
    }
    for filename, language in (("README.md", "zh"), ("README.en.md", "en")):
        readme = ROOT / filename
        sections = readme_sections(catalog, featured, world, lead, language)
        outputs[readme] = fill_sections(readme.read_text(encoding="utf-8"), sections)
    for gallery in ROOT.glob("world/*/index.html"):
        cards = [world_card(work) for work in world if work["challenge"] == gallery.parent.name]
        outputs[gallery] = fill_sections(gallery.read_text(encoding="utf-8"), {"WORLD": "\n".join(cards)})
    stale = [path for path, output in outputs.items() if not path.exists() or path.read_text(encoding="utf-8") != output]
    if args.check:
        if stale:
            parser.exit(1, f"Regenerate the catalog: {', '.join(path.name for path in stale)}\n")
        print(f"Catalog is current ({counts}).")
        return
    for path in stale:
        path.write_text(outputs[path], encoding="utf-8", newline="\n")
    print(f"Catalog generated ({counts}).")


if __name__ == "__main__":
    main()
