"""Rebuilds README.md from the solution folders and revision/notes.json."""
import json, re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
notes = json.loads((ROOT / "revision/notes.json").read_text(encoding="utf-8"))
START, END = "<!-- REVISION:START -->", "<!-- REVISION:END -->"

def title_of(slug):
    words = slug.split("-")
    return " ".join(w.upper() if w in ("i", "ii", "iii") else w.capitalize() for w in words)

found = {}
for p in sorted(ROOT.iterdir()):
    m = re.match(r"(\d+)(?:-|\.\s*)(.+)", p.name)
    if not m:
        continue
    num, name = int(m[1]), m[2].strip()
    slug = name.lower().replace(" ", "-")
    code, level, title = p, notes["difficulty"].get(str(num), "?"), title_of(slug)
    if p.is_dir():
        files = sorted(f for f in p.iterdir() if f.suffix != ".md")
        if not files:
            continue
        code = files[0]
        readme = p / "README.md"
        if readme.exists():
            text = readme.read_text(encoding="utf-8")
            d = re.search(r"<h3>(Easy|Medium|Hard)</h3>", text)
            t = re.search(r">\d+\.\s*([^<]+)</a></h2>", text)
            level = d[1] if d else level
            title = t[1] if t else title
    found[num] = dict(num=num, title=title, level=level, slug=slug,
                      path=quote(code.relative_to(ROOT).as_posix()))

dot = {"Easy": "🟢", "Medium": "🟡", "Hard": "🔴", "?": "⚪"}
link = lambda q: f"[{q['title']}](https://leetcode.com/problems/{q['slug']}/)"
groups = {}
for n, q in sorted(found.items()):
    groups.setdefault(notes["problems"].get(str(n), {}).get("topic", "Unsorted"), []).append(q)
order = [g for g in dict.fromkeys(notes["topics"] + sorted(groups)) if g in groups and g != "Unsorted"] + ["Unsorted"] * ("Unsorted" in groups)
anchor = lambda g: re.sub(r"[^a-z0-9 -]", "", g.lower()).replace(" ", "-")

count = lambda level: sum(q["level"] == level for q in found.values())
out = [START, "# 🧠 LeetCode Revision Notebook", "",
       f"**{len(found)} solved** · 🟢 {count('Easy')} Easy · 🟡 {count('Medium')} Medium · 🔴 {count('Hard')} Hard", "",
       "**How to revise:** pick a problem, say the approach and complexity out loud, "
       "then click *reveal* to check. Open the code only after that.", "",
       "## Topics", "", "| Topic | Solved |", "|---|---|"]
for g in order:
    out.append(f"| [{g}](#{anchor(g)}) | {len(groups[g])} |")

for g in order:
    out += ["", f"## {g}", "", "| # | Problem | Level | Approach | Code |", "|--:|---|---|---|---|"]
    for q in groups[g]:
        note = notes["problems"].get(str(q["num"]))
        hint = "_add in notes.json_"
        if note:
            body = note["idea"]
            if note["time"]:
                body += f"<br>Time {note['time']}, space {note['space']}"
            hint = f"<details><summary>reveal</summary>{body}</details>"
        out.append(f"| {q['num']} | {link(q)} | {dot[q['level']]} {q['level']} | {hint} | [view]({q['path']}) |")
out += ["", END]
block = "\n".join(out)

readme = ROOT / "README.md"
old = readme.read_text(encoding="utf-8") if readme.exists() else ""
if START in old and END in old:
    new = old.split(START)[0] + block + old.split(END, 1)[1]
else:
    new = block + "\n" + ("\n" + old if old else "")
readme.write_text(new, encoding="utf-8")
print(f"{len(found)} problems, {len(groups.get('Unsorted', []))} unsorted")
