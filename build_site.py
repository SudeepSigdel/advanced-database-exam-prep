#!/usr/bin/env python3
"""Build index.html + pages/*.html + assets/qa.js. Needs pandoc and node. Run: python build_site.py"""
import re, subprocess, html, json, pathlib

ROOT = pathlib.Path(__file__).parent
(ROOT / "pages").mkdir(exist_ok=True)

GROUPS = [
 ("Start here", "🚀", "Know what to study and when", [
  ("00_analysis.md", "Analysis", "Syllabus, exam pattern, frequency table, predicted questions", "🔎"),
  ("03_study_plan.md", "Study plan", "Hour-by-hour plan for tonight and tomorrow morning", "🗓️"),
  ("01_how_to_score_more.md", "How to score more", "Answer structure, time plan, partial-mark tricks", "🎯")]),
 ("Study notes", "📘", "One page per unit — every syllabus topic, with diagrams", [
  ("notes/unit_01_eer_relational.md", "Unit 1 · EER & Relational", "EER, mapping, SQL, hashing, indexing", "🧩"),
  ("notes/unit_02_object_db.md", "Unit 2 · Object & Object-Relational", "ODMG, ODL, OQL, type constructors", "📦"),
  ("notes/unit_03_query_processing.md", "Unit 3 · Query Optimization", "Heuristics, query trees, cost-based  ⭐⭐⭐", "⚙️"),
  ("notes/unit_04_distributed_nosql_bigdata.md", "Unit 4 · Distributed, NoSQL, Big Data", "Fragmentation, CAP, MapReduce, Hadoop  ⭐⭐⭐", "🌐"),
  ("notes/unit_05_advanced_models.md", "Unit 5 · Advanced Models", "Triggers, temporal, spatial, deductive, IR  ⭐⭐⭐", "🚀")]),
 ("Model answers", "✍️", "Past and predicted questions, written the way to score full marks", [
  ("answers/answers_unit_01_eer_relational.md", "Answers · Unit 1", "EER, mapping, hashing, indexing", "1️⃣"),
  ("answers/answers_unit_02_object_db.md", "Answers · Unit 2", "Object DB, ODMG, OODB vs ORDB", "2️⃣"),
  ("answers/answers_unit_03_query_processing.md", "Answers · Unit 3", "Heuristic optimization, QP steps, cost", "3️⃣"),
  ("answers/answers_unit_04_distributed_nosql_bigdata.md", "Answers · Unit 4", "DDB, fragmentation, CAP, NoSQL", "4️⃣"),
  ("answers/answers_unit_05_advanced_models.md", "Answers · Unit 5", "Triggers, spatial, deductive, temporal", "5️⃣")]),
 ("Revision", "⚡", "Last-minute material", [
  ("02_cheat_sheet.md", "Cheat sheet", "Final-hour summary of all must-know topics", "📝"),
  ("quiz/short_questions.md", "Short questions", "Click-to-reveal rapid fire", "❓"),
  ("quiz/flashcards.md", "Flashcards", "Term → definition", "🗂️")]),
]
flat = [(p, t) for _, _, _, items in GROUPS for p, t, *_ in items]
def slug(p): return pathlib.Path(p).stem + ".html"

# ---------- random-question data ----------
def inline(s):
    s = html.escape(s.strip())
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)

qa = []
unit = 1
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
    qa.append({"u": u, "t": "MCQ", "q": inline(q), "o": [html.escape(o) for o in opts], "c": ci, "a": inline(exp)})
(ROOT / "assets" / "qa.js").write_text("window.QA=" + json.dumps(qa, ensure_ascii=False) + ";", encoding="utf-8")

