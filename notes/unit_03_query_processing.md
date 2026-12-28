**Unit map:** SQL comes in → parsed → turned into relational algebra → optimized (rules, then costs) → executed.

```mermaid
flowchart LR
  A["SQL"] --> B["Parse"] --> C["Query tree"] --> D["Optimize"] --> E["Plan"] --> F["Run"]
```

## Query processing and its steps | must | 2080, 2079

> [!PLAIN] What happens between pressing Enter on a query and seeing the rows.

> [!KEY]
> Query processing is ==all the work from an SQL statement to its result==: scan, parse, validate, translate, optimize, generate code, execute.

```mermaid
flowchart TD
  A["SQL query"] --> B["1. Scanner, parser, validator"]
  B --> C["2. Relational algebra: query tree"]
  C --> D["3. Query optimizer"]
  S[("Catalog statistics")] -.-> D
  D --> E["Execution plan"]
  E --> F["4. Code generator"]
  F --> G["5. Runtime database processor"]
  G --> H["Result"]
```

| Step | What it does |
|---|---|
| **Scanning** | Picks out tokens: keywords, table and column names |
| **Parsing** | Checks **syntax** |
| **Validation** | Checks the names **exist** and make sense |
| **Translation** | Builds relational algebra (query tree or graph) |
| **Optimization** | Chooses an efficient execution plan |
| **Code generation** | Produces code for the plan |
| **Execution** | Runs it and returns rows or an error |

| Basis | Query processing | Query optimization |
|---|---|---|
| Scope | The **whole** journey | **One step** of it |
| Goal | A correct result | The cheapest plan |
| Output | Result tuples | Execution plan |

> [!REMEMBER]
> **S-P-V-T-O-C-R**: Scan, Parse, Validate, Translate, Optimize, Code, Run.

## SQL to relational algebra | must | 2082

> [!PLAIN] Turn the wish (SQL) into a list of steps the computer can rearrange and run.

> [!KEY]
> SQL says **what** you want; algebra says ==how, step by step==, and can be rewritten using equivalence rules.

| Reason to convert | Why it matters |
|---|---|
| SQL is **declarative** | It gives no execution order |
| Algebra is **procedural** | A sequence of operations that can run |
| Operators map to **algorithms** | σ → scan or index; ⋈ → join method |
| **Equivalence rules** | One expression can become a cheaper one |
| **Tree form** | Easy to rearrange and to cost |

A query is split into **query blocks**, one per SELECT-FROM-WHERE (with GROUP BY, HAVING). Each block is optimized separately.

> [!EXAMPLE]
> `SELECT Lname FROM EMPLOYEE WHERE Salary > (SELECT MAX(Salary) FROM EMPLOYEE WHERE Dno = 5);`
> - Inner block: `ℱ MAX Salary (σ Dno=5 (EMPLOYEE))` → a constant **c**
> - Outer block: `π Lname (σ Salary > c (EMPLOYEE))`

| SQL part | Algebra |
|---|---|
| `SELECT` column list | π (project) |
| `WHERE` condition | σ (select) |
| `FROM` two tables | × or ⋈ |
| `GROUP BY` + aggregates | ℱ (aggregate) |

## Why optimize a query | must | 2081, 2080, 2079

> [!PLAIN] Two routes give the same answer, but one can be a thousand times slower.

> [!KEY]
> Many plans give the **same answer** with ==very different cost==; the DBMS, not the user, should pick the cheap one.

- Disk I/O, the main cost, is reduced.
- Huge intermediate results are avoided.
- Faster response and higher throughput.
- Indexes and good join methods are actually used.

> [!EXAMPLE]
> EMPLOYEE has 10,000 rows and DEPARTMENT has 100. Find employees of 'Research'.

| Plan | Work | Rows built |
|---|---|---|
| Product first, then select | σ(EMPLOYEE × DEPARTMENT) | **1,000,000** |
| Select first, then join | EMPLOYEE ⋈ σ(DEPARTMENT) | 1 department joined with 10,000 employees |

## Query trees and query graphs | must | 2081

> [!PLAIN] A drawing of the steps: tables at the bottom, the answer at the top.

> [!KEY]
> A query tree shows an algebra expression: ==leaves are tables, inner nodes are operations, the root is the result==. It runs **bottom-up**.

```mermaid
flowchart BT
  E[("EMPLOYEE")] --> J["⋈ Dno = Dnumber"]
  D[("DEPARTMENT")] --> S["σ Dname = 'Research'"] --> J
  J --> P["π Name"]
```

