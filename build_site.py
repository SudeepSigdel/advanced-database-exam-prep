#!/usr/bin/env python3
"""Build index.html + pages/*.html from the markdown files. Needs pandoc. Run: python build_site.py"""
import re, subprocess, html, pathlib

ROOT = pathlib.Path(__file__).parent
(ROOT / "pages").mkdir(exist_ok=True)

GROUPS = [
 ("Start here", "Know what to study and when", [
  ("00_analysis.md", "Analysis", "Syllabus, exam pattern, question frequency, priorities, predicted questions"),
  ("03_study_plan.md", "Study plan", "Hour-by-hour plan for tonight and tomorrow morning"),
  ("01_how_to_score_more.md", "How to score more", "Answer structure, time plan, partial-mark tricks")]),
 ("Study notes", "One page per unit, all syllabus topics", [
  ("notes/unit_01_eer_relational.md", "Unit 1 · EER & Relational Model", "EER, mapping, SQL, hashing, indexing"),
  ("notes/unit_02_object_db.md", "Unit 2 · Object & Object-Relational DB", "ODMG, ODL, OQL, type constructors"),
  ("notes/unit_03_query_processing.md", "Unit 3 · Query Processing & Optimization", "Heuristics, query trees, cost-based"),
  ("notes/unit_04_distributed_nosql_bigdata.md", "Unit 4 · Distributed, NoSQL, Big Data", "Fragmentation, CAP, MapReduce, Hadoop"),
  ("notes/unit_05_advanced_models.md", "Unit 5 · Advanced Models", "Triggers, temporal, spatial, deductive, IR")]),
 ("Model answers", "Past and predicted questions", [
  ("answers/answers_unit_01_eer_relational.md", "Answers · Unit 1", ""),
  ("answers/answers_unit_02_object_db.md", "Answers · Unit 2", ""),
  ("answers/answers_unit_03_query_processing.md", "Answers · Unit 3", ""),
  ("answers/answers_unit_04_distributed_nosql_bigdata.md", "Answers · Unit 4", ""),
  ("answers/answers_unit_05_advanced_models.md", "Answers · Unit 5", "")]),
 ("Revision", "Last-minute material", [
  ("02_cheat_sheet.md", "Cheat sheet", "Final-hour summary of all must-know topics"),
  ("quiz/short_questions.md", "Short questions", "Click-to-reveal rapid fire"),
  ("quiz/flashcards.md", "Flashcards", "Term → definition")]),
]

CSS = """
:root{--ink:#1b1f2a;--mut:#667;--pri:#2d5bff;--bd:#dde1ea}
*{box-sizing:border-box}
body{margin:0;font:16px/1.6 'Segoe UI',system-ui,Roboto,sans-serif;color:var(--ink);background:#f6f7fb}
header.top{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--bd);padding:8px 16px;display:flex;gap:6px 14px;flex-wrap:wrap;align-items:center;font-size:.88rem}
header.top a{color:#223;text-decoration:none;padding:3px 8px;border-radius:6px}
header.top a:hover,header.top a.on{background:#eef2ff;color:var(--pri)}
header.top b{margin-right:6px}
main{max-width:1000px;margin:0 auto;padding:22px 16px 70px}
article{background:#fff;border:1px solid var(--bd);border-radius:12px;padding:22px 30px}
h1{font-size:1.9rem;border-bottom:3px solid var(--pri);padding-bottom:6px;margin-top:0}
h2{font-size:1.4rem;margin-top:1.8em;border-bottom:1px solid var(--bd);padding-bottom:3px}
h3{font-size:1.15rem;margin-top:1.4em;color:#1d3fcf}
table{border-collapse:collapse;margin:12px 0;width:100%;font-size:.93rem;display:block;overflow-x:auto}
th,td{border:1px solid var(--bd);padding:6px 9px;vertical-align:top;text-align:left}
th{background:#eef2ff} tr:nth-child(even) td{background:#fafbff}
code{font-family:Consolas,Menlo,monospace;background:#f1f3f9;padding:1px 5px;border-radius:4px;font-size:.9em}
pre{background:#f1f3f9;border:1px solid var(--bd);border-radius:8px;padding:10px 12px;overflow:auto}
pre code{background:none;padding:0}
pre.mermaid{background:#fff;text-align:center;border:1px dashed #cbd3e6}
blockquote{margin:12px 0;padding:8px 14px;border-left:5px solid #f0a020;background:#fff8e8;border-radius:6px}
details{margin:8px 0;padding:6px 12px;border:1px solid var(--bd);border-radius:8px;background:#fcfcff}
summary{cursor:pointer;font-weight:600}
.hero{background:linear-gradient(135deg,#2d5bff,#6a3df0);color:#fff;border-radius:14px;padding:28px 30px;margin-bottom:22px}
.hero h1{border:0;color:#fff;margin:0 0 4px;font-size:2rem}
.hero p{margin:4px 0;opacity:.92}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:12px}
.card{display:block;background:#fff;border:1px solid var(--bd);border-radius:12px;padding:14px 16px;text-decoration:none;color:var(--ink)}
.card:hover{border-color:var(--pri);box-shadow:0 2px 10px rgba(45,91,255,.15)}
.card b{display:block;color:var(--pri)} .card span{font-size:.88rem;color:var(--mut)}
.card.big{background:#eef2ff;border-color:#b8c6ff}
.gh{margin:26px 0 2px;font-size:1.2rem} .gs{color:var(--mut);margin:0 0 10px;font-size:.92rem}
.pager{display:flex;justify-content:space-between;margin-top:18px;gap:10px}
.pager a{background:#fff;border:1px solid var(--bd);border-radius:8px;padding:8px 14px;text-decoration:none;color:var(--pri)}
@media print{header.top,.pager{display:none}article{border:0;padding:0}}
"""

