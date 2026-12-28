## Discuss the reasons for converting SQL queries into relational algebra. What is heuristic optimization? Discuss the main heuristics with an example. | 10 | 2082:1
Keywords: declarative vs procedural; equivalence rules; query tree; query block; select early; project early; join late; cascade of σ; pipelining

**Why convert SQL into relational algebra**

1. SQL is **declarative** (what); algebra is **procedural** (how).
2. Each algebra operator maps to an **implemented algorithm**.
3. **Equivalence rules** allow rewriting into cheaper forms.
4. Algebra forms a **query tree** that is easy to manipulate and cost.
5. SQL is split into **query blocks**, each translated and optimized separately.

**Heuristic optimization** transforms the initial query tree into an equivalent, more efficient one using **general rules**, without computing costs. Principle: **SELECT and PROJECT early, JOIN late**.

**Main heuristics**

1. Break conjunctive selections into a cascade of σ.
2. Push selections down the tree.
3. Rearrange leaves so the most restrictive operation runs first.
4. Combine a Cartesian product with its selection into a **join**.
5. Push projections down.
6. Identify subtrees that can be **pipelined**.

**Example**

```sql
SELECT Lname FROM EMPLOYEE, WORKS_ON, PROJECT
WHERE Pname='Aquarius' AND Pnumber=Pno AND Essn=Ssn AND Bdate>'1957-12-31';
```

*Initial tree*

```mermaid
flowchart BT
  E[("EMPLOYEE")] --> X1["×"]
  W[("WORKS_ON")] --> X1
  X1 --> X2["×"]
  P[("PROJECT")] --> X2
  X2 --> S["σ Pname='Aquarius' AND Pnumber=Pno AND Essn=Ssn AND Bdate>'1957-12-31'"]
  S --> R["π Lname"]
```

*Optimized tree*

```mermaid
flowchart BT
  P[("PROJECT")] --> S1["σ Pname='Aquarius'"] --> P1["π Pnumber"] --> J1["⋈ Pnumber=Pno"]
  W[("WORKS_ON")] --> P2["π Essn, Pno"] --> J1
  J1 --> P3["π Essn"] --> J2["⋈ Essn=Ssn"]
  E[("EMPLOYEE")] --> S2["σ Bdate>'1957-12-31'"] --> P4["π Ssn, Lname"] --> J2
  J2 --> R["π Lname"]
```

**Effect:** PROJECT is reduced to one row before joining, EMPLOYEE is filtered early, and no Cartesian product remains.

**Conclusion.** Algebra gives the optimizer something to rewrite; heuristics rewrite it cheaply, and cost-based methods then pick algorithms.

## Why do we need query optimization? Explain heuristic query optimization with examples. | 10 | 2081:2
Keywords: equivalent plans; disk I/O; intermediate results; response time; transformation rules; select early; join late

**Need**

1. One query has many equivalent strategies with **very different costs**.
2. Users write SQL without thinking about efficiency.
3. **Disk I/O** dominates, and optimization reduces it.
4. It avoids large intermediate results.
5. It improves response time and throughput.

**Illustration.** 10,000 employees, 100 departments. Product then select builds **1,000,000** tuples; select the one department first and then join, and the work is about 10,000 comparisons.

**Heuristic optimization** rewrites the query tree with rules: (1) break σ, (2) push σ down, (3) order leaves, (4) × + σ → ⋈, (5) push π down, (6) pipeline.

**Example 1**

```sql
SELECT S.Name FROM STUDENT S, ENROLL E
WHERE S.Id = E.Sid AND E.Course = 'DB' AND S.Age > 20;
```

Initial: `π Name (σ Id=Sid ∧ Course='DB' ∧ Age>20 (STUDENT × ENROLL))`

```mermaid
flowchart BT
  S[("STUDENT")] --> A["σ Age>20"] --> PA["π Id, Name"] --> J["⋈ Id=Sid"]
  E[("ENROLL")] --> B["σ Course='DB'"] --> PB["π Sid"] --> J
  J --> P["π Name"]
```

**Example 2.** `σ Dname='Research' (EMPLOYEE × DEPARTMENT)` with the join condition becomes `EMPLOYEE ⋈ Dno=Dnumber σ Dname='Research'(DEPARTMENT)`.

**Conclusion.** Heuristic optimization is cheap and effective, but does not guarantee the best plan; cost-based optimization complements it.

