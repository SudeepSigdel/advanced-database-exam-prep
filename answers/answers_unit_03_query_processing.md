# Model Answers — Unit 3: Query Processing & Optimization ⭐⭐⭐

*(Sorted by priority. Marks in brackets. Write answers exactly in this shape.)*

---

## A3.1 [10 marks] Discuss the reasons for converting SQL queries into relational algebra. What is meant by heuristic optimization? Discuss the main heuristics applied during query optimization with an example. 
**Asked: 2082 Q1**

### Introduction
A user writes a query in **SQL, a declarative language** that says *what* result is wanted. The DBMS must decide *how* to compute it. To do so, the query is first translated into an **internal representation based on relational algebra**, which is then optimized.

### Reasons for converting SQL into relational algebra
1. **SQL is declarative; algebra is procedural** — algebra specifies a **sequence of operations** (σ, π, ⋈) that can be executed.
2. **Direct mapping to physical algorithms** — each algebra operator corresponds to implemented algorithms (scan, index search, join).
3. **Equivalence rules** exist — an expression can be **rewritten** into many equivalent, cheaper expressions.
4. **Tree representation** — algebra expression forms a **query tree**, easy for the optimizer to manipulate.
5. **Cost estimation** is possible for each operator.
6. SQL is split into **query blocks** (SELECT-FROM-WHERE-GROUP BY-HAVING), each translated & optimized separately (nested queries become separate blocks).

### Heuristic optimization
**Heuristic optimization** is the technique of **transforming the initial query tree into an equivalent, more efficient tree using general rules of thumb (transformation rules) without calculating actual costs.** Core principle: **apply SELECT and PROJECT first to shrink intermediate results; apply JOIN last.**

### Main heuristics
1. **Break up conjunctive selections** — σ c1∧c2∧c3 (R) → σ c1(σ c2(σ c3(R))).
2. **Push selections down** the tree as far as possible → fewer tuples early.
3. **Rearrange leaf nodes** — most restrictive selection / smallest relation first; avoid Cartesian products of big tables.
4. **Replace (Cartesian product + selection) by JOIN.**
5. **Push projections down** — keep only attributes needed later.
6. **Identify subtrees for pipelining** — pass tuples directly to next operator.

### Example
```sql
SELECT Lname FROM EMPLOYEE, WORKS_ON, PROJECT
WHERE Pname='Aquarius' AND Pnumber=Pno AND Essn=Ssn AND Bdate > '1957-12-31';
```
**(a) Initial query tree** (poor: builds EMPLOYEE × WORKS_ON × PROJECT first)
```mermaid
flowchart TD
    P0["π Lname"] --> S0["σ Pname='Aquarius' AND Pnumber=Pno AND Essn=Ssn AND Bdate>'1957-12-31'"]
    S0 --> X1["×"]
    X1 --> X2["×"]
    X1 --> PR["PROJECT"]
    X2 --> EM["EMPLOYEE"]
    X2 --> WO["WORKS_ON"]
```
**(b) Optimized query tree** (after heuristics 1–5)
```mermaid
flowchart TD
    P["π Lname"] --> J2["⋈ Essn=Ssn"]
    J2 --> J1["⋈ Pnumber=Pno"]
    J2 --> PE["π Ssn, Lname<br/>σ Bdate>'1957-12-31'<br/>EMPLOYEE"]
    J1 --> PP["π Pnumber<br/>σ Pname='Aquarius'<br/>PROJECT"]
    J1 --> PW["π Essn, Pno<br/>WORKS_ON"]
```
**Effect:** PROJECT is cut to **one** row (Aquarius) *before* joining; EMPLOYEE is filtered by birth date; unneeded columns dropped; both Cartesian products became **joins** → intermediate results are tiny.

### Conclusion
Converting SQL to algebra gives the optimizer a manipulable form, and heuristic rules (select/project early, join late) produce much cheaper plans; real systems follow this with **cost-based** choice of algorithms.

> **Why this scores full marks:** answers all **3 parts** (reasons, definition, heuristics+example), lists all **6 heuristics**, draws **before & after trees**, ends with conclusion.

---

## A3.2 [10 marks] Why do we need query optimization in databases? Explain heuristic query optimization with examples. 
**Asked: 2081 Q2** *(also 2080 Q8, 2079 Q8 at 5 marks)*

