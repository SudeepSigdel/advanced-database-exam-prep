# Unit 3 — Query Processing and Optimization (7 hrs) ⭐⭐⭐

> 🔥 **Asked in every paper (2079, 2080, 2081, 2082).** Master this unit first.

---

## 3.1 Concept of Query Processing ⭐⭐⭐
**Asked in:** 2080 (Q7), 2079 (Q7)

**Simple idea:** You tell the database *what* you want (SQL). The DBMS must figure out *how* to get it fast. Query processing is that "figuring out and doing" journey.

**Exam definition:** **Query processing** is the set of activities involved in **extracting data from a database** — translating a high-level query (SQL) into low-level operations, optimizing them, and **executing** to return the result.

### Steps in query processing

```mermaid
flowchart TD
    A["SQL query (high level)"] --> B["1. Scanning, Parsing and Validation"]
    B --> C["2. Translation to relational algebra<br/>(query tree / query graph)"]
    C --> D["3. Query Optimizer<br/>(heuristic + cost-based)"]
    D --> E["Execution plan"]
    E --> F["4. Code generator"]
    F --> G["5. Runtime database processor"]
    G --> H["Query result"]
    S[("System catalog<br/>statistics")] -.-> D
```

| Step | What happens |
|---|---|
| **1. Scanning** | **Scanner** identifies tokens (keywords, attribute names, relation names) |
| **Parsing** | **Parser** checks **syntax** against SQL grammar |
| **Validation** | Checks that attributes & relations **exist** in the schema and are used correctly (semantic check) |
| **2. Translation** | Query converted to an internal form: **relational-algebra expression / query tree** (SQL is split into **query blocks**) |
| **3. Optimization** | Optimizer picks the cheapest **execution plan** (heuristic rules + cost estimates) |
| **4. Code generation** | Generates code to execute the plan (compiled or interpreted) |
| **5. Runtime execution** | **Runtime DB processor** runs the code and returns the result |

### Why convert SQL queries into relational algebra? (asked 2082)
- SQL is **declarative** (what), not procedural. It does **not** give an execution strategy; relational algebra **does** (a sequence of operations).
- Algebra operators (σ, π, ⋈, ×) map **directly to physical algorithms** the DBMS has.
- Algebra has **equivalence rules** → optimizer can **rewrite** into cheaper form.
- Gives a **tree** representation → easy to apply heuristics and estimate cost.
- A complex SQL query is broken into **query blocks** (one SELECT-FROM-WHERE-GROUP BY-HAVING each) which are **translated and optimized one by one** — nested queries become separate blocks.

**Example:** `SELECT Lname FROM EMPLOYEE WHERE Salary > (SELECT MAX(Salary) FROM EMPLOYEE WHERE Dno=5);`
- Inner block: `SELECT MAX(Salary) FROM EMPLOYEE WHERE Dno=5` → `ℱ MAX Salary (σ Dno=5 (EMPLOYEE))`
- Outer block: `π Lname (σ Salary > c (EMPLOYEE))` where `c` = result of inner block.

### Query Processing vs Query Optimization (asked 2079) 

| Basis | Query Processing | Query Optimization |
|---|---|---|
| Scope | **Whole** process from SQL to result | **One step** inside processing |
| Goal | Produce the **correct result** | Find the **most efficient** plan |
| Includes | Parse, translate, optimize, generate code, execute | Heuristic rules + cost estimation + plan choice |
| Output | Final answer rows | Best **execution plan** |
| Role | The "journey" | The "route planner" |

> 💡 **TIP:** *Processing = the whole trip. Optimization = choosing the fastest road.*

---

## 3.2 Why Query Optimization? ⭐⭐⭐
**Asked in:** 2081 (Q2), 2080 (Q8), 2079 (Q8)

**Simple idea:** The same question can be answered in many ways; some take 1 second, some 1 hour. The optimizer picks the fast one.