# ---------- shared styling ----------
CSS = r"""
:root{--bg:#f4f6fb;--card:#fff;--ink:#192033;--mut:#667089;--bd:#e2e6f0;--pri:#4f46e5;--pri2:#7c3aed;--soft:#eef0ff;--warn:#fff7e6;--warnb:#f59e0b;--code:#f1f3fa;--sh:0 1px 2px rgba(20,30,70,.06),0 8px 24px rgba(20,30,70,.06)}
[data-theme=dark]{--bg:#0e1220;--card:#171c30;--ink:#e6e9f5;--mut:#9aa3bf;--bd:#262d47;--pri:#8b8cff;--pri2:#b18cff;--soft:#1e2442;--warn:#2a2412;--warnb:#d99a1b;--code:#202744;--sh:0 1px 2px rgba(0,0,0,.3),0 8px 24px rgba(0,0,0,.25)}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;font:16px/1.65 Inter,'Segoe UI',system-ui,-apple-system,Roboto,sans-serif;color:var(--ink);background:var(--bg);transition:background .2s,color .2s}
a{color:var(--pri)}
.top{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:10px;padding:10px 18px;background:color-mix(in srgb,var(--card) 82%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--bd)}
.brand{font-weight:800;text-decoration:none;color:var(--ink);display:flex;gap:8px;align-items:center;margin-right:auto}
.brand i{font-style:normal;background:linear-gradient(135deg,var(--pri),var(--pri2));color:#fff;border-radius:9px;padding:2px 7px}
.top a.nl,.top select,.top button{font:inherit;font-size:.88rem;color:var(--ink);background:var(--card);border:1px solid var(--bd);border-radius:9px;padding:6px 11px;text-decoration:none;cursor:pointer}
.top a.nl:hover,.top button:hover,.top select:hover{border-color:var(--pri)}
main{max-width:1180px;margin:0 auto;padding:26px 18px 80px}
.layout{display:grid;grid-template-columns:minmax(0,1fr);gap:24px}
@media(min-width:1100px){.layout.has-toc{grid-template-columns:240px minmax(0,1fr)}}
aside.toc{display:none}
@media(min-width:1100px){aside.toc{display:block;position:sticky;top:76px;align-self:start;max-height:calc(100vh - 96px);overflow:auto;font-size:.84rem;background:var(--card);border:1px solid var(--bd);border-radius:14px;padding:12px;box-shadow:var(--sh)}}
aside.toc b{display:block;margin:0 0 6px;color:var(--mut);text-transform:uppercase;font-size:.7rem;letter-spacing:.08em}
aside.toc a{display:block;padding:4px 8px;border-radius:7px;color:var(--ink);text-decoration:none;line-height:1.35}
aside.toc a:hover{background:var(--soft)} aside.toc a.on{background:var(--soft);color:var(--pri);font-weight:600}
article{background:var(--card);border:1px solid var(--bd);border-radius:18px;padding:30px 38px;box-shadow:var(--sh);min-width:0}
@media(max-width:700px){article{padding:18px 16px}}
h1{font-size:2rem;line-height:1.2;margin:0 0 14px;padding-bottom:12px;background:linear-gradient(90deg,var(--pri),var(--pri2));-webkit-background-clip:text;background-clip:text;color:transparent;border-bottom:2px solid var(--bd)}
h2{font-size:1.45rem;margin:2em 0 .6em;padding:6px 0 6px 12px;border-left:5px solid var(--pri);background:linear-gradient(90deg,var(--soft),transparent)}
h3{font-size:1.15rem;margin:1.5em 0 .4em;color:var(--pri)}
table{border-collapse:separate;border-spacing:0;margin:14px 0;width:100%;font-size:.93rem;display:block;overflow-x:auto;border:1px solid var(--bd);border-radius:12px}
th,td{padding:8px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--bd)}
th{background:var(--soft);white-space:nowrap} tr:last-child td{border-bottom:0}
tbody tr:hover td{background:color-mix(in srgb,var(--soft) 50%,transparent)}
code{font-family:'Cascadia Code',Consolas,Menlo,monospace;background:var(--code);padding:1px 6px;border-radius:5px;font-size:.88em}
pre{background:var(--code);border:1px solid var(--bd);border-radius:12px;padding:12px 14px;overflow:auto}
pre code{background:none;padding:0}
pre.mermaid{background:#fff;color:#222;text-align:center;border:1px dashed #c9d0ea}
blockquote{margin:14px 0;padding:10px 16px;border-left:5px solid var(--warnb);background:var(--warn);border-radius:0 12px 12px 0}
blockquote p{margin:4px 0}
details{margin:8px 0;padding:8px 14px;border:1px solid var(--bd);border-radius:12px;background:var(--card)}
details[open]{border-color:var(--pri);background:var(--soft)}
summary{cursor:pointer;font-weight:600}
hr{border:0;border-top:1px solid var(--bd);margin:26px 0}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:20px}
.pager a{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:10px 16px;text-decoration:none;box-shadow:var(--sh)}
.pager a:hover{border-color:var(--pri)}
#totop{position:fixed;right:18px;bottom:18px;width:42px;height:42px;border-radius:50%;border:0;background:linear-gradient(135deg,var(--pri),var(--pri2));color:#fff;font-size:1.1rem;cursor:pointer;box-shadow:var(--sh);opacity:0;pointer-events:none;transition:.2s}
#totop.show{opacity:1;pointer-events:auto}
/* home */
.hero{position:relative;overflow:hidden;color:#fff;border-radius:24px;padding:42px 38px;background:linear-gradient(135deg,#4338ca,#7c3aed 55%,#db2777);box-shadow:var(--sh)}
.hero:after{content:"";position:absolute;right:-60px;top:-60px;width:260px;height:260px;border-radius:50%;background:rgba(255,255,255,.12)}
.hero h1{all:unset;display:block;font-size:2.4rem;font-weight:800;line-height:1.15}
.hero p{margin:10px 0 0;opacity:.93;max-width:640px}
.stats{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px;position:relative;z-index:1}
.stat{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.25);border-radius:14px;padding:8px 16px;backdrop-filter:blur(6px)}
.stat b{display:block;font-size:1.4rem;line-height:1.1}.stat span{font-size:.78rem;opacity:.9}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px;position:relative;z-index:1}
.btn{display:inline-block;border:0;border-radius:12px;padding:10px 18px;font:inherit;font-weight:600;cursor:pointer;text-decoration:none}
.btn.w{background:#fff;color:#4338ca}.btn.g{background:rgba(255,255,255,.18);color:#fff;border:1px solid rgba(255,255,255,.35)}
.btn.p{background:linear-gradient(135deg,var(--pri),var(--pri2));color:#fff}.btn.o{background:var(--card);color:var(--ink);border:1px solid var(--bd)}
.rq{margin:26px 0;background:var(--card);border:1px solid var(--bd);border-radius:22px;padding:24px 28px;box-shadow:var(--sh);position:relative}
.rq:before{content:"";position:absolute;left:0;top:18px;bottom:18px;width:6px;border-radius:0 6px 6px 0;background:linear-gradient(var(--pri),var(--pri2))}
.rqh{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-bottom:10px}
.rqh h2{all:unset;font-size:1.25rem;font-weight:800;margin-right:auto}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chip{border:1px solid var(--bd);background:var(--card);color:var(--ink);border-radius:99px;padding:4px 12px;font:inherit;font-size:.82rem;cursor:pointer}
.chip.on{background:var(--pri);border-color:var(--pri);color:#fff}
.tag{display:inline-block;font-size:.74rem;font-weight:700;border-radius:99px;padding:2px 10px;background:var(--soft);color:var(--pri);margin-right:6px}
.rq .q{font-size:1.25rem;font-weight:650;margin:10px 0 12px;line-height:1.4}
.opt{display:block;width:100%;text-align:left;margin:7px 0;padding:10px 14px;border:1.5px solid var(--bd);border-radius:12px;background:var(--card);color:var(--ink);font:inherit;cursor:pointer}
.opt:hover:not(:disabled){border-color:var(--pri)}.opt.ok{background:#e3f7ee;border-color:#16a36a;color:#0d5a3b}.opt.bad{background:#fdeceb;border-color:#d64545;color:#8a1c1c}
.ans{margin-top:12px;padding:12px 16px;border-radius:14px;background:var(--soft);border:1px solid var(--bd)}
.ans .lbl{font-size:.72rem;font-weight:800;letter-spacing:.08em;color:var(--pri);text-transform:uppercase}
.rqf{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.gh{display:flex;align-items:center;gap:10px;margin:34px 0 2px;font-size:1.25rem}
.gs{color:var(--mut);margin:0 0 12px;font-size:.92rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.card{display:block;background:var(--card);border:1px solid var(--bd);border-radius:16px;padding:16px 18px;text-decoration:none;color:var(--ink);box-shadow:var(--sh);transition:transform .15s,border-color .15s}
.card:hover{transform:translateY(-3px);border-color:var(--pri)}
.card .ic{font-size:1.5rem;display:block;margin-bottom:4px}.card b{display:block;color:var(--pri)}.card span.d{font-size:.86rem;color:var(--mut)}
.card.big{background:linear-gradient(135deg,var(--soft),var(--card));border-color:var(--pri)}
footer{text-align:center;color:var(--mut);font-size:.82rem;margin-top:40px}
@media print{.top,.pager,aside.toc,#totop,.rq{display:none!important}article{border:0;box-shadow:none;padding:0}body{background:#fff}}
"""

