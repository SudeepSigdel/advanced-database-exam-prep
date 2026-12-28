# 00 — Analysis: Syllabus, Exam Pattern, Frequency & Predictions

> **Source files read (all of them):** `syllabus.txt` (CSC475 syllabus) and `question banks.txt` (4 TU papers: **2082, 2081, 2080, 2079**). Nothing was unreadable.
> *Note:* the syllabus says course no. **CSC475**, the papers print **CSC461**. Same subject — Advanced Database, Semester VIII.

---

## 1. Syllabus breakdown (Full marks 60 theory + 20 + 20 lab/internal; 3 credit hrs; 45 hrs)

| Unit | Title | Hours | Sub-topics |
|---|---|---|---|
| **1** | Enhanced Entity Relationship Model and Relational Model | **8** | ER model revised · Subclasses, superclasses & inheritance · Specialization & generalization · Constraints & characteristics of specialization/generalization · Union types · Aggregation · Relational model revised · Converting ER & EER → Relational · SQL and advanced features · File structures, **hashing**, **indexing** |
| **2** | Object and Object Relational Databases | **10** | Object database concepts · Object DB extensions to SQL · ODMG object model & **ODL** · Object DB conceptual design · **OQL** · Language binding in ODMG |
| **3** | Query Processing and Optimization | **7** | Concept of query processing · Query trees & heuristics for optimization · Choice of query execution plans · Cost-based optimization |
| **4** | Distributed Databases, NoSQL Systems, and Big Data | **12** | DDB concepts & advantages · Fragmentation, replication, allocation · Types of DDBS · DDB architectures · Intro to NoSQL · **CAP theorem** · Document, key-value, column, graph systems · Big Data · **MapReduce** · **Hadoop** |
| **5** | Advanced Database Models, Systems and Applications | **8** | Active DB & **triggers** · Temporal DB · Spatial DB · Multimedia DB · Deductive DB · Intro to Information Retrieval & Web Search |

**Weightage by hours:** U4 (12) > U2 (10) > U1 (8) = U5 (8) > U3 (7).
**Weightage in actual papers (see §3):** U3 and U4 dominate the long questions; U1/U2/U5 fill the short ones.

---

## 2. Exam pattern (inferred from the 4 papers)

**Format = standard TU BSc CSIT (Semester VIII): long-answer Section A + short-answer Section B.**

| Item | Detail |
|---|---|
| Total theory marks | **60** (pass 24) — plus 20 internal + 20 lab |
| Time | **3 hours** |
| **Section A / Group A** (long answer) | 3 questions (Q1–Q3), **attempt any TWO** → 2 × **10** = **20** marks |
| **Section B / Group B** (short answer) | 9 questions (Q4–Q12), **attempt any EIGHT** → 8 × **5** = **40** marks |
| Style | Each question usually has **2–3 linked parts** ("State CAP. What is cost-based optimization?") — answer **all parts** |
| Q12 | Usually "Write short notes on a) … b) …" (2 mini-topics) |

> The marks per question are not printed in the text file (they were in the margin); 10 / 5 is inferred because 2×10 + 8×5 = 60, which matches the standard TU scheme. **Interpretation stated, as required.**

> 💡 **Free choice:** In Section B you can skip 1 question, in Section A you skip 1. Know **at least 3 of the 4** Section A families and **9+ short topics**.

---

## 3. Question frequency table (every past question → topic)

Legend: **A** = Section A (10 marks), **B** = Section B (5 marks). ✔ = appeared.

### Unit 1 — EER, Relational, Files

| Topic / Question (grouped) | 2082 | 2081 | 2080 | 2079 | Marks | Count |
|---|---|---|---|---|---|---|
| Constraints on specialization/generalization (disjoint/overlap, total/partial) — "Discuss two main constraints" / "Distinguish disjointness vs overlap" / "Explain different constraints" | Q7, Q9 (B) | Q4 (B) | – | – | 5 | **3 Qs / 2 yrs** |
| EER features; Compare specialization with generalization | – | – | Q1 (A) | – | 10 | 1 |
| Supertype/subtype with example | Q8 (B) | – | – | – | 5 | 1 |
| Aggregation with example | – | – | Q5 (B) | Q5 (B) | 5 | **2** |
| Map EER → relations with example | Q11 (B) | – | – | – | 5 | 1 |
| Design EER (library system) + convert to relational | – | – | – | Q1 (A) | 10 | 1 |
| **Hashing** — why/how improves efficiency; primary file organization | – | Q5 (B) | Q4 (B) | – | 5 | **2** |
| **Indexing** — importance; multilevel index | – | – | – | Q4 (B) | 5 | 1 |
| Union types, SQL advanced features | – | – | – | – | – | **0 (syllabus gap)** |