flat = [(p, t) for _, _, items in GROUPS for p, t, _ in items]
def slug(p): return pathlib.Path(p).stem + ".html"
mjs = '<script src="../assets/mermaid.min.js"></script>'
init = """<script>
mermaid.initialize({startOnLoad:false,securityLevel:'loose',theme:'neutral'});
(async()=>{const els=[...document.querySelectorAll('pre.mermaid')];
for(let i=0;i<els.length;i++){const el=els[i],src=el.textContent;
try{const r=await mermaid.render('m'+i,src);el.innerHTML=r.svg}catch(e){el.classList.add('mfail')}}
document.body.setAttribute('data-done','1')})();</script>"""

def nav(cur=None):
    links = ['<b>📚 Advanced DB</b>', f'<a href="{"../" if cur else ""}index.html" class="{"" if cur else "on"}">Home</a>']
    for p, t in flat:
        short = t.split("·")[0].strip() if "Unit" in t and "Answers" not in t else t
        links.append(f'<a href="{"" if cur else "pages/"}{slug(p)}" class="{"on" if p == cur else ""}">{html.escape(short)}</a>')
    links.append(f'<a href="{"../" if cur else ""}quiz/quiz.html">MCQ Quiz</a>')
    return '<header class="top">' + "".join(links) + "</header>"

def fix_tables(src):
    out, fence = [], False
    for ln in src.splitlines():
        if ln.lstrip().startswith("```"): fence = not fence
        if not fence and ln.startswith("|") and out and out[-1].strip() and not out[-1].startswith("|"):
            out.append("")
        out.append(ln)
    return chr(10).join(out)

for i, (p, t) in enumerate(flat):
    src = fix_tables((ROOT / p).read_text(encoding="utf-8"))
    body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--no-highlight"],
                          input=src, capture_output=True, text=True, encoding="utf-8", check=True).stdout
    body = re.sub(r'<pre class="mermaid"><code>(.*?)</code></pre>', r'<pre class="mermaid">\1</pre>', body, flags=re.S)
    prev = f'<a href="{slug(flat[i-1][0])}">← {html.escape(flat[i-1][1])}</a>' if i else "<span></span>"
    nxt = f'<a href="{slug(flat[i+1][0])}">{html.escape(flat[i+1][1])} →</a>' if i < len(flat)-1 else "<span></span>"
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(t)} — Advanced Database</title><style>{CSS}</style></head><body>
{nav(p)}<main><article>{body}</article><div class="pager">{prev}{nxt}</div></main>
{mjs}{init}</body></html>"""
    (ROOT / "pages" / slug(p)).write_text(page, encoding="utf-8")

cards = ""
for g, sub, items in GROUPS:
    cards += f'<h2 class="gh">{g}</h2><p class="gs">{sub}</p><div class="grid">'
    for p, t, d in items:
        cards += f'<a class="card" href="pages/{slug(p)}"><b>{html.escape(t)}</b><span>{html.escape(d)}</span></a>'
    cards += "</div>"
cards += '<h2 class="gh">Practice &amp; full guide</h2><p class="gs">Interactive quiz and the complete single-file guide</p><div class="grid">'
cards += '<a class="card big" href="quiz/quiz.html"><b>📝 MCQ Quiz (101 questions)</b><span>Filter by unit, instant explanations, score</span></a>'
cards += '<a class="card big" href="STUDY_GUIDE.html"><b>📖 Complete Study Guide</b><span>Everything in one scrollable page with table of contents</span></a>'
cards += '<a class="card big" href="STUDY_GUIDE.pdf"><b>📄 Study Guide PDF</b><span>Print-ready version</span></a></div>'

home = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Advanced Database — Exam Prep Home</title><style>{CSS}</style></head><body>
{nav(None)}<main>
<div class="hero"><h1>Advanced Database · Exam Prep</h1>
<p>CSC475 · TU BSc CSIT · Semester VIII · Paper: 60 marks, 3 hours (Section A: 2×10, Section B: 8×5)</p>
<p><b>Priority order:</b> Unit 3 → Unit 4 → Unit 5 → Unit 1 → Unit 2</p></div>
{cards}</main></body></html>"""
(ROOT / "index.html").write_text(home, encoding="utf-8")
print("built index.html +", len(flat), "pages")