**Exam answer points:**
- A query can be written as **many equivalent** relational-algebra expressions with **very different costs**.
- Users write SQL naively; the DBMS (not the user) should find the efficient strategy.
- Reduces **disk I/O (the main cost)**, CPU time, memory, response time.
- Gives **better throughput** for many users; saves **resources**.
- Avoids huge intermediate results (e.g., full **Cartesian product** before selection).

**Worked illustration (why order matters):** EMPLOYEE has 10,000 rows, DEPARTMENT has 100 rows; query = employees of "Research" department.
- Plan A: `σ dname='Research' (EMPLOYEE × DEPARTMENT)` → Cartesian product creates **10,000 × 100 = 1,000,000** tuples first.
- Plan B: `EMPLOYEE ⋈ σ dname='Research' (DEPARTMENT)` → select first gives **1** department row; join processes only **~10,000** comparisons. **Same answer, ~100× less work.**

---

## 3.3 Query Trees & Heuristic Optimization ⭐⭐⭐
**Asked in:** 2082 (Q1, 10 marks), 2081 (Q2, 10 marks; Q7), 2080 (Q8)

### Query tree
A **query tree** is a **tree data structure** representing a relational-algebra expression: **leaf nodes = input relations**, **internal nodes = relational algebra operations**. Execution: an internal node runs when its **child operands are available**; root = final result.

**Uses of query trees (asked 2081 Q7):**
- Provide an **internal representation** of the query after parsing.
- Show the **order of execution** of operations (bottom-up).
- Make it easy to **apply heuristic transformation rules** (move nodes, reorder).
- Help estimate **size/cost of intermediate results**.
- Allow **identification of subtrees** for pipelining / reuse.
- Used as input to the **plan generator / code generator**.

**Query graph** (alternative): relations = nodes (circles), constants = oval nodes, selection/join conditions = edges. It does **not** show an execution order (only one graph for many orders).

### Heuristic optimization
**Simple idea:** "Rules of thumb" that *almost always* make a query cheaper — mainly **reduce the size of intermediate results as early as possible**.

**Exam definition:** **Heuristic optimization** transforms the initial query tree into an **equivalent, more efficient** query tree using general **transformation rules**, without computing actual costs. It follows the principle: **perform SELECT and PROJECT operations early (to reduce tuples & columns), and JOIN/Cartesian product late.**

### Main heuristics (the rules the optimizer applies) — LEARN IN ORDER

| # | Heuristic | Meaning |
|---|---|---|
| 1 | **Break up SELECT** (cascade of σ) | σ c1 AND c2 AND c3 (R) → σ c1 (σ c2 (σ c3 (R))) — gives flexibility to move each condition |
| 2 | **Move SELECT down** the tree | Apply σ as **early** as possible to **reduce number of tuples** |
| 3 | **Rearrange leaf nodes** | Execute **most restrictive** σ (fewest tuples/smallest result) first; make sure no Cartesian product is left isolated; put smaller relation first |
| 4 | **Combine × and σ into ⋈** | σ(R × S) where condition relates R & S → **R ⋈ S** (join is far cheaper than product) |
| 5 | **Move PROJECT down** | Keep only attributes needed later → **reduce tuple size** |
| 6 | **Identify subtrees for pipelining** | Results of one operation passed on directly to next **without writing to disk** |

### Algebra equivalence (transformation) rules (supporting)
1. **Cascade of σ:** σ c1∧c2∧…∧cn (R) ≡ σ c1 (σ c2 (…σ cn (R)))
2. **Commutativity of σ:** σ c1 (σ c2 (R)) ≡ σ c2 (σ c1 (R))
3. **Cascade of π:** π List1 (π List2 (…R)) ≡ π List1 (R)
4. **Commuting σ with π:** π A1..An (σ c (R)) ≡ σ c (π A1..An (R)) *if c uses only A1..An*
5. **Commutativity of ⋈ / ×:** R ⋈ S ≡ S ⋈ R
6. **Commuting σ with ⋈:** σ c (R ⋈ S) ≡ (σ c (R)) ⋈ S *if c involves only R*
7. **Commuting π with ⋈**
8. **Commutativity of set ops** (∪, ∩ — not −)
9. **Associativity of ⋈, ×, ∪, ∩**
10. **Commuting σ with set ops**
11. **Converting (σ, ×) into ⋈:** σ c (R × S) ≡ R ⋈ c S