THEME_JS = """<script>
(function(){var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');document.documentElement.dataset.theme=t;
window.toggleTheme=function(){var n=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=n;localStorage.setItem('theme',n);document.getElementById('tbtn').textContent=n==='dark'?'☀️':'🌙'};
addEventListener('DOMContentLoaded',function(){document.getElementById('tbtn').textContent=t==='dark'?'☀️':'🌙';
var b=document.getElementById('totop');addEventListener('scroll',function(){b.classList.toggle('show',scrollY>500)});})})();
</script>"""

def topbar(prefix, cur=None):
    opts = '<option value="">Jump to…</option>'
    for g, ic, _, items in GROUPS:
        opts += f'<optgroup label="{g}">' + "".join(
            f'<option value="{prefix}pages/{slug(p)}"{" selected" if p == cur else ""}>{html.escape(t)}</option>' for p, t, *_ in items) + "</optgroup>"
    opts += f'<optgroup label="Practice"><option value="{prefix}quiz/quiz.html">MCQ Quiz</option><option value="{prefix}STUDY_GUIDE.html">Complete guide</option></optgroup>'
    return (f'<header class="top"><a class="brand" href="{prefix}index.html"><i>DB</i> Advanced Database</a>'
            f'<a class="nl" href="{prefix}index.html">🏠 Home</a><a class="nl" href="{prefix}quiz/quiz.html">📝 Quiz</a>'
            f'<select onchange="if(this.value)location.href=this.value">{opts}</select>'
            f'<button id="tbtn" onclick="toggleTheme()" title="Toggle dark mode">🌙</button></header>')

