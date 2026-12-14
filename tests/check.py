"""Run python tests/check.py. Needs Python 3.9+, FFmpeg, ffprobe and Node.js."""
import hashlib
import json
import re
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "fx-promo"


def run(*args):
    return subprocess.check_output([str(a) for a in args], text=True)


def check_docs():
    for file in ROOT.rglob("*.md"):
        if "node_modules" in file.parts:
            continue
        for link in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
            if not link.startswith(("https:", "#")):
                assert (file.parent / link).is_file(), (file, link)
    pages = list((SKILL / "references" / "industries").glob("*.md"))
    assert len(pages) == 12
    cases = (ROOT / "docs/cases.md").read_text(encoding="utf-8")
    links = re.findall(r"https://x.com/\w+/status/\d+", cases)
    assert len(links) == 29 and len(set(links)) == 28
    assert set(links) == set(re.findall(r"https://x.com/\w+/status/\d+", "".join(
        p.read_text(encoding="utf-8") for p in pages)))
    run("node", "--check", SKILL / "scripts/render.cjs")


def check_gallery():
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    items = json.loads(re.search(r'<script id="film-data"[^>]*>(.*?)</script>', html, re.S)[1])
    script = ROOT / "scripts/build_gallery.py"
    run(sys.executable, script, "--check")
    generate = runpy.run_path(str(script))["generate"]
    data = json.loads((ROOT / "data/films.json").read_text(encoding="utf-8"))
    assert items == [{k: v for k, v in x.items() if k != "card"} for x in data["films"]]
    helper = html[html.index("function youtubeEmbed("):html.index("function embed(f)")]
    run("node", "-e", helper + """
        const assert = require('node:assert/strict');
        const url = 'https://www.youtube.com/embed/ABCDEFGHIJK';
        assert.equal(youtubeEmbed('https://www.youtube.com/watch?v=ABCDEFGHIJK&t=285s'), url+'?start=285');
        assert.equal(youtubeEmbed('https://youtu.be/ABCDEFGHIJK?t=4m45s'), url+'?start=285');
        assert.equal(youtubeEmbed(url), url);
        assert.equal(youtubeEmbed('https://example.org/watch?v=ABCDEFGHIJK'), '');
        assert.equal(youtubeEmbed('https://youtu.be/wrong'), '');
    """)
    videos = [x["video"] for x in items if x.get("video")]
    assert len(videos) == len(set(videos))
    try:
        generate(dict(data, films=data["films"] + data["films"][:1]))
    except ValueError as exc:
        assert "duplicate film ID" in str(exc)
    else:
        raise AssertionError("duplicate ID accepted")
    # A second film can belong to the same original post.
    sample = next(x for x in data["films"] if x["group"] == "热门宣传片")
    sample.update(title="Sample film", tip="Sample direction")
    extra = dict(sample, id="second-clip", title="Second film", video="https://video.twimg.com/second.mp4")
    data["films"].append(extra)
    data["tables"][0]["ids"].append(extra["id"])
    outputs = generate(data)
    for path in ["README.md", "docs/index.html", "docs/films.md", "skills/fx-promo/references/films.md"]:
        assert "Sample film" in outputs[path] and "Second film" in outputs[path], path
        assert "Sample direction" in outputs[path] or path == "README.md"
    assert f"{len(items)+1} 条收录" in outputs["README.md"]
    hot = [x for x in items if x["group"] == "热门宣传片"]
    assert hot and min(x["views"] for x in hot) >= 10000
    assert all(x["at"] and x["likes"] >= 0 and x["video"] for x in hot)
    assert [x["views"] for x in hot] == sorted((x["views"] for x in hot), reverse=True)
    ref = (SKILL / "references/films.md").read_text(encoding="utf-8")
    assert all(x["url"] in ref and x["tip"] in ref for x in hot)
    notes = (ROOT / "docs/films.md").read_text(encoding="utf-8")
    assert all(x["url"] in notes and '#film-' + x["id"] in notes for x in items)
    for x in items:
        if x.get("video"):
            assert x["video"].startswith("https://video.twimg.com/")
            assert x["poster"].startswith("https://pbs.twimg.com/")


def check_cut(folder):
    clip, spec, out = [folder / name for name in ["input.mp4", "cut.json", "out.mp4"]]
    run("ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i",
        "testsrc2=s=320x180:r=25:d=2", "-c:v", "libx264", clip)
    spec.write_text(json.dumps(dict(size=[180,320], fps=25, shots=[
        {"src": clip.name, "frames": 15, "fit": "cover"},
        {"src": clip.name, "in": 1, "frames": 10, "fit": "contain"}
    ])), encoding="utf-8")
    cmd = [sys.executable, SKILL / "scripts/cut.py", spec, out]
    valid = spec.read_text(encoding="utf8")
    for bad in [3.9, True, 0, -1, "3"]:
        invalid = json.loads(valid)
        invalid["shots"][0]["frames"] = bad
        spec.write_text(json.dumps(invalid), encoding="utf8")
        failure = subprocess.run(cmd, capture_output=True)
        assert failure.returncode != 0 and b"positive integer" in failure.stderr
        assert not out.exists()
    spec.write_text(valid, encoding="utf8")
    run(*cmd)
    meta = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-of", "json", out))
    track = meta["streams"][0]
    assert (track["width"], track["height"], int(track["nb_frames"])) == (180,320,25)
    digest = hashlib.sha256(out.read_bytes()).digest()
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    assert hashlib.sha256(out.read_bytes()).digest() == digest


if __name__ == "__main__":
    check_docs()
    check_gallery()
    with tempfile.TemporaryDirectory() as folder:
        check_cut(Path(folder))
    print("OK: links, 12 industries, case index, renderer syntax, cut timing and overwrite guard")