### Unit 2 — Object & Object-Relational DB

| Topic / Question | 2082 | 2081 | 2080 | 2079 | Marks | Count |
|---|---|---|---|---|---|---|
| Object DB concepts; **type constructors** | – | Q1 (A) | – | Q2 (A: "concepts & features of OODB" + OR model) | 10 | **2** |
| OODB vs ORDB; object features in SQL | – | – | Q2 (A) | (Q2 partly) | 10 | 1–2 |
| **ODMG object model** (+ODL / + OQL) | – | Q6 (B) | Q6 (B) | Q6 (B) | 5 | **3** |
| Graphical notation for ODL schemas | Q10 (B) | – | – | – | 5 | 1 |
| Object persistence — naming & reachability | Q12 (B) | – | – | – | 5 | 1 |
| OQL | – | – | – | Q6 (part) | 5 | 1 |
| Language binding, Object DB conceptual design | – | – | – | – | – | **0 (gap)** |

### Unit 3 — Query Processing & Optimization (**asked EVERY year**)

| Topic / Question | 2082 | 2081 | 2080 | 2079 | Marks | Count |
|---|---|---|---|---|---|---|
| **Heuristic optimization** + main heuristics + example (SQL→relational algebra) | Q1 (A) | Q2 (A) | Q8 (B) | – | 10/5 | **3** |
| Why query optimization needed | – | Q2 (A) | Q8 (B) | Q8 (B) | 5/10 | **3** |
| Choices of query execution plans | – | – | – | Q8 (B) | 5 | 1 |
| **Query trees** — uses | – | Q7 (B) | – | – | 5 | 1 |
| **Cost-based optimization** | Q5 (B) | – | – | – | 5 | 1 |
| Steps in query processing | – | – | Q7 (B) | Q7 (B: QP vs QO) | 5 | **2** |

### Unit 4 — Distributed, NoSQL, Big Data (**the heaviest unit**)