### Need for query optimization
1. One query has **many equivalent execution strategies** with **very different costs** (seconds vs hours).
2. Users write SQL without caring about efficiency; the **DBMS must choose** the strategy.
3. **Reduces disk I/O** (dominant cost), CPU, memory → **faster response**.
4. Avoids **huge intermediate results** (e.g., Cartesian product).
5. Improves **throughput** with many concurrent users.
6. Better **use of indexes**, join order, algorithms.

*Illustration:* EMPLOYEE (10,000 rows), DEPARTMENT (100). `σ dname='Research'(EMPLOYEE × DEPARTMENT)` forms 1,000,000 tuples; `EMPLOYEE ⋈ σ dname='Research'(DEPARTMENT)` filters first to 1 department → ~100× less work.

### Heuristic query optimization
Defined as in A3.1: rule-based transformation of the query tree. Principle: **SELECT/PROJECT early, JOIN late.**

**Steps/rules:** (1) break up selections (2) push selects down (3) rearrange leaves (most restrictive first) (4) × + σ → ⋈ (5) push projections down (6) pipelining.

**Example 1:** `SELECT Name FROM STUDENT S, ENROLL E WHERE S.Id = E.Sid AND E.Course = 'DB' AND S.Age > 20;`
- **Initial:** π Name ( σ S.Id=E.Sid ∧ Course='DB' ∧ Age>20 (STUDENT × ENROLL) )
- **Optimized:** π Name ( (π Id,Name σ Age>20 (STUDENT)) ⋈ Id=Sid (π Sid σ Course='DB' (ENROLL)) )

```mermaid
flowchart TD
    P["π Name"] --> J["⋈ Id = Sid"]
    J --> A["π Id, Name<br/>σ Age > 20<br/>STUDENT"]
    J --> B["π Sid<br/>σ Course = 'DB'<br/>ENROLL"]
```
**Example 2:** the EMPLOYEE–WORKS_ON–PROJECT query of A3.1 (draw both trees).

### Conclusion
Heuristic optimization is **cheap and effective**; it is the first phase, followed by **cost-based** selection.

> **Why this scores full marks:** two clear parts (need + heuristics), **two examples**, diagram, rules listed.

---

## A3.3 [5 marks] What are the uses of query trees in query processing? Explain. 
**Asked: 2081 Q7**

A **query tree** is a tree data structure that represents a relational-algebra expression: **leaves = input relations**, **internal nodes = relational operations**; the **root** produces the result; evaluation goes **bottom-up**.

**Uses:**
1. **Internal representation** of a query after parsing/translation.
2. **Shows order of execution** — operations lower in the tree run first.
3. Enables **heuristic optimization** — rules are applied by moving/merging nodes (push σ/π down, combine × and σ).
4. Helps **cost estimation** of intermediate results at each node.
5. Helps choose **join order** and **tree shape** (left-deep).
6. Identifies **subtrees for pipelining/reuse**.
7. Input for the **plan/code generator**.

```mermaid
flowchart TD
    P["π Name, Salary"] --> S["σ Salary > 30000"]
    S --> J["⋈ Dno = Dnumber"]
    J --> E["EMPLOYEE"]
    J --> D["DEPARTMENT"]
```
*(Leaves EMPLOYEE, DEPARTMENT; ⋈ runs first, then σ, then π.)*

> **Why full marks:** definition + 7 uses + small labelled tree.

---

## A3.4 [5 marks] Explain the different steps in query processing. 
**Asked: 2080 Q7**

```mermaid
flowchart TD
    A["SQL query"] --> B["Scanner, Parser, Validator"]
    B --> C["Relational algebra / Query tree"]
    C --> D["Query Optimizer"]
    D --> E["Execution plan"]
    E --> F["Code generator"]
    F --> G["Runtime database processor"]
    G --> H["Result"]
    S[("Catalog statistics")] -.-> D
```
1. **Scanning, parsing, validation** — tokens identified; syntax checked; attribute/relation names verified against schema.
2. **Translation** — to **relational algebra / query tree** (query blocks).
3. **Optimization** — heuristic rules + cost estimation using catalog → **execution plan**.
4. **Code generation** — plan converted to executable code.
5. **Execution** — the **runtime database processor** runs it and returns the result.

