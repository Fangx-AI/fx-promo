"""Regenerate the film lists from data/films.json. Hand-written introductions stay in place."""
import argparse
from html import escape
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
GROUPS = ("热门宣传片", "官方延伸", "跨平台", "更多参考")
SKILL = "skills/fx-promo/"
PLAYER = "https://fangx-ai.github.io/fx-promo/#film-"


def read(path):
    return (ROOT / path).read_text(encoding="utf8")


def validate(data):
    films = data["films"]
    by_id = {x["id"]: x for x in films}
    if not films or len(by_id) != len(films):
        raise ValueError("Missing films or duplicate film ID")
    for key, x in by_id.items():
        if not re.fullmatch(r"[\w-]+", key) or x["group"] not in GROUPS:
            raise ValueError(f"Invalid ID or group: {key}")
        if not all(x.get(k) for k in ("title", "tip", "url", "handle")):
            raise ValueError(f"Missing details: {key}")
        urls = [x.get(k) for k in ("url", "video", "poster", "more")]
        for url in urls + [x.get("card", {}).get("cover")]:
            if url and not re.fullmatch(r'https://[^\s<>"()]+', url):
                raise ValueError(f"Invalid link: {key}")
    order = data["links"] + data["archived"]
    for table in data["tables"]:
        if not table["ids"] or table["columns"] not in (2, 3, 4):
            raise ValueError("Invalid film table")
        order.extend(table["ids"])
    if sorted(order) != sorted(by_id):
        raise ValueError("README layout must reference each film ID exactly once")
    return by_id


def notes_row(n, x):
    play = PLAYER + x["id"]
    parts = ["[{handle}]({url})".format(**x)]
    if x.get("video"):
        parts.append(f"[▶ 观看]({play})")
    if x.get("more"):
        parts.append("[YouTube]({more})".format(**x))
    if x.get("views") is not None:
        parts.append("{views:,} 浏览 · {likes:,} 赞 · {at}".format(**x))
    elif x.get("metric"):
        parts.append(x["metric"])
    return (f"### {n:02}　[{x['title']}]({play})\n\n" + " · ".join(parts)
            + "\n\n**改写建议**　" + x["tip"])


def card_html(x, columns):
    meta = x["card"]
    play = PLAYER + x["id"]
    title = escape(x["title"].replace("｜", " · ") + " · " + x["handle"])
    image = escape(meta.get("cover") or x["poster"])
    views = (x.get("views") or 0) / 10000
    if views >= 1 and "note" not in meta:
        count = f"{views:.0f}" if views >= 100 else f"{views:.1f}".removesuffix(".0")
        caption = count + "万浏览"
    else:
        sec = x.get("sec") or 0
        note = meta.get("note", f"{sec//60}:{sec%60:02}" if sec else "")
        caption = (escape(note) + " · " if note else "") + f'<a href="{play}">拍法</a>'
    return (f'<td width="{100//columns}%" valign="top" align="center"><a href="{play}">'
            f'<img width="{int(meta.get("width", 100))}%" src="{image}" alt="{title}"></a><br>'
            f'<a href="{escape(x["url"]).replace("&amp;t=", "&t=")}" title="{title}"><b>{escape(meta["label"])}</b></a>'
            f'<br><sub>{caption}</sub></td>')


def table_html(table, by_id):
    cols = table["columns"]
    cards = [card_html(by_id[key], cols) for key in table["ids"]]
    lines = ["<table>"]
    for start in range(0, len(cards), cols):
        lines.extend(["<tr>", *cards[start:start + cols], "</tr>"])
    return "\n".join(lines + ["</table>"])