| Topic / Question | 2082 | 2081 | 2080 | 2079 | Marks | Count |
|---|---|---|---|---|---|---|
| **DDB architectures** | Q2 (A) | Q3 (A) | – | – | 10 | **2** |
| **Types of transparency** | Q2 (A) | – | Q3 (A) | – | 10 | **2** |
| Define DDB, benefits over centralized, availability/reliability/scalability; why DDB important | – | – | Q3 (A) | Q3 (A) | 10 | **2** |
| **Fragmentation** (what, why, horizontal vs vertical) | – | Q3 (A) | Q9 (B) | Q9 (B) | 5/10 | **3** |
| Replication & allocation | Q4 (B) | – | – | – | 5 | 1 |
| **CAP theorem** | Q5 (B) | Q8 (B) | – | Q12a (B) | 5 | **3** |
| **NoSQL — features/characteristics/why essential** | Q6 (B) | – | Q10 (B) | Q10 (B) | 5 | **3** |
| **Big Data** (3 V's) | – | Q9 (B) | Q12a (B) | – | 5 | **2** |
| **MapReduce** | – | Q12a (B) | – | – | 5 | 1 |
| NoSQL types (document / key-value / column / graph), Hadoop | – | – | – | – | – | **0 (gap — likely!)** |

### Unit 5 — Advanced Models

| Topic / Question | 2082 | 2081 | 2080 | 2079 | Marks | Count |
|---|---|---|---|---|---|---|
| **Triggers / active DB** (what, uses, example) | Q3 (A part) | Q10 (B) | Q11 (B) | Q11 (B) | 5/10 | **4 — every year** |
| **Spatial DB** (vs regular; why; analysis types) | Q3 (A part) | Q11 (B) | – | Q11 (B) | 5/10 | **3** |
| Deductive DB | Q3 (A part) | – | – | Q12b (B) | 5 | **2** |
| Multimedia DB | – | Q12b (B) | – | – | 5 | 1 |
| Information retrieval | – | – | Q12b (B) | – | 5 | 1 |
| **Temporal DB** | – | – | – | – | – | **0 (gap — likely!)** |

---

## 4. Priority ranking

### ⭐⭐⭐ MUST-KNOW (every year or ≥ 3 appearances)
1. **Heuristic query optimization** + query trees + why QO is needed + SQL→relational algebra (U3) — *4/4 years*
2. **Distributed DB**: architectures, transparency, fragmentation (horizontal/vertical), replication & allocation, benefits (U4) — *4/4 years*
3. **NoSQL characteristics + CAP theorem** (U4) — *4/4 years*
4. **Triggers & active database** with example (U5) — *4/4 years*
5. **EER constraints** (disjoint/overlap, total/partial), specialization vs generalization, super/sub type, aggregation, **EER→relational mapping** (U1) — *4/4 years*
6. **ODMG object model, ODL, OQL, object-DB concepts/type constructors, OODB vs ORDB** (U2) — *4/4 years*
7. **Spatial database** (U5) — *3/4 years*
8. **Hashing / indexing** (U1) — *3/4 years*
9. **Query processing steps / QP vs QO** (U3) — *3/4 years*

### ⭐⭐ IMPORTANT
- Big Data (3 V's) & **MapReduce** & Hadoop (U4) — *2–3/4*, plus "gap" topics that the syllabus explicitly lists
- **NoSQL categories** (document, key-value, column, graph) — never asked, but named in syllabus → high chance
- Deductive DB (U5) — *2/4*
- Cost-based optimization (U3) — *1/4, core concept*
- Multimedia DB, Information Retrieval (U5) — *1/4 each*
- Object persistence (naming/reachability), graphical ODL (U2) — *1/4 each (latest paper)*
- **Temporal DB** (U5) — *never asked → overdue*
- Multilevel indexing / B+-tree (U1)

### ⭐ GOOD TO KNOW (rare)
- Union types (categories), SQL advanced features, language binding in ODMG, object DB conceptual design, types of DDBS (homogeneous/heterogeneous), Web search details.

---

## 5. Predicted questions for this year (with reasoning)

| # | Predicted question | Marks | Why |
|---|---|---|---|
| 1 | **Explain heuristic query optimization with an example; list the heuristic rules** | 10 | Asked in 3 of 4 years; U3 appears every year |
| 2 | **Explain distributed database architectures / types of transparency** | 10 | Alternates A-slot: arch (2082, 2081), transparency (2082, 2080) |
| 3 | **Define fragmentation; explain horizontal, vertical (& mixed) fragmentation with example; replication & allocation** | 5–10 | 3 of 4 years; replication/allocation only once |
| 4 | **What is CAP theorem? Explain with diagram** | 5 | 3 of 4 years |
| 5 | **Explain characteristics of NoSQL; explain types of NoSQL (document, key-value, column, graph)** | 5/10 | 3 of 4 years for characteristics; **types never asked yet** |
| 6 | **What are triggers? Write a trigger example; uses of triggers** | 5 | **Every** year |
| 7 | **EER→relational mapping with example / constraints of specialization-generalization / aggregation** | 5–10 | Core of U1; mapping asked 2082, 2079 |
| 8 | **Explain ODMG object model; ODL with example; OQL with example** | 5 | 3 of 4 years |
| 9 | **Compare OODB with ORDB; object features in SQL** | 10 | Asked 2080 + partly 2079; absent in 2082 |
| 10 | **Spatial database: why needed, types of data/queries, analysis types** | 5 | 3 of 4 years |
| 11 | **Temporal database concepts (valid time, transaction time, bitemporal)** | 5 | **Never asked** – gap; syllabus names it |
| 12 | **Short notes: MapReduce / Hadoop / Big Data** | 5 | Big Data 2 yrs; MapReduce 1 yr; Hadoop 0 (but in course objectives) |
| 13 | **Hashing — static/extendible; indexing — multilevel index/B+-tree** | 5 | 3 of 4 years |
| 14 | **Cost-based query optimization; query processing steps; QP vs QO** | 5 | Cost-based asked once only (2082); steps 2 yrs |
| 15 | **Deductive DB (facts, rules, Datalog) / Multimedia DB / Information retrieval** | 5 | Rotating short-note options in Q12 |
| 16 | **Union types / SQL advanced features** | 5 | Syllabus topics never asked |

> 🔥 **Q12 pattern:** the "short notes" question rotates over *Big data, Information retrieval, MapReduce, Multimedia DB, CAP theorem, Deductive DB*. **Not yet used:** Temporal DB, Hadoop, Spatial DB (as short note), Active DB, Object persistence, NoSQL types, Hashing, Aggregation.

---

## 6. Study depth decision (how this analysis shapes the pack)

| Order | What | Why |
|---|---|---|
| 1 | U3 + U4 (distributed, NoSQL/CAP) | highest weight in Section A |
| 2 | U5 triggers, spatial, deductive + gap topics (temporal) | repeated short Qs |
| 3 | U1 EER constraints, mapping, aggregation, hashing | 4/4 years |
| 4 | U2 ODMG / ODL / OQL / OODB vs ORDB | 4/4 years |
| 5 | Everything else (Big Data, multimedia, IR, language binding, SQL) | completeness |

---

## 7. Syllabus coverage check (every sub-topic → where it is covered)

| Syllabus sub-topic | Notes section | Gap? |
|---|---|---|
| ER model revised | Unit 1 notes | ✅ |
| Subclasses, superclasses, inheritance | Unit 1 notes | ✅ |
| Specialization & generalization | Unit 1 notes | ✅ |
| Constraints & characteristics | Unit 1 notes | ✅ |
| Union types | Unit 1 notes | ✅ |
| Aggregation | Unit 1 notes | ✅ |
| Relational model revised | Unit 1 notes | ✅ |
| Converting ER & EER → relational | Unit 1 notes | ✅ |
| SQL and advanced features | Unit 1 notes | ✅ |
| File structures, hashing, indexing | Unit 1 notes | ✅ |
| Object database concepts | Unit 2 notes | ✅ |
| Object DB extensions to SQL | Unit 2 notes | ✅ |
| ODMG object model & ODL | Unit 2 notes | ✅ |
| Object DB conceptual design | Unit 2 notes | ✅ |
| OQL | Unit 2 notes | ✅ |
| Language binding in ODMG | Unit 2 notes | ✅ |
| Concept of query processing | Unit 3 notes | ✅ |
| Query trees & heuristics | Unit 3 notes | ✅ |
| Choice of query execution plans | Unit 3 notes | ✅ |
| Cost-based optimization | Unit 3 notes | ✅ |
| DDB concepts & advantages | Unit 4 notes | ✅ |
| Fragmentation, replication, allocation | Unit 4 notes | ✅ |
| Types of DDBS | Unit 4 notes | ✅ |
| DDB architectures | Unit 4 notes | ✅ |
| Intro to NoSQL, CAP | Unit 4 notes | ✅ |
| Document / key-value / column / graph | Unit 4 notes | ✅ |
| Big Data, MapReduce, Hadoop | Unit 4 notes | ✅ |
| Active DB & triggers | Unit 5 notes | ✅ |
| Temporal DB | Unit 5 notes | ✅ |
| Spatial DB | Unit 5 notes | ✅ |
| Multimedia DB | Unit 5 notes | ✅ |
| Deductive DB | Unit 5 notes | ✅ |
| Information retrieval & web search | Unit 5 notes | ✅ |

**No gaps found.** *Interpretation notes:* (1) the 10/5 mark split is inferred; (2) the "graphical notation for ODL schemas" answer follows the Elmasri & Navathe style (boxes, single/double arrows, inheritance triangle) — adapt to whatever your class notes drew; (3) CAP classifications of products (e.g., MongoDB = CP, Cassandra = AP) are the common textbook labels and vary by configuration.