def fix_tables(src):
    out, fence = [], False
    for ln in src.splitlines():
        if ln.lstrip().startswith("```"): fence = not fence
        if not fence and ln.startswith("|") and out and out[-1].strip() and not out[-1].startswith("|"):
            out.append("")
        out.append(ln)
    return chr(10).join(out)

PAGE_JS = """<script src="../assets/mermaid.min.js"></script><script>
mermaid.initialize({startOnLoad:false,securityLevel:'loose',theme:'neutral'});
(async()=>{const els=[...document.querySelectorAll('pre.mermaid')];
for(let i=0;i<els.length;i++){const el=els[i],src=el.textContent;try{const r=await mermaid.render('m'+i,src);el.innerHTML=r.svg}catch(e){el.classList.add('mfail')}}
document.body.setAttribute('data-done','1')})();
(function(){const hs=[...document.querySelectorAll('article h1,article h2')],box=document.getElementById('toc');if(!box)return;
if(hs.length<3){box.parentNode.classList.remove('has-toc');box.remove();return}
box.innerHTML='<b>On this page</b>';
hs.forEach((h,i)=>{if(!h.id)h.id='h'+i;const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent.replace(/^\\d+(\\.\\d+)*\\s*/,'').slice(0,60);a.style.paddingLeft=h.tagName==='H1'?'8px':'16px';if(h.tagName==='H1')a.style.fontWeight=700;box.appendChild(a)});
const links=[...box.querySelectorAll('a')];
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>l.classList.toggle('on',l.getAttribute('href')==='#'+e.target.id))}})},{rootMargin:'-80px 0px -70% 0px'});
hs.forEach(h=>io.observe(h));})();
</script>"""