## What are the uses of query trees in query processing? Explain. | 5 | 2081:7
Keywords: internal representation; leaves are relations; internal nodes are operations; bottom-up execution; rewrite rules; cost estimation; pipelining

A **query tree** represents a relational algebra expression: **leaf nodes are input relations**, **internal nodes are operations**, and the **root** gives the result. Execution is **bottom-up**.

```mermaid
flowchart BT
  E[("EMPLOYEE")] --> J["⋈ Dno=Dnumber"]
  D[("DEPARTMENT")] --> J
  J --> S["σ Salary>30000"] --> P["π Name"]
```

**Uses**

1. Internal representation of the parsed query.
2. Shows the order of execution.
3. Lets heuristic rules move and merge operations.
4. Supports cost and size estimation at each node.
5. Helps choose join order and tree shape.
6. Identifies subtrees for pipelining.
7. Input to the code generator.

**Example improvement:** moving `σ Salary>30000` below the join reduces the rows that enter it.

## Explain the different steps in query processing. | 5 | 2080:7
Keywords: scanner; parser; validator; query tree; optimizer; execution plan; code generator; runtime database processor

```mermaid
flowchart TD
  A["SQL query"] --> B["Scan, parse, validate"]
  B --> C["Query tree (algebra)"]
  C --> D["Optimizer"]
  D --> E["Execution plan"]
  E --> F["Code generator"]
  F --> G["Runtime processor"]
  G --> H["Result"]
```

1. **Scanning:** tokens such as keywords and names are identified.
2. **Parsing:** syntax is checked.
3. **Validation:** relation and attribute names are checked against the catalog.
4. **Translation:** into relational algebra as a query tree.
5. **Optimization:** heuristic rules and cost estimates choose an execution plan.
6. **Code generation:** code is produced for the plan.
7. **Execution:** the runtime database processor runs it and returns results.

**Example.** `SELECT name FROM emp WHERE dno = 5` → `π name (σ dno=5 (emp))` → index on dno chosen → executed.

## Why is query optimization essential? What is heuristic optimization? | 5 | 2080:8
Keywords: many equivalent plans; cost; disk I/O; rules; reduce intermediate results; select and project early

**Why essential**

- Equivalent plans differ greatly in cost.
- SQL does not say how to execute.
- Less disk I/O, CPU and memory.
- Faster response and higher throughput.

**Heuristic optimization** applies general rules to the query tree to get a cheaper equivalent tree, **without cost figures**. Key rules: push **selections** and **projections** down, replace **product + selection** by **join**, and execute the most restrictive operations first.

**Example**

```mermaid
flowchart LR
  subgraph Before
    a["σ Dname='HR' ∧ Dno=Dnumber"] --> b["×"]
    b --> c["EMPLOYEE"]
    b --> d["DEPARTMENT"]
  end
  subgraph After
    e["⋈ Dno=Dnumber"] --> f["EMPLOYEE"]
    e --> g["σ Dname='HR'"] --> h["DEPARTMENT"]
  end
```

With 10,000 × 100 rows, the first builds a million tuples; the second never does.

## What is query processing? Differentiate query processing and query optimization. | 5 | 2079:7
Keywords: whole process; one phase; parse, translate, optimize, execute; execution plan; cheapest

**Query processing** is the full set of activities that extract data for a high-level query: scanning, parsing, validation, translation, optimization, code generation and execution.

**Query optimization** is the phase that **chooses an efficient execution strategy**.

```mermaid
flowchart LR
  A["Parse"] --> B["Translate"] --> C["Optimize"] --> D["Generate code"] --> E["Execute"]
  style C stroke-width:3px
```

| Basis | Query processing | Query optimization |
|---|---|---|
| Scope | Whole pipeline | One phase |
| Aim | Correct result | Lowest cost |
| Input | SQL text | Query tree and statistics |
| Output | Tuples | Execution plan |
| Components | Parser, optimizer, executor | Rules, cost functions |

**Example:** processing handles a syntax error; optimization decides between an index and a full scan.

## Why is query optimization necessary? Illustrate the choices of query execution plans. | 5 | 2079:8
Keywords: join order; access path; join algorithm; left-deep tree; materialized; pipelined; lowest cost

**Necessity:** the same result can cost very different amounts of I/O; optimization picks a cheap plan.

**Choices**

1. **Access path:** linear scan, binary search, primary or secondary index, hash.
2. **Join algorithm:** nested loop, index-based, sort-merge, hash join.
3. **Join order:** (A⋈B)⋈C or A⋈(B⋈C).
4. **Tree shape:** left-deep or bushy.
5. **Evaluation:** materialized or pipelined.

