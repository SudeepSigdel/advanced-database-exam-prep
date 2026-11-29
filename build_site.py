#!/usr/bin/env python3
"""Build index.html, pages/*.html and assets/qa.js. Needs pandoc and node. Run: python build_site.py"""
import re, subprocess, html, json, pathlib

ROOT = pathlib.Path(__file__).parent
(ROOT / "pages").mkdir(exist_ok=True)

GROUPS = [
 ("Start here", "What to study, and in what order", [
  ("00_analysis.md", "Analysis", "Syllabus, exam pattern, question frequency, priorities, predicted questions"),
  ("03_study_plan.md", "Study plan", "Hour-by-hour plan for tonight and tomorrow morning"),
  ("01_how_to_score_more.md", "How to score more", "Answer structure, time allocation, recovering partial marks")]),
 ("Study notes", "One page per unit, covering every syllabus topic", [
  ("notes/unit_01_eer_relational.md", "Unit 1 · EER and Relational Model", "EER constraints, aggregation, ER/EER mapping, SQL, hashing, indexing"),
  ("notes/unit_02_object_db.md", "Unit 2 · Object and Object-Relational DB", "Object concepts, type constructors, ODMG, ODL, OQL, language bindings"),
  ("notes/unit_03_query_processing.md", "Unit 3 · Query Processing and Optimization", "Query trees, heuristic rules, execution plans, cost-based optimization"),
  ("notes/unit_04_distributed_nosql_bigdata.md", "Unit 4 · Distributed DB, NoSQL, Big Data", "Fragmentation, replication, architectures, CAP, MapReduce, Hadoop"),
  ("notes/unit_05_advanced_models.md", "Unit 5 · Advanced Models", "Triggers, temporal, spatial, multimedia, deductive, information retrieval")]),
 ("Model answers", "Past and predicted questions, written to the marks allotted", [
  ("answers/answers_unit_01_eer_relational.md", "Answers · Unit 1", "EER, mapping, hashing, indexing"),
  ("answers/answers_unit_02_object_db.md", "Answers · Unit 2", "Object DB, ODMG, OODB versus ORDB"),
  ("answers/answers_unit_03_query_processing.md", "Answers · Unit 3", "Heuristic optimization, query processing steps, cost"),
  ("answers/answers_unit_04_distributed_nosql_bigdata.md", "Answers · Unit 4", "Distributed DB, fragmentation, CAP, NoSQL, MapReduce"),
  ("answers/answers_unit_05_advanced_models.md", "Answers · Unit 5", "Triggers, spatial, deductive, temporal, IR")]),
 ("Revision", "For the final hours", [
  ("02_cheat_sheet.md", "Cheat sheet", "Condensed summary of every must-know topic"),
  ("quiz/short_questions.md", "Short questions", "Rapid-fire questions with hidden answers"),
  ("quiz/flashcards.md", "Flashcards", "Key terms and definitions")]),
]
flat = [(p, t) for _, _, items in GROUPS for p, t, _ in items]
def slug(p): return pathlib.Path(p).stem + ".html"

# ---------- random-question data ----------
def inline(s):
    s = html.escape(s.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)

qa, unit = [], 1
for blk in (ROOT / "quiz/short_questions.md").read_text(encoding="utf-8").split("\n## ")[1:]:
    m = re.match(r"Unit (\d)", blk)
    unit = int(m.group(1)) if m else unit
    for q, a in re.findall(r"<summary>\s*\d+\.\s*(.*?)</summary>\s*(.*?)</details>", blk, flags=re.S):
        qa.append({"u": unit, "t": "Short question", "q": inline(q), "a": inline(re.sub(r"\s*\n\s*", " ", a))})
node = ("const s=require('fs').readFileSync('quiz/quiz.html','utf8');"
        "const a=s.indexOf('const Q = [')+10,b=s.indexOf('\\n];',a)+3;"
        "console.log(JSON.stringify(eval(s.slice(a,b-1))))")
mcq = json.loads(subprocess.run(["node", "-e", node], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True).stdout)
for u, q, opts, ci, exp in mcq:
    qa.append({"u": u, "t": "Multiple choice", "q": inline(q), "o": [html.escape(o) for o in opts], "c": ci, "a": inline(exp)})
(ROOT / "assets" / "qa.js").write_text("window.QA=" + json.dumps(qa, ensure_ascii=False) + ";", encoding="utf-8")

# ---------- content clean-up ----------
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-⛿⭐⬆️‍]")
def clean_md(src):
    out, fence = [], False
    for ln in src.splitlines():
        if ln.lstrip().startswith("```"): fence = not fence
        if not fence and ln.startswith("|") and out and out[-1].strip() and not out[-1].startswith("|"):
            out.append("")  # GFM tables need a blank line before them
        out.append(ln)
    s = chr(10).join(out)
    s = re.sub(r"(?:⭐\s*)+(MUST-KNOW|Must-know|IMPORTANT|Important|GOOD TO KNOW|Good to know)", r"\1", s)
    return s