for i, (p, t) in enumerate(flat):
    src = fix_tables((ROOT / p).read_text(encoding="utf-8"))
    body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", "--no-highlight"], input=src,
                          capture_output=True, text=True, encoding="utf-8", check=True).stdout
    body = re.sub(r'<pre class="mermaid"><code>(.*?)</code></pre>', r'<pre class="mermaid">\1</pre>', body, flags=re.S)
    prev = f'<a href="{slug(flat[i-1][0])}">← {html.escape(flat[i-1][1])}</a>' if i else "<span></span>"
    nxt = f'<a href="{slug(flat[i+1][0])}">{html.escape(flat[i+1][1])} →</a>' if i < len(flat) - 1 else "<span></span>"
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(t)} — Advanced Database</title><style>{CSS}</style>{THEME_JS}</head><body>
{topbar("../", p)}<main><div class="layout has-toc"><aside class="toc" id="toc"></aside><div><article>{body}</article><div class="pager">{prev}{nxt}</div></div></div></main>
<button id="totop" onclick="scrollTo({{top:0}})">↑</button>{PAGE_JS}</body></html>"""
    (ROOT / "pages" / slug(p)).write_text(page, encoding="utf-8")

# ---------- home ----------
cards = ""
for g, ic, sub, items in GROUPS:
    cards += f'<h2 class="gh"><span>{ic}</span>{g}</h2><p class="gs">{sub}</p><div class="grid">'
    for p, t, d, e in items:
        cards += f'<a class="card" href="pages/{slug(p)}"><span class="ic">{e}</span><b>{html.escape(t)}</b><span class="d">{html.escape(d)}</span></a>'
    cards += "</div>"
cards += '<h2 class="gh"><span>🧪</span>Practice &amp; full guide</h2><p class="gs">Test yourself, or read everything in one place</p><div class="grid">'
cards += '<a class="card big" href="quiz/quiz.html"><span class="ic">📝</span><b>MCQ Quiz — 101 questions</b><span class="d">Filter by unit · instant explanations · final score</span></a>'
cards += '<a class="card big" href="STUDY_GUIDE.html"><span class="ic">📖</span><b>Complete Study Guide</b><span class="d">All notes in one scrollable page with contents</span></a>'
cards += '<a class="card big" href="STUDY_GUIDE.pdf"><span class="ic">📄</span><b>Study Guide PDF</b><span class="d">Print-ready, ~136 pages</span></a></div>'

HOME_JS = r"""<script src="assets/qa.js"></script><script>
(function(){
const $=id=>document.getElementById(id);let unit=0,cur=null,last=-1;
const names={0:'All units',1:'Unit 1',2:'Unit 2',3:'Unit 3',4:'Unit 4',5:'Unit 5'};
$('chips').innerHTML=Object.keys(names).map(k=>'<button class="chip'+(k==0?' on':'')+'" data-u="'+k+'">'+names[k]+'</button>').join('');
$('chips').onclick=e=>{const b=e.target.closest('.chip');if(!b)return;unit=+b.dataset.u;[...$('chips').children].forEach(c=>c.classList.toggle('on',c===b));next()};
function next(){const pool=QA.map((q,i)=>i).filter(i=>!unit||QA[i].u===unit);let i;do{i=pool[Math.floor(Math.random()*pool.length)]}while(pool.length>1&&i===last);last=i;cur=QA[i];draw()}
function draw(){
 $('meta').innerHTML='<span class="tag">Unit '+cur.u+'</span><span class="tag">'+cur.t+'</span>';
 $('qt').innerHTML=cur.q;$('ans').hidden=true;$('show').hidden=false;$('show').textContent='Show answer';
 const o=$('opts');o.innerHTML='';
 if(cur.o){$('show').hidden=true;cur.o.forEach((t,k)=>{const b=document.createElement('button');b.className='opt';b.innerHTML='<b>'+String.fromCharCode(65+k)+'.</b> '+t;b.onclick=()=>pick(k);o.appendChild(b)})}
}
function pick(k){const bs=[...$('opts').children];bs.forEach((b,i)=>{b.disabled=true;if(i===cur.c)b.classList.add('ok')});if(k!==cur.c)bs[k].classList.add('bad');
 $('ans').innerHTML='<div class="lbl">'+(k===cur.c?'✅ Correct':'❌ Not quite')+'</div>'+cur.a;$('ans').hidden=false}
$('show').onclick=()=>{$('ans').innerHTML='<div class="lbl">Answer</div>'+cur.a;$('ans').hidden=false;$('show').hidden=true};
$('next').onclick=next;$('rnd').onclick=()=>{next();$('rq').scrollIntoView({behavior:'smooth',block:'center'})};
document.addEventListener('keydown',e=>{if(e.key==='n'||e.key==='N')next()});
next();
})();
</script>"""

home = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Advanced Database — Exam Prep</title><style>{CSS}</style>{THEME_JS}</head><body>
{topbar("", None)}<main>
<section class="hero"><h1>Advanced Database<br>Exam Prep</h1>
<p>CSC475 · TU BSc CSIT · Semester VIII — notes, model answers, diagrams, quizzes and a cheat sheet, ordered by what the examiners actually ask.</p>
<div class="stats"><div class="stat"><b>4</b><span>past papers analysed</span></div><div class="stat"><b>5</b><span>units covered</span></div><div class="stat"><b>59</b><span>diagrams</span></div><div class="stat"><b>{len(qa)}</b><span>practice questions</span></div></div>
<div class="cta"><a class="btn w" href="pages/unit_03_query_processing.html">Start with Unit 3 →</a><button class="btn g" id="rnd">🎲 Random question</button><a class="btn g" href="pages/02_cheat_sheet.html">Cheat sheet</a></div></section>

<section class="rq" id="rq"><div class="rqh"><h2>🎲 Random question</h2><div class="chips" id="chips"></div></div>
<div id="meta"></div><div class="q" id="qt"></div><div id="opts"></div><div class="ans" id="ans" hidden></div>
<div class="rqf"><button class="btn p" id="show">Show answer</button><button class="btn o" id="next">Next question ↻ <small>(press N)</small></button></div></section>

<div style="background:var(--card);border:1px solid var(--bd);border-radius:18px;padding:16px 22px;box-shadow:var(--sh)"><b>Priority order:</b> Unit 3 → Unit 4 → Unit 5 → Unit 1 → Unit 2 &nbsp;·&nbsp; Paper: 60 marks, 3 hours — Section A 2×10, Section B 8×5</div>
{cards}
<footer>Made for tomorrow's exam. Good luck! 🍀</footer></main>
<button id="totop" onclick="scrollTo({{top:0}})">↑</button>{HOME_JS}</body></html>"""
(ROOT / "index.html").write_text(home, encoding="utf-8")
print("built index.html +", len(flat), "pages;", len(qa), "random questions")
