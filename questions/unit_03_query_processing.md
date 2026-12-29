## Discuss the reasons for converting SQL queries into relational algebra. What is heuristic optimization? Discuss the main heuristics with an example. | 10 | 2082:1
Keywords: declarative vs procedural; equivalence rules; query tree; query block; select early; project early; join late; cascade of σ; pipelining

**Why convert SQL into relational algebra**

1. **SQL is declarative:** it says *what* is wanted but not how to get it. Algebra is **procedural**: it gives operations in an order that can be carried out.
2. **Operators map to algorithms:** each has known methods, such as an index search for σ and a hash join for ⋈.
3. **Equivalence rules exist:** one expression can be changed into a cheaper one with the same result.
4. **It forms a query tree:** operations are easy to move, and the cost of each can be estimated.
5. **It works block by block:** SQL is divided into **query blocks** (one SELECT-FROM-WHERE each), which are translated and optimized separately.

**Heuristic optimization** transforms the initial query tree into an equivalent, more efficient one using **general rules**, without computing costs. Principle: **SELECT and PROJECT early, JOIN late**.

**Main heuristics**

1. **Break up selections:** `σ a AND b` becomes two selections, so that each can move separately.
2. **Push selections down:** filter each table early, so fewer rows enter the join.
3. **Rearrange the leaves:** the most restrictive operation runs first, which keeps intermediate results small.
4. **Combine × and σ into a join:** only matching pairs are made, not every possible pair.
5. **Push projections down:** drop unneeded columns early, but keep those used by later joins.
6. **Identify subtrees to pipeline:** operations that can run in one pass need no temporary files.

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

1. **Many equivalent plans:** one query can be run in many ways with **very different costs**.
2. **Users do not plan:** SQL states only the result, so the DBMS must choose the method.
3. **Less disk I/O:** reading blocks is the slowest part, and a good plan reads fewer.
4. **Small intermediate results:** filtering early avoids building huge temporary tables.
5. **Better performance:** faster response for the user, and higher throughput for the system.
6. **Scalability:** a good plan remains usable when the data grows.

**Illustration.** 10,000 employees, 100 departments. Product then select builds **1,000,000** tuples; select the one department first and then join, and the work is about 10,000 comparisons.

**Heuristic optimization** rewrites the query tree with rules that usually help, without calculating costs:

- **Break and push σ:** separate the conditions and filter each table as early as possible.
- **Order the leaves:** begin with the most restrictive selection.
- **Replace × + σ by ⋈:** avoid the Cartesian product.
- **Push π down:** carry only the columns that are needed.
- **Pipeline:** pass rows straight to the next operation.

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

1. **Internal representation:** after parsing, the DBMS keeps the query as a tree.
2. **Shows the order of execution:** an operation runs when its inputs below are ready.
3. **Basis for optimization:** heuristic rules move, merge or replace nodes.
4. **Cost estimation:** the size of the result can be estimated at each node.
5. **Choice of join order:** different tree shapes (left-deep, bushy) can be compared.
6. **Pipelining:** it shows which operations can pass rows directly to the next.
7. **Input to the code generator:** the final tree is turned into code, and the plan can be saved for reuse.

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

1. **Scanning:** the text is divided into tokens: keywords, names and operators.
2. **Parsing:** the grammar is checked. `SELEC name` fails here.
3. **Validation (semantic analysis):** the catalog is checked to see that the tables and columns exist and the types fit.
4. **Translation:** the query becomes relational algebra, kept as a query tree.
5. **Optimization:** different plans are compared, using rules and estimated costs, and a cheap one is chosen.
6. **Code generation:** the chosen plan is turned into code that can run.
7. **Execution:** the runtime database processor runs the code and returns the rows or an error.

**Example.** `SELECT name FROM emp WHERE dno = 5` → `π name (σ dno=5 (emp))` → index on dno chosen → executed.

## Why is query optimization essential? What is heuristic optimization? | 5 | 2080:8
Keywords: many equivalent plans; cost; disk I/O; rules; reduce intermediate results; select and project early

**Why essential**

- **Plans differ greatly in cost:** the same answer may need a thousand times more work with a bad plan.
- **SQL does not say how to execute:** the DBMS has to decide.
- **Saves resources:** less disk I/O, CPU, memory and network traffic.
- **Faster response and higher throughput:** users wait less, and more queries can run.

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

**Query processing** is the full set of activities that turn a high-level query into its result: scanning, parsing, validation, translation, optimization, code generation and execution. It is like the whole of a taxi journey.

**Query optimization** is the one phase that **chooses an efficient execution plan** among many equivalent ones. It is like choosing the route.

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

**Necessity:** the same result can need very different amounts of disk I/O. SQL does not state a method, so the optimizer must pick a cheap plan. This gives faster response and saves resources.

**Choices**

1. **Access path:** how rows are reached: by linear scan, binary search, index or hash.
2. **Join algorithm:** *nested loop* compares row by row; *index join* looks up matches in an index; *sort-merge* sorts both and merges; *hash join* compares only equal hash groups.
3. **Join order:** (A⋈B)⋈C or A⋈(B⋈C). The order with the smaller intermediate result is better.
4. **Tree shape:** *left-deep* always has a stored table on the right and suits pipelining; *bushy* may join two results.
5. **Evaluation:** *materialized* writes intermediate results to disk; *pipelined* passes rows directly on.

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

**Cost components**

- **Disk access:** blocks read and written; usually the largest part.
- **Storage:** space for temporary files.
- **Computation:** CPU work such as sorting and comparing.
- **Memory:** buffers used.
- **Communication:** data sent between sites in a distributed database.

**Statistics used:** number of records and blocks, distinct values, index levels, and *selectivity* (the fraction of rows that satisfy a condition).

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