**Illustration.** `σ Ssn='123' (EMPLOYEE)`, 2000 blocks, primary index with x = 2.

| Plan | Block reads |
|---|---|
| Linear search | 1000 (average) |
| Binary search | ⌈log₂ 2000⌉ = 11 |
| **Primary index** | x + 1 = **3** |

```mermaid
flowchart LR
  Q["Query"] --> P1["Linear: 1000"]
  Q --> P2["Binary: 11"]
  Q --> P3["Index: 3 (chosen)"]
```

## State what is meant by cost-based query optimization. | 5 | 2082:5
Keywords: estimate cost; catalog statistics; selectivity; disk access; minimum cost; nested-loop formula

*(Question 5 of 2082 also asks for the CAP theorem, answered in Unit 4.)*

**Definition.** Cost-based optimization **estimates the cost of alternative execution plans using catalog statistics and chooses the cheapest**.

```mermaid
flowchart LR
  A["Candidate plans"] --> B["Estimate costs"] --> C["Choose minimum"]
  S[("r, b, bfr, x, d, selectivity")] --> B
```

**Cost components:** disk access (dominant), storage of temporary files, CPU, memory, communication.

**Example** (nested-loop join, b_R = 2000, b_S = 10, 3 buffers):

| Outer | Cost |
|---|---|
| R | 2000 + 2000 × 10 = 22,000 |
| **S** | 10 + 10 × 2000 = **20,010** |

So S, the smaller relation, is the outer.

| Heuristic | Cost-based |
|---|---|
| Rules | Numbers |
| Fast to apply | Costlier to optimize |
| May miss the best plan | Usually better |

## Explain cost-based optimization with cost functions for selection and join. | 10 | predicted
Keywords: selectivity; linear search b; binary search log b; primary index x+1; hash; nested loop; sort-merge; hash join

**Cost-based optimization** enumerates plans, estimates each cost from statistics (r, b, bfr, x, d, sl) and picks the minimum.

**Selection**

| Algorithm | Cost in blocks |
|---|---|
| Linear search | b |
| Binary search | log₂ b + ⌈s/bfr⌉ − 1 |
| Primary index (key) | x + 1 |
| Hash key | 1 |
| Secondary index (non-key) | x + 1 + s |

**Join** (R ⋈ S)

| Algorithm | Approximate cost |
|---|---|
| Nested loop | b_R + ⌈b_R/(n_B−2)⌉ × b_S |
| Index nested loop | b_R + r_R × (x + 1) |
| Sort-merge (already sorted) | b_R + b_S |
| Hash join | 3 (b_R + b_S) |

**Selectivity:** for equality on a key, sl = 1/r; on a non-key with d values, sl ≈ 1/d. So s = sl × r.

**Example.** r = 10,000, Dno has d = 50 values: s = 200 matching employees.

```mermaid
flowchart TD
  Q["σ Dno=5 (EMPLOYEE)"] --> A["Full scan: b = 2000"]
  Q --> B["Secondary index: x+1+s = 2+1+200 = 203"]
  B --> W["Choose index"]
```

## Explain the transformation rules of relational algebra. | 5 | predicted
Keywords: cascade of selection; commutativity; associativity of join; pushing selection; product to join; equivalence

Two expressions are **equivalent** if they give the same result on every database state. Optimizers use these rules:

| Rule | Form |
|---|---|
| Cascade σ | σ c1∧c2 (R) ≡ σ c1(σ c2(R)) |
| Commute σ | σ c1(σ c2(R)) ≡ σ c2(σ c1(R)) |
| Cascade π | π L1(π L2(R)) ≡ π L1(R) |
| Commute ⋈ | R ⋈ S ≡ S ⋈ R |
| Associate ⋈ | (R⋈S)⋈T ≡ R⋈(S⋈T) |
| Push σ | σ c(R⋈S) ≡ σ c(R) ⋈ S, c uses only R |
| Make join | σ c(R×S) ≡ R ⋈c S |

```mermaid
flowchart LR
  A["σ c (R ⋈ S)"] -->|push σ| B["σ c (R) ⋈ S"]
```

**Example:** `σ Salary>50000 (EMP ⋈ DEPT)` → `σ Salary>50000 (EMP) ⋈ DEPT`, so only high earners are joined.