def clean_html(b):
    b = re.sub(r'<pre class="mermaid"><code>(.*?)</code></pre>', r'<pre class="mermaid">\1</pre>', b, flags=re.S)
    for emo, cls in (("🔥", "imp"), ("💡", "tip"), ("⚠", "warn")):
        b = re.sub(r"<blockquote>(\s*<p>)\s*" + emo, rf'<blockquote class="{cls}">\1', b)
    b = b.replace("✅", "✓").replace("❌", "✗")
    b = b.replace("⭐⭐⭐", '<span class="pri p3">Must-know</span>').replace("⭐⭐", '<span class="pri p2">Important</span>')
    b = b.replace("⭐", '<span class="pri p1">Good to know</span>')
    b = EMOJI.sub("", b)
    b = re.sub(r"<table>(.*?)</table>", r'<div class="tw"><table>\1</table></div>', b, flags=re.S)
    return b

# ---------- shell ----------
THEME = """<script>(function(){var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');document.documentElement.dataset.theme=t;
window.toggleTheme=function(){var n=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=n;localStorage.setItem('theme',n);lab()};
function lab(){var b=document.getElementById('tbtn');if(b)b.textContent=document.documentElement.dataset.theme==='dark'?'Light mode':'Dark mode'}
addEventListener('DOMContentLoaded',lab)})();</script>"""

def sidebar(pre, cur):
    s = f'<a href="{pre}index.html" class="{"on" if cur == "home" else ""}">Overview</a>'
    for g, _, items in GROUPS:
        s += f"<h4>{g}</h4>" + "".join(
            f'<a href="{pre}pages/{slug(p)}" class="{"on" if p == cur else ""}">{html.escape(t)}</a>' for p, t, _ in items)
    s += f'<h4>Practice</h4><a href="{pre}quiz/quiz.html" class="{"on" if cur == "quiz" else ""}">Multiple-choice quiz</a>'
    s += f'<a href="{pre}STUDY_GUIDE.html">Complete guide (single page)</a><a href="{pre}STUDY_GUIDE.pdf">Complete guide (PDF)</a>'
    return s