**Meaning of the symbols:** r = records, b = blocks, bfr = records per block, x = index levels, d = distinct values, s = number of rows selected, n_B = memory buffers.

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

**Cost as time.** If tT is the time to transfer one block and tS the time for one seek, then for b transfers and S seeks:

**Query cost = b × tT + S × tS**

With tT = 0.1 ms and tS = 4 ms, scanning 400 blocks costs 40 + 4 = **44 ms**, and an index search with 4 seeks and 4 transfers costs 16 + 0.4 = **16.4 ms**.

**Conclusion.** The optimizer calculates such figures for each plan and takes the lowest. The choice is only as good as the statistics, so these must be kept up to date.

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

**Two cautions**

- **σ and π can be exchanged only if** the condition uses the projected columns. In `π name (σ salary>100 (R))` the projection cannot go first, because salary would be lost.
- **∪ and ∩ are commutative, but − is not:** R − S ≢ S − R.

## Explain the different query optimization strategies. Differentiate heuristic and cost-based optimization. | 10 | predicted
Keywords: cost-based; heuristic; semantic; statistics; transformation rules; integrity constraints; estimated cost; overhead

**Introduction.** Query optimization chooses an efficient way to run a query. There are three main strategies.

```mermaid
flowchart TD
  Q["Query optimization"] --> C["Cost-based: lowest estimated cost"]
  Q --> H["Heuristic: general rules"]
  Q --> S["Semantic: database constraints"]
```

**1. Cost-based optimization.** Several plans are generated, the cost of each is estimated from catalog statistics (records, blocks, indexes, distinct values), and the cheapest is chosen.
*Example:* for `σ ssn='123'` on 2000 blocks, a scan reads about 1000 blocks and a primary index with 2 levels reads 3, so the index is chosen.

**2. Heuristic optimization.** The query tree is changed by rules that usually reduce work:

- **Select early**, which reduces the number of rows.
- **Project early**, which reduces the number of columns.
- **Do the most restrictive selections and joins first.**

*Example:* `σ salary>50000 (EMP ⋈ DEPT)` becomes `σ salary>50000 (EMP) ⋈ DEPT`.

**3. Semantic optimization.** Constraints of the schema are used to rewrite the query into a simpler one.

```sql
SELECT e.lname, m.lname FROM employee e, employee m
WHERE e.super_ssn = m.ssn AND e.salary > m.salary;
```

If a constraint says that no employee earns more than the supervisor, the result must be **empty**, and the table need not be read at all.

**Heuristic and cost-based compared**

| Aspect | Heuristic | Cost-based |
|---|---|---|
| Approach | Predefined rules | Estimated costs |
| Basis | General experience | Statistics |
| Complexity | Simple | More complex |
| Adapts to changed data | No | Yes, with updated statistics |
| Needs accurate statistics | No | Yes |
| Overhead | Low | Higher |
| Plans explored | Few | Many |

**Conclusion.** Real systems combine them: heuristics reduce the possibilities, and costs decide among those that remain.

## How is the cost of a query measured? | 5 | predicted
Keywords: disk access; block transfer; seek; tT; tS; CPU time; b × tT + S × tS

The **cost of a query** is an estimate of the resources needed to run it: **disk access, CPU time, memory** and, in a distributed system, **communication**. Disk access usually dominates, so CPU time is often ignored.

Reading a disk has two parts:

- **Seek:** moving to the right place on the disk (with rotational delay).
- **Transfer:** reading the block into memory.

**Query cost = b × tT + S × tS**

where b = blocks transferred, S = seeks, tT = time to transfer a block, tS = time for a seek.

```mermaid
flowchart LR
  Q["Plan"] --> A["b block transfers × tT"] --> T["Total time"]
  Q --> B["S seeks × tS"] --> T
```

**Example.** tT = 0.1 ms, tS = 4 ms, table of 400 blocks:

| Plan | Seeks | Transfers | Cost |
|---|---|---|---|
| Full scan | 1 | 400 | 4 + 40 = **44 ms** |
| 3-level index | 4 | 4 | 16 + 0.4 = **16.4 ms** |

The index is better here. For a **large part** of the table a scan can win, because each seek costs as much as 40 transfers.

## Draw the initial and optimized query trees for a query that finds the marks of student 10 in subject 20. | 5 | predicted
Keywords: relational algebra; initial tree; push selection; push projection; join on stu_id

```sql
SELECT stu_name, marks_obtained
FROM student, marks
WHERE student.stu_id = marks.stu_id
  AND student.stu_id = 10 AND sub_id = 20;
```

**Algebra:** `π stu_name, marks_obtained (σ stu_id=10 (σ sub_id=20 (STUDENT ⋈ MARKS)))`

**Initial tree**

```mermaid
flowchart BT
  S[("STUDENT")] --> J["⋈ stu_id = stu_id"]
  M[("MARKS")] --> J
  J --> A["σ sub_id = 20"] --> B["σ stu_id = 10"] --> P["π stu_name, marks_obtained"]
```

**Optimized tree**

```mermaid
flowchart BT
  S[("STUDENT")] --> S1["σ stu_id = 10"] --> S2["π stu_id, stu_name"] --> J["⋈ stu_id = stu_id"]
  M[("MARKS")] --> M1["σ sub_id = 20"] --> M2["π stu_id, marks_obtained"] --> J
  J --> P["π stu_name, marks_obtained"]
```

**Steps used**

1. **Push selections down:** each condition moves to its own table.
2. **Push projections down:** only the join column and the wanted columns are kept.
3. **Join last:** it now receives one student and the marks of one subject.

**Result:** the same answer, with far fewer rows in the join.