def readme(data, by_id, counts):
    top, end = read("README.md").split("## 安装", 1)
    tables = data["tables"]
    if top.count("<table>") != len(tables):
        raise ValueError("Check the README table layout")
    blocks = iter(table_html(t, by_id) for t in tables)
    top = re.sub(r"<table>.*?</table>", lambda _: next(blocks), top, flags=re.S)
    covers = sum(len(t["ids"]) for t in tables)
    top = re.sub(r"\d+ 条收录 · \d+ 张封面", f"{len(by_id)} 条收录 · {covers} 张封面", top)
    top = re.sub(r"\d+ 种(?=拍法|热门拍法)", f"{counts[0]} 种", top)
    top = re.sub(r"\d+ 条资料包含 .*? 条其他参考。",
                 f"{len(by_id)} 条资料包含 {counts[0]} 条浏览过万的 X 热门作品、"
                 f"{counts[1]} 条官方延伸、{counts[2]} 条跨平台资料和 {counts[3]} 条其他参考。", top)
    intro, gallery = top.split("## ", 1)
    sections = gallery.split("\n## ")
    start = 1
    for i, section in enumerate(sections):
        last = start + section.count("<td ") - 1
        if i == len(sections) - 1:
            last += len(data["links"])
            before = section[:section.rindex("</table>") + len("</table>")]
            after = section[section.index("[查看全部作者和来源]"):]
            links = []
            for n, key in enumerate(data["links"], covers + 1):
                x = by_id[key]
                label = x.get('card', {}).get('label', x['title'])
                links.append(f"- **{n:02}**　[{label}]({x['url']}) · {x['handle']} · [拍法]({PLAYER}{key})")
            archive = []
            for n, key in enumerate(data["archived"], last + 1):
                x = by_id[key]
                archive.append(f"**{n:02}　来源归档**　[{x['title']}]({x['url']}) 的作者已删除原帖。"
                               f"保留[构思笔记]({PLAYER}{key})，原片不可播放。")
            section = "\n\n".join(filter(None, [before, "\n".join(links), *archive, after]))
        sections[i] = re.sub(r"\d+–\d+", f"{start:02}–{last:02}", section, count=1)
        start = last + 1
    return intro + "## " + "\n## ".join(sections) + "## 安装" + end


def generate(data):
    by_id = validate(data)
    films = [{k: v for k, v in x.items() if k != "card"} for x in data["films"]]
    groups = [[x for x in films if x["group"] == g] for g in GROUPS]
    hot = groups[0]
    counts = list(map(len, groups))
    payload = json.dumps(films, ensure_ascii=False, indent=1).replace("<", r"\u003c")
    html, matches = re.subn(r'(<script id="film-data"[^>]*>).*?(</script>)',
                            lambda m: m[1] + payload + m[2], read("docs/index.html"), flags=re.S)
    if matches != 1:
        raise ValueError("Expected one film-data script")
    html = re.sub(r"\d+ 条 X 原帖浏览过万", f"{len(hot)} 条 X 原帖浏览过万", html)
    notes = [read("docs/films.md").split("\n## ", 1)[0].rstrip()]
    for name, rows in zip(GROUPS, groups):
        notes.append(f"## {name} · {len(rows)} 条")
        notes.extend(notes_row(n, x) for n, x in enumerate(rows, 1))
    ref = SKILL + "references/films.md"
    skill = SKILL + "SKILL.md"

    def update_count(text):
        return re.sub(r"热门宣传片的 \d+ 种", f"热门宣传片的 {len(hot)} 种", text)

    tips = [update_count(read(ref).split("\n## ", 1)[0].rstrip())]
    tips.extend(f"## {n:02}　{x['tag']} · [{x['title']}]({x['url']})\n\n{x['tip']}"
                for n, x in enumerate(hot, 1))
    return {"README.md": readme(data, by_id, counts), "docs/index.html": html,
            "docs/films.md": "\n\n".join(notes) + "\n", ref: "\n\n".join(tips) + "\n",
            skill: update_count(read(skill))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    results = generate(json.loads(read("data/films.json")))
    changes = [p for p in results if read(p) != results[p]]
    if args.check and changes:
        raise SystemExit("Out of date: " + ", ".join(changes))
    for path in changes:
        (ROOT / path).write_bytes(results[path].encode("utf8"))
    print(f"Checked {len(results)} files, updated {len(changes)}")


if __name__ == "__main__":
    main()