> **Why full marks:** flowchart + every step explained in one line each.

---

## A3.5 [5 marks] Why is query optimization essential? What is heuristic optimization? 
**Asked: 2080 Q8** — Use A3.2 "need" (6 points, 1 illustration) + A3.1 definition & 6 heuristics + small tree (Example 1).

---

## A3.6 [5 marks] What is query processing? Differentiate query processing from query optimization. 
**Asked: 2079 Q7**

**Query processing:** the **complete set of activities** to extract data from a DB — translating a high-level query to low-level operations, optimizing and executing it (steps in A3.4).
**Query optimization:** the **step within** query processing that **selects the most efficient execution strategy** among alternatives.

| Basis | Query processing | Query optimization |
|---|---|---|
| Scope | Entire pipeline | One phase |
| Aim | Correct result | Cheapest plan |
| Steps | Parse, translate, optimize, generate, execute | Heuristic rules, cost estimates, plan choice |
| Output | Result tuples | Execution plan |
| Uses | Parser, optimizer, executor | Catalog statistics, cost functions |

> **Full marks:** definitions + 5-row table.

---

## A3.7 [5 marks] Why is query optimization necessary? Illustrate the choices of query execution plans. 
**Asked: 2079 Q8**

**Necessity:** (use 4 points from A3.2 + the 1,000,000 vs 10,000 illustration.)

**Choices of execution plans:** For one query, the optimizer chooses among:
1. **Join order** — (A⋈B)⋈C vs A⋈(B⋈C) vs (A⋈C)⋈B.
2. **Selection algorithm** — full scan, binary search, primary/secondary index, hash.
3. **Join algorithm** — nested-loop, index (single-loop), sort-merge, hash join.
4. **Tree shape** — left-deep (pipeline-friendly) vs bushy.
5. **Evaluation style** — **materialized** (store intermediate result) vs **pipelined**.

**Illustration:** Query `σ Ssn='123' (EMPLOYEE)`, EMPLOYEE 2000 blocks with primary index on Ssn (x=2):
- Plan 1: linear scan = **2000** (avg 1000)
- Plan 2: binary search = ⌈log₂ 2000⌉ = **11**
- Plan 3: primary index = x + 1 = **3** ← chosen.

```mermaid
flowchart LR
    Q["Query"] --> P1["Plan 1 Linear scan: 2000"]
    Q --> P2["Plan 2 Binary search: 11"]
    Q --> P3["Plan 3 Primary index: 3"]
    P3 --> BEST["Choose Plan 3"]
```

---

## A3.8 [5 marks] What is cost-based query optimization? 
**Asked: 2082 Q5(b)**

**Definition:** Cost-based optimization **estimates the cost of several candidate execution plans using statistics from the catalog and chooses the plan with minimum estimated cost**.

**Cost components:** (1) **disk access cost** (dominant) (2) storage cost for temporary files (3) computation (CPU) cost (4) memory usage cost (5) communication cost (distributed).

**Catalog information:** number of records r, record size R, blocking factor bfr, number of blocks b, index levels x, distinct values d, selectivity sl, selection cardinality s.

**Example (nested-loop join):** b_R = 2000, b_S = 10, buffers n_B = 3. Cost = b_outer + ⌈b_outer/(n_B−2)⌉ × b_inner.
- R outer: 2000 + 2000×10 = **22,000**; S outer: 10 + 10×2000 = **20,010** → choose **S as outer**.

**Heuristic vs cost-based:** heuristic = rules only, no statistics; cost-based = numeric estimates, finds cheaper plan but overhead to compute. Practical optimizers **use both**.

> **Full marks:** definition + components + statistics + numeric example + comparison.

---

## A3.9 [10 marks] *(PREDICTED)* Explain cost-based optimization with cost formulas for selection and join. 
Answer = A3.8 expanded with the selection-cost table (linear **b**, binary **⌈log₂ b⌉**, primary index **x+1**, hash **≈1**, secondary **x+1+s**) and join methods (nested-loop, single-loop, sort-merge ≈ b_R + b_S, hash join ≈ 3(b_R+b_S)), plus the plan-selection flowchart from notes §3.5.

## A3.10 [5 marks] *(PREDICTED)* Why convert SQL into relational algebra? 
Answer = "Reasons" section of A3.1 + the nested-query/query-block example.
