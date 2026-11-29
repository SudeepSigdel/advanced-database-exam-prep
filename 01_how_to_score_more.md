# 01 — How to Score More (Answer-Writing Strategy)

## 1. Know the paper
- **Section A:** 3 questions → do **2** → **10 marks each** (~25 min each).
- **Section B:** 9 questions → do **8** → **5 marks each** (~9–10 min each).
- Total 60 marks, 3 hours (180 min). Pass = 24.

## 2. Time plan (180 min)
| Block | Time | Action |
|---|---|---|
| Read paper, choose questions | **5 min** | Mark which 2 of Section A and which 8 of Section B you'll do |
| **Section B first** (8 × 9 min) | **72 min** | Easy marks; quick wins build confidence |
| **Section A** (2 × 28 min) | **56 min** | Spend the time on diagrams + examples |
| Spare / finishing incomplete | **30 min** | Add diagrams, examples, tables |
| Final review | **10 min** | Question numbers, parts answered, neat headings |
| Buffer | 7 min | |

> 💡 If you feel strong in Section A, do it first while fresh — but **never leave Section B parts unanswered**: each question has 2–3 parts and each part earns marks.

**Choosing questions (using past patterns):**
- Section A: pick **query optimization**, **distributed DB** and the **third** you know best (EER / object DB / spatial+trigger).
- Section B: pick the "definition + example" ones: CAP, NoSQL, triggers, fragmentation, aggregation, ODMG, hashing, big data.
- Skip: questions where you can't write **at least 5 relevant points**.

## 3. Structure by question type

| Type | Formula |
|---|---|
| **Define / What is X?** | 1-line definition → 3–5 key points → example/diagram |
| **Explain X** | Intro (1–2 lines) → body in **numbered points** (bold keywords) → diagram → example → conclusion line |
| **Differentiate / Compare / Distinguish** | **Table** with ≥ 6 rows (basis, A, B) + 1 example each |
| **Discuss** | Same as explain + advantages/disadvantages |
| **Short note** | Definition → features/types → diagram → use/applications |
| **Algorithm / numerical** | Given → formula → substitute → steps → **boxed answer** with unit |
| **Design (EER) + convert** | Assumptions → diagram → tables with PK/FK → note mapping rule used |
| **With example / diagram** | Always **both**, even if only one is asked |
| **List** | Numbered list, one line each, bold the term |
| **Write query/trigger/ODL** | Proper syntax, labelled parts (Event/Condition/Action), 1 line of explanation |

## 4. What makes an answer impressive
1. **Headings** for each part (e.g. `(a) Define fragmentation`, `(b) Horizontal fragmentation`) — match the question's parts.
2. **A diagram even when not asked** (query tree, CAP triangle, fragmentation, architecture). Label every box; use a pencil/ruler.
3. **A real-world example** (EMPLOYEE/DEPARTMENT, library, bank, Facebook, Google Maps).
4. **Comparison table** whenever two things are mentioned.
5. **Correct terminology** — e.g., *σ, π, ⋈, OID, extent, ECA, BASE, shard, NameNode*.
6. **Underline keywords** (examiner scans for them).
7. **Neat conclusion** — one line.
8. Write **in your own words** (paper instruction) — don't copy-paste memorized paragraphs.
9. Leave **1 line gap** between parts; number your answers properly (Q.no matches).

## 5. Recover partial marks when you only half-know
- Write the **definition** — usually 1–2 marks even if the rest is unknown.
- Draw **any relevant diagram** (even simple).
- Give an **example** (examiners reward understanding).
- List **related keywords** you do remember.
- For multi-part questions, **answer all parts**; a partial answer on each beats a perfect single part.
- For numerical: write the **formula + substitution**; method marks are awarded even if arithmetic is wrong.
- Never leave blank: write the **general concept** and tie it to the question.

## 6. Subject-specific tips from the 4 papers (2079–2082)
1. **Unit 3 (query optimization) appears every year.** Practice drawing the *initial* vs *optimized* **query tree** — it earns a big chunk of the 10 marks.
2. **Distributed DB:** always mention **transparency**, **fragmentation (H/V)**, **replication**, **architecture** — one of them is asked every year. Learn the types of transparency as a table.
3. **Triggers:** write **one complete CREATE TRIGGER example** and label **Event / Condition / Action**. Appears every year.
4. **CAP theorem:** draw the **triangle**, give **CP/AP/CA examples**.
5. **EER:** know **d/o and total/partial** symbols; the library-type design question demands a **full diagram** + **relational tables** — practise one design end-to-end.
6. **ODMG:** know the **four parts** (object model, ODL, OQL, language bindings) and write a **small ODL** (`class … extent … key … relationship … inverse`).
7. Questions often have **"What is X? Y?" two parts** — give each part its own heading.
8. The **Q12 short-notes** question mixes topics from **Units 4–5**; keep 3–4 lines + diagram for each: Big data, MapReduce, Hadoop, CAP, multimedia, IR, deductive, temporal, spatial.
9. Use **the same running example** (EMPLOYEE–DEPARTMENT–PROJECT) in all answers — saves thinking time.
10. Compare tables are asked implicitly in "difference" parts (QP vs QO, horizontal vs vertical, OODB vs ORDB, disjoint vs overlap, spec vs gen) — memorize these five tables.

## 7. Last 10 minutes
- Check every sub-part is answered.
- Add a missing diagram in white space.
- Underline keywords.
- Make sure question numbers are correct and cancelled attempts are crossed out.
