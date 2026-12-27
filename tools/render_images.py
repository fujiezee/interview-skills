#!/usr/bin/env python3
"""Draw the README images in English and Chinese. Needs Google Chrome.

Quotes and counts come from examples/demo-output.txt.

  python3 tools/render_images.py [--chrome <path>]
"""
import argparse
import concurrent.futures as cf
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = (ROOT / "examples/demo-output.txt").read_text(encoding="utf-8")
QUOTE = re.search(r'^P1-E1 .*"(.+)"', DEMO, re.M)[1]
FAKE = re.search(r'^Refused   "(.+)": not in the transcript', DEMO, re.M)[1]
DID, ALL = re.search(r"^F1  (\d) of (\d)", DEMO, re.M).groups()
LIKE = re.search(r"^F2  (\d) of", DEMO, re.M)[1]
NEED = re.search(r"^Wrong if  fewer than (\d)", DEMO, re.M)[1]
assert "Verdict   failed" in DEMO
THEMES = {
    "light": dict(bg="#F6F6FA", ink="#17172A", soft="#63637A", line="#D9D9E6", hit="#4338CA", mark="#DAD7FB"),
    "dark": dict(bg="#10101A", ink="#F1F1F8", soft="#9D9DB4", line="#30304A", hit="#A5A0FF", mark="#37327A"),
}
WORDS = {
    "en": dict(
        head=("What did they", "really say?"), sub=("Agent skills for customer interviews,", "with every quote checked."),
        kept="In the transcript", fake="Not in the transcript, refused", mark=500,
        did=f"{DID} of {ALL} did it", like=f"{LIKE} of {ALL} liked the idea", need=f"{NEED} needed", words="only words",
        verdict="The idea did not hold up", synthetic="Made-up interviews",
        steps=(("Plan", "Wrong if", "set before you ask", "it cannot be edited"), ("Listen", "You", "talk to real people", "no invented customers"),
               ("Check", "Quotes", "word for word", "or they are refused"), ("Judge", f"{DID}/{ALL}", "people, not mentions", "a no is a result")),
        back="open questions start the next round"),
    "zh": dict(
        head=("他们到底", "说了什么？"), sub=("用户访谈 Agent Skills：", "每句引文都和原文核对"),
        kept="原文里有", fake="原文里没有，拒绝保存", mark=500,
        did=f"{ALL} 人里有 {DID} 人做过", like=f"{ALL} 人里有 {LIKE} 人说喜欢", need=f"需要 {NEED} 人", words="只是说说",
        verdict="想法不成立", synthetic="虚构的访谈",
        steps=(("计划", "错的标准", "访谈之前就写好", "写完不能改"), ("倾听", "你", "和真人聊", "不虚构客户"),
               ("核对", "原话", "一字不差", "对不上就拒绝"), ("判断", f"{DID}/{ALL}", "数人，不数次数", "不成立也是结果")),
        back="还没弄清的，变成下一轮的问题"),
}


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    space = -size * 0.03 if size > 40 and s.isascii() else 0
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" '
            f'font-family="Helvetica Neue, Arial, PingFang SC, Noto Sans CJK SC, sans-serif" letter-spacing="{space:.2f}" {extra}>{s}</text>')


def dots(x, y, n, c, filled):
    return "".join(f'<circle cx="{x + i * 40}" cy="{y}" r="13" fill="{c["hit"] if i < n and filled else c["bg"]}" '
                   f'stroke="{c["hit"] if i < n else c["line"]}" stroke-width="3"/>' for i in range(int(ALL)))


def hero(c, w):
    left, right = 640, 1216
    out = [text(64, 104, "interview-skills", 26, c["soft"], 700)]
    out += [text(64, 256 + i * 78, line, 66, c["hit"] if i else c["ink"], 700) for i, line in enumerate(w["head"])]
    out += [text(64, 420 + i * 34, line, 25, c["soft"]) for i, line in enumerate(w["sub"])]
    out += [text(left, 104, w["kept"], 20, c["soft"]), f'<rect x="{left - 8}" y="122" width="{w["mark"]}" height="44" fill="{c["mark"]}"/>',
            text(left, 154, f"“{QUOTE}”", 27, c["ink"], 700),
            text(left, 222, w["fake"], 20, c["soft"]),
            text(left, 262, f"“{FAKE}”", 27, c["soft"], extra='text-decoration="line-through"'),
            f'<line x1="{left}" x2="{right}" y1="306" y2="306" stroke="{c["line"]}" stroke-width="2"/>']
    for y, n, label, note, filled in ((366, DID, w["did"], w["need"], True), (430, LIKE, w["like"], w["words"], False)):
        out += [dots(left + 14, y - 8, int(n), c, filled), text(left + 216, y, label, 24, c["ink"], 700), text(right, y, note, 20, c["soft"], anchor="end")]
    out += [f'<line x1="{left}" x2="{right}" y1="474" y2="474" stroke="{c["line"]}" stroke-width="2"/>',
            text(left, 534, w["verdict"], 32, c["hit"], 700), text(right, 604, w["synthetic"], 16, c["soft"], anchor="end")]
    return 1280, 640, "".join(out)


def loop(c, w):
    out = []
    for i, (name, big, note, when) in enumerate(w["steps"]):
        x = 64 + i * 310
        out += [f'<circle cx="{x + 8}" cy="64" r="8" fill="{c["hit"]}"/>', text(x, 114, name, 26, c["ink"], 700),
                text(x, 196, big, 62, c["hit"] if i == 3 else c["ink"], 700),
                text(x, 238, note, 22, c["ink"]), text(x, 270, when, 20, c["soft"])]
        if i < 3:
            out.append(f'<path d="M{x + 28} 64 H{x + 296}" stroke="{c["line"]}" stroke-width="3"/>'
                       f'<path d="M{x + 286} 56 l10 8 l-10 8" fill="none" stroke="{c["soft"]}" stroke-width="3"/>')
    out.append(f'<path d="M1190 300 V322 Q1190 340 1172 340 H90 Q72 340 72 322 V304" fill="none" stroke="{c["line"]}" stroke-width="3"/>'
               f'<path d="M64 312 l8 -10 l8 10" fill="none" stroke="{c["soft"]}" stroke-width="3"/>'
               f'<rect x="441" y="322" width="380" height="36" fill="{c["bg"]}"/>')
    out += [text(631, 347, w["back"], 20, c["soft"], anchor="middle"), text(1216, 384, w["synthetic"], 16, c["soft"], anchor="end")]
    return 1280, 408, "".join(out)


def render(chrome, name, drawing, c, scale=2):
    w, h, body = drawing
    page = (f'<!DOCTYPE html><meta charset="utf-8"><style>*{{margin:0}}svg{{display:block}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{c["bg"]}"/>{body}</svg>')
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile",
                        f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                        f"--screenshot={ROOT / 'assets' / name}", src.as_uri()],
                       check=True, capture_output=True, timeout=60)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    chrome = ap.parse_args().chrome
    (ROOT / "assets").mkdir(exist_ok=True)
    jobs = [("social-preview.png", hero(THEMES["dark"], WORDS["en"]), THEMES["dark"], 1)]
    for theme, colors in THEMES.items():
        for lang, words in WORDS.items():
            suffix = f"{theme}.png" if lang == "en" else f"zh-{theme}.png"
            jobs += [(f"hero-{suffix}", hero(colors, words), colors, 2), (f"loop-{suffix}", loop(colors, words), colors, 2)]
    with cf.ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda j: render(chrome, *j), jobs))