### Complete worked example (the classic one)
**SQL:**
```sql
SELECT Lname
FROM   EMPLOYEE, WORKS_ON, PROJECT
WHERE  Pname = 'Aquarius' AND Pnumber = Pno AND Essn = Ssn AND Bdate > '1957-12-31';
```
**Step 0 — Initial (canonical) query tree:** Cartesian products first, then one big selection, then projection. Very inefficient.

```mermaid
flowchart TD
    P0["π Lname"] --> S0["σ Pname='Aquarius' AND Pnumber=Pno AND Essn=Ssn AND Bdate>'1957-12-31'"]
    S0 --> X1["×"]
    X1 --> X2["×"]
    X1 --> PR["PROJECT"]
    X2 --> EM["EMPLOYEE"]
    X2 --> WO["WORKS_ON"]
```

**Step 1 — Move σ down** (break the selection & push each condition to the relation it concerns): `σ Pname='Aquarius'` on PROJECT, `σ Bdate>'1957-12-31'` on EMPLOYEE; join-conditions stay above the products.

**Step 2 — Rearrange leaves:** the most restrictive select (`Pname='Aquarius'` → only 1 project) goes first: PROJECT, then WORKS_ON, then EMPLOYEE (avoids a Cartesian product of two big tables).

**Step 3 — Combine × and σ into ⋈:**

**Step 4 — Move π down** (keep only Essn, Pno, Ssn, Lname etc.).

**Final optimized tree:**

```mermaid
flowchart TD
    P["π Lname"] --> J2["⋈ Essn=Ssn"]
    J2 --> J1["⋈ Pnumber=Pno"]
    J2 --> PE["π Ssn, Lname<br/>σ Bdate>'1957-12-31'<br/>EMPLOYEE"]
    J1 --> PP["π Pnumber<br/>σ Pname='Aquarius'<br/>PROJECT"]
    J1 --> PW["π Essn, Pno<br/>WORKS_ON"]
```
**Draw in exam:** draw the *before* tree and the *after* tree side by side; label each step.

> 🔥 **IMPORTANT:** The 10-mark answer = definition + **6 heuristics** + **before/after trees** + example + conclusion. Always attach an example.

### Heuristic vs cost-based (quick)
| | Heuristic | Cost-based |
|---|---|---|
| Uses | General rules | **Actual statistics & cost formulas** |
| Output | Improved tree | **Cheapest plan** among alternatives |
| Effort | Cheap to apply | Expensive to compute |
| Accuracy | Good, not always best | Better, depends on accurate statistics |

> ⚠️ **COMMON MISTAKE:** Saying "heuristic optimization uses cost estimates". It does **not** — rules only. Real optimizers **combine both**.

---

## 3.4 Choice of Query Execution Plans ⭐⭐
**Asked in:** 2079 (Q8)

**Execution plan** = the final chosen sequence of **physical operations** (including **algorithm** per operation and access paths) used to evaluate the query.

**Choices the optimizer makes:**
1. **Order of operations** (join order — e.g., (A⋈B)⋈C vs A⋈(B⋈C)).
2. **Algorithm for each operation:**
   - Selection: linear search, binary search, primary index, clustering index, secondary (B+-tree) index, hash.
   - Join: **nested-loop**, **single-loop (index-based)**, **sort-merge**, **hash join**.
3. **Access path:** use an index vs full table scan.
4. **Tree shape:** **left-deep** (right operand always a base table → good for pipelining) vs bushy.
5. **Evaluation style:** **Materialized** (write intermediate results to disk) vs **pipelined** (pass tuples on immediately, no temp files).

```mermaid
flowchart LR
    Q["Query"] --> E1["Plan 1: index scan + nested loop"]
    Q --> E2["Plan 2: full scan + hash join"]
    Q --> E3["Plan 3: sort-merge join"]
    E1 --> C1["cost 1200"]
    E2 --> C2["cost 800"]
    E3 --> C3["cost 950"]
    C2 --> BEST["Chosen: Plan 2 (cheapest)"]
```