| Uses of a query tree |
|---|
| Internal form of the query after parsing |
| Shows the **order of execution** |
| Lets rules move and merge operations |
| Basis for estimating intermediate sizes and cost |
| Shows which parts can be **pipelined** |
| Input to the code generator |

| Query tree | Query graph |
|---|---|
| Procedural: fixes an order | Declarative: **no** order |
| Many trees per query | One graph per query |
| Nodes are operations | Nodes are relations and constants; edges are conditions |

```mermaid
flowchart LR
  E(("E")) ---|"E.Dno = D.Dnumber"| D(("D"))
  D ---|"Dname ="| C(("Research"))
```

## Heuristic optimization | must | 2082, 2081, 2080

> [!PLAIN] Rules of thumb: throw away unneeded rows and columns first, combine tables last.

> [!KEY]
> Transform the query tree with general rules, without computing costs: ==do SELECT and PROJECT early, JOIN late==.

### The six steps, in order

| # | Step | Effect |
|---|---|---|
| 1 | **Break up** conjunctive selections into a cascade | Each condition can move on its own |
| 2 | **Push SELECT down** | Fewer rows early |
| 3 | **Rearrange leaves**: most restrictive first | Small intermediate results |
| 4 | **Combine × + σ into ⋈** | No huge Cartesian product |
| 5 | **Push PROJECT down** | Narrower rows |
| 6 | **Find subtrees to pipeline** | No temporary files |

```mermaid
flowchart LR
  A["1 Break σ"] --> B["2 Push σ down"] --> C["3 Reorder leaves"] --> D["4 × + σ = ⋈"] --> E["5 Push π down"] --> F["6 Pipeline"]
```

> [!REMEMBER]
> **"Break, Push, Order, Join, Trim, Pipe."**

### Worked example

```sql
SELECT Lname FROM EMPLOYEE, WORKS_ON, PROJECT
WHERE Pname = 'Aquarius' AND Pnumber = Pno AND Essn = Ssn AND Bdate > '1957-12-31';
```

**Before (initial tree):** products first, one big selection on top.

```mermaid
flowchart BT
  E[("EMPLOYEE")] --> X1["×"]
  W[("WORKS_ON")] --> X1
  X1 --> X2["×"]
  P[("PROJECT")] --> X2
  X2 --> S["σ Pname='Aquarius' AND Pnumber=Pno AND Essn=Ssn AND Bdate>'1957-12-31'"]
  S --> R["π Lname"]
```

**After step 2 (selections pushed down):**

```mermaid
flowchart BT
  E[("EMPLOYEE")] --> S1["σ Bdate>'1957-12-31'"] --> X1["×"]
  W[("WORKS_ON")] --> X1
  X1 --> S2["σ Essn=Ssn"] --> X2["×"]
  P[("PROJECT")] --> S3["σ Pname='Aquarius'"] --> X2
  X2 --> S4["σ Pnumber=Pno"] --> R["π Lname"]
```

**After steps 3, 4 and 5 (final tree):** PROJECT goes first because only one project matches.

```mermaid
flowchart BT
  P[("PROJECT")] --> S1["σ Pname='Aquarius'"] --> P1["π Pnumber"] --> J1["⋈ Pnumber=Pno"]
  W[("WORKS_ON")] --> P2["π Essn, Pno"] --> J1
  J1 --> P3["π Essn"] --> J2["⋈ Essn=Ssn"]
  E[("EMPLOYEE")] --> S2["σ Bdate>'1957-12-31'"] --> P4["π Ssn, Lname"] --> J2
  J2 --> R["π Lname"]
```

> [!EXAM]
> For 10 marks: definition, the **six steps**, **before and after** trees, one sentence on why the final tree is cheaper.

> [!TRAP]
> Saying heuristic optimization uses cost estimates. It uses **rules only**.

## Transformation rules | imp

> [!PLAIN] The moves you are allowed to make on the tree without changing the answer.

> [!KEY]
> These are the legal rewrites; each keeps the result the same.

| Rule | Form |
|---|---|
| Cascade of σ | σ c1∧c2 (R) ≡ σ c1 (σ c2 (R)) |
| Commute σ | σ c1 (σ c2 (R)) ≡ σ c2 (σ c1 (R)) |
| Cascade of π | π L1 (π L2 (R)) ≡ π L1 (R) |
| Commute σ and π | σ c (π L (R)) ≡ π L (σ c (R)), if c uses only L |
| Commute ⋈ or × | R ⋈ S ≡ S ⋈ R |
| σ past ⋈ | σ c (R ⋈ S) ≡ σ c (R) ⋈ S, if c uses only R |
| π past ⋈ | Split the list between R and S, keeping join attributes |
| Associativity | (R ⋈ S) ⋈ T ≡ R ⋈ (S ⋈ T) |
| Set operations | ∪ and ∩ are commutative and associative; − is **not** |
| Product to join | σ c (R × S) ≡ R ⋈c S |