def shell(pre, cur, title, inner, head="", tail="", cls=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><link rel="stylesheet" href="{pre}assets/site.css">{THEME}{head}</head><body>
<header class="top"><button class="ibtn menu" onclick="document.body.classList.toggle('nav-open')">Menu</button>
<a class="brand" href="{pre}index.html">Advanced Database<small>CSC475 · Exam preparation</small></a><span class="sp"></span>
<button class="ibtn" id="tbtn" onclick="toggleTheme()">Dark mode</button></header>
<nav class="side">{sidebar(pre, cur)}</nav>
<main class="{cls}">{inner}</main>{tail}</body></html>"""

PAGE_JS = """<script src="../assets/mermaid.min.js"></script><script>
mermaid.initialize({startOnLoad:false,securityLevel:'loose',theme:'neutral',fontFamily:'Segoe UI, system-ui, sans-serif'});
(async()=>{const els=[...document.querySelectorAll('pre.mermaid')];
for(let i=0;i<els.length;i++){const el=els[i],src=el.textContent;try{const r=await mermaid.render('m'+i,src);el.innerHTML=r.svg}catch(e){el.classList.add('mfail')}}
document.body.setAttribute('data-done','1')})();
(function(){const hs=[...document.querySelectorAll('article h1,article h2')],box=document.getElementById('toc');if(!box)return;
if(hs.length<3){box.remove();document.querySelector('main').classList.remove('has-toc');return}
box.innerHTML='<b>On this page</b>';
hs.forEach((h,i)=>{if(!h.id)h.id='h'+i;const c=h.cloneNode(true);c.querySelectorAll('.pri').forEach(x=>x.remove());
const a=document.createElement('a');a.href='#'+h.id;a.textContent=c.textContent.trim().slice(0,56);if(h.tagName==='H2')a.className='l2';box.appendChild(a)});
const links=[...box.querySelectorAll('a')];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(l=>l.classList.toggle('on',l.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-70px 0px -72% 0px'});
hs.forEach(h=>io.observe(h));
document.querySelectorAll('.side a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('nav-open')));
})();
</script>"""

for i, (p, t) in enumerate(flat):
    body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--no-highlight"], input=clean_md((ROOT / p).read_text(encoding="utf-8")),
                          capture_output=True, text=True, encoding="utf-8", check=True).stdout
    body = clean_html(body)
    prev = f'<a href="{slug(flat[i-1][0])}"><small>Previous</small>{html.escape(flat[i-1][1])}</a>' if i else "<span></span>"
    nxt = f'<a href="{slug(flat[i+1][0])}" style="text-align:right"><small>Next</small>{html.escape(flat[i+1][1])}</a>' if i < len(flat) - 1 else "<span></span>"
    inner = f'<div class="doc"><article>{body}<div class="pager">{prev}{nxt}</div></article><aside class="toc" id="toc"></aside></div>'
    (ROOT / "pages" / slug(p)).write_text(
        shell("../", p, f"{t} — Advanced Database", inner, tail=PAGE_JS, cls="has-toc"), encoding="utf-8")

# ---------- home ----------
idx = ""
for g, sub, items in GROUPS:
    idx += f'<h2>{g}</h2><p class="sub">{sub}</p>'
    idx += "".join(f'<a class="row" href="pages/{slug(p)}"><span class="t">{html.escape(t)}</span><span class="d">{html.escape(d)}</span></a>' for p, t, d in items)
idx += '<h2>Practice</h2><p class="sub">Test yourself, or read everything in one place</p>'
idx += '<a class="row" href="quiz/quiz.html"><span class="t">Multiple-choice quiz</span><span class="d">101 questions, filterable by unit, with explanations and a final score</span></a>'
idx += '<a class="row" href="STUDY_GUIDE.html"><span class="t">Complete guide</span><span class="d">All notes, answers and the cheat sheet on one page, with a table of contents</span></a>'
idx += '<a class="row" href="STUDY_GUIDE.pdf"><span class="t">Complete guide (PDF)</span><span class="d">Print-ready version</span></a>'

units = "".join(f'<option value="{k}">Unit {k}</option>' for k in range(1, 6))
inner = f"""<div class="doc"><article>
<h1>Advanced Database</h1>
<p class="lede">Study material for CSC475 (TU BSc CSIT, Semester VIII), organised by how often each topic has appeared in past papers.</p>
<div class="facts"><span><b>4</b>past papers analysed</span><span><b>5</b>units</span><span><b>59</b>diagrams</span><span><b>{len(qa)}</b>practice questions</span><span><b>60</b>marks, 3 hours</span></div>

<section class="practice" id="rq"><div class="ph"><span class="lbl">Practice question</span>
<select id="unitSel" aria-label="Filter by unit"><option value="0">All units</option>{units}</select></div>
<div class="pbody"><div class="meta" id="meta"></div><p class="pq" id="qt"></p><div id="opts"></div><div class="reveal" id="ans" hidden></div></div>
<div class="pf"><button class="btn primary" id="show">Show answer</button><button class="btn" id="next">Next question<kbd>N</kbd></button></div></section>

<div class="idx">{idx}</div>
<footer class="site">Paper pattern: Section A, two of three questions at 10 marks; Section B, eight of nine at 5 marks. Suggested order of study: Unit 3, 4, 5, 1, 2.</footer>
</article></div>"""

HOME_JS = r"""<script src="assets/qa.js"></script><script>
(function(){const $=id=>document.getElementById(id);let unit=0,cur=null,last=-1;
$('unitSel').onchange=e=>{unit=+e.target.value;next()};
function next(){const pool=QA.map((q,i)=>i).filter(i=>!unit||QA[i].u===unit);let i;do{i=pool[Math.floor(Math.random()*pool.length)]}while(pool.length>1&&i===last);last=i;cur=QA[i];draw()}
function draw(){$('meta').textContent='Unit '+cur.u+'  ·  '+cur.t;$('qt').innerHTML=cur.q;$('ans').hidden=true;$('ans').className='reveal';
 const o=$('opts');o.innerHTML='';const mc=!!cur.o;$('show').hidden=mc;
 if(mc)cur.o.forEach((t,k)=>{const b=document.createElement('button');b.className='opt';b.innerHTML='<b>'+String.fromCharCode(65+k)+'</b><span>'+t+'</span>';b.onclick=()=>pick(k);o.appendChild(b)})}
function pick(k){const bs=[...$('opts').children];bs.forEach((b,i)=>{b.disabled=true;if(i===cur.c)b.classList.add('ok')});if(k!==cur.c)bs[k].classList.add('bad');
 $('ans').className='reveal '+(k===cur.c?'ok':'bad');$('ans').innerHTML='<span class="lbl">'+(k===cur.c?'Correct':'Incorrect')+'</span>'+cur.a;$('ans').hidden=false}
$('show').onclick=()=>{$('ans').innerHTML='<span class="lbl">Answer</span>'+cur.a;$('ans').hidden=false;$('show').hidden=true};
$('next').onclick=next;document.addEventListener('keydown',e=>{if((e.key==='n'||e.key==='N')&&!/SELECT|INPUT/.test(document.activeElement.tagName))next()});
document.querySelectorAll('.side a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('nav-open')));
next()})();
</script>"""
(ROOT / "index.html").write_text(shell("", "home", "Advanced Database — Exam preparation", inner, tail=HOME_JS), encoding="utf-8")
print("built index.html +", len(flat), "pages;", len(qa), "practice questions")