**Illustration:** `σ ssn='123' (EMPLOYEE)` → plan 1: linear scan = **b** blocks; plan 2: use primary index on ssn = **x + 1** block accesses → choose plan 2.

---

## 3.5 Cost-Based Optimization ⭐⭐⭐
**Asked in:** 2082 (Q5)

**Simple idea:** Instead of guessing with rules, **estimate how much each plan will cost** (mostly disk reads) using numbers kept in the catalog, then **pick the cheapest**.

**Definition:** **Cost-based query optimization** estimates the **cost of many candidate execution strategies** using **statistics stored in the DBMS catalog** and selects the **lowest-cost** strategy.

### Components of cost
1. **Access cost to secondary storage** (disk I/O: read/write blocks) — **usually dominant**
2. **Disk storage cost** (temporary intermediate files)
3. **Computation cost** (CPU: search, sort, merge, compute)
4. **Memory usage cost** (buffers)
5. **Communication cost** (in distributed DBs — data transfer over network)

### Catalog statistics used
| Symbol | Meaning |
|---|---|
| **r (or \|R\|)** | number of records (tuples) in R |
| **R** | record size |
| **bfr** | blocking factor (records per block) |
| **b** | number of blocks = ⌈r / bfr⌉ |
| **x** | number of levels of an index |
| **d** | number of distinct values of an attribute |
| **sl** | **selectivity** = fraction of records satisfying a condition (0–1) |
| **s** | selection cardinality = sl × r |

### Cost of some SELECT algorithms
| Method | Cost (block accesses) |
|---|---|
| Linear search (full scan) | **b** (avg b/2 if key and found) |
| Binary search (sorted on attr) | **⌈log₂ b⌉** (+ more blocks if many matches) |
| Primary index (key equality) | **x + 1** |
| Hash key equality | **~1** |
| Secondary index (non-key) | **x + 1 + s** (worst case) |

### Cost of JOIN (R ⋈ S) — nested loop with R outer
- Cost = **b_R + (b_R × b_S) + write cost of result**
- With **n_B** buffers: **b_R + ⌈b_R / (n_B − 2)⌉ × b_S**
- Rule: **smaller relation as the outer loop**.

**Worked example.** b_R = 2000 blocks, b_S = 10 blocks, n_B = 3 buffers (so n_B−2 = 1).
- R as outer: 2000 + ⌈2000/1⌉ × 10 = 2000 + 20,000 = **22,000**
- S as outer: 10 + ⌈10/1⌉ × 2000 = 10 + 20,000 = **20,010** ← **cheaper** (smaller relation outer)
- With n_B = 12 (n_B−2 = 10): S outer = 10 + ⌈10/10⌉ × 2000 = **2,010**.

Other join methods: **single-loop join** (index on inner), **sort-merge join** (≈ b_R + b_S if already sorted), **hash join** (≈ 3(b_R + b_S)).

### Procedure
```mermaid
flowchart LR
    A["Query"] --> B["Generate candidate plans"]
    B --> C["Estimate cost of each using catalog statistics"]
    C --> D["Choose plan with minimum cost"]
```

> 🔥 **IMPORTANT:** To write 5 marks on cost-based optimization: **definition + cost components + statistics + one cost formula example + heuristic vs cost-based difference.**

> ⚠️ **COMMON MISTAKE:** Forgetting that **disk I/O dominates** cost. Also confusing "cost-based" (uses statistics) with "heuristic" (rules only).

---

## 3.6 Memory aids for Unit 3
- **"SPJ" = Select, Project early; Join late.**
- Heuristics mnemonic: **B-M-R-C-P-P** → *Break, Move select, Rearrange, Combine (×+σ→⋈), Project down, Pipeline.*
- Steps mnemonic: **S-P-V-T-O-C-R** → Scan, Parse, Validate, Translate, Optimize, Code-gen, Run.
- Analogy: heuristic = "wash the carrots *before* chopping, not after"; cost-based = "check Google Maps traffic numbers before choosing a route".