## Choice of query execution plans | imp | 2079

> [!PLAIN] Picking the actual method: use an index or not, which join, in what order.

> [!KEY]
> An execution plan is the tree **plus** ==an algorithm and access path for every operation==.

```mermaid
flowchart TD
  P["Plan choices"] --> O["Join order"]
  P --> A["Access path: scan or index"]
  P --> J["Join algorithm"]
  P --> S["Tree shape: left-deep or bushy"]
  P --> E["Materialized or pipelined"]
```

| Join algorithm | Idea | Best when |
|---|---|---|
| **Nested loop** | For each outer block, scan inner | One table is small |
| **Index (single-loop)** | Look up matches with an index | Inner has an index on the join column |
| **Sort-merge** | Sort both, then merge | Already sorted, or large tables |
| **Hash join** | Partition both by hash of join key | Large, equality join |

| Materialized | Pipelined |
|---|---|
| Write each intermediate result to disk | Pass tuples straight to the next operator |
| Simple, more I/O | Less I/O, first rows sooner |

| Left-deep tree | Bushy tree |
|---|---|
| Right input is always a base table | Both inputs can be joins |
| Good for pipelining and index joins | More options, more search effort |

## Cost-based optimization | must | 2082

> [!PLAIN] Estimate the price of each plan from statistics, then take the cheapest.

> [!KEY]
> Estimate the cost of several plans from ==catalog statistics== and choose the **cheapest**.

```mermaid
flowchart LR
  Q["Query"] --> G["Generate plans"] --> C["Estimate each cost"] --> M["Pick minimum"]
  S[("Statistics")] -.-> C
```

### Cost components

| Component | What it counts |
|---|---|
| **Access to disk** | Block reads and writes (**usually dominant**) |
| Storage | Temporary intermediate files |
| Computation | CPU for searching, sorting, merging |
| Memory | Buffers needed |
| Communication | Data sent between sites (distributed) |

### Catalog statistics

| Symbol | Meaning |
|---|---|
| r | Number of records |
| R | Record size |
| bfr | Records per block |
| b | Number of blocks |
| x | Levels in an index |
| d | Distinct values of an attribute |
| sl | **Selectivity**: fraction of records that satisfy a condition |
| s | Selection cardinality = sl × r |

### Cost of selection (block reads)

| Method | Cost |
|---|---|
| Linear search | b (b/2 on average for a key that exists) |
| Binary search | log₂ b + ⌈s/bfr⌉ − 1 (just log₂ b for a key) |
| Primary index, key equality | x + 1 |
| Hash key | about 1 |
| Secondary index, non-key | x + 1 + s (worst case) |

### Cost of a nested-loop join

==Cost = b_outer + ⌈b_outer / (n_B − 2)⌉ × b_inner== (plus the cost of writing the result), where n_B = buffer blocks.

> [!EXAMPLE]
> b_R = 2000, b_S = 10.

| Buffers | R outer | S outer |
|---|---|---|
| n_B = 3 | 2000 + 2000 × 10 = 22,000 | 10 + 10 × 2000 = **20,010** |
| n_B = 12 | 2000 + 200 × 10 = 4,000 | 10 + 1 × 2000 = **2,010** |

**Rule:** put the **smaller** table in the outer loop.

| Heuristic | Cost-based |
|---|---|
| General rules | Statistics and cost formulas |
| Cheap to run | More optimizer time |
| Good, not guaranteed best | Better, if statistics are accurate |

> [!REMEMBER]
> Heuristic = "always wash vegetables before cutting". Cost-based = "check the traffic numbers before choosing a road". Real DBMSs use **both**.

## Which is which | must

> [!PLAIN] The pairs in this unit that are easiest to swap by mistake. Cover the middle columns and test yourself.

| Don't mix up | First one is | Second one is | Quick test |
|---|---|---|---|
| **Query processing** / **optimization** | The whole journey | One step: pick the plan | All steps or one? |
| **Heuristic** / **Cost-based** | Rules of thumb | Numbers from statistics | Is anything calculated? |
| **Query tree** / **Query graph** | Shows the order of steps | Shows only what connects to what | Is there an order? |
| **σ select** / **π project** | Keeps some **rows** | Keeps some **columns** | Rows or columns? |
| **Materialized** / **Pipelined** | Saves results to disk first | Passes rows straight on | Is there a temporary file? |
| **Left-deep** / **Bushy** | Right side is always a table | Both sides may be joins | Look at the right child |
