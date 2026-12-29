**Unit map:** SQL comes in → parsed → turned into relational algebra → optimized (rules, then costs) → executed.

```mermaid
flowchart LR
  A["SQL"] --> B["Parse"] --> C["Query tree"] --> D["Optimize"] --> E["Plan"] --> F["Run"]
```

## Query processing and its steps | must | 2080, 2079

> [!PLAIN] What happens between pressing Enter on a query and seeing the rows.

> [!KEY]
> Query processing is ==all the work from an SQL statement to its result==: scan, parse, validate, translate, optimize, generate code, execute.

> [!WHY]
> You type SQL, but the disk understands only "read block 57". Something must translate between them. Think of asking a taxi driver to take you to the airport: the driver first understands your words, checks that the place exists, thinks of possible routes, chooses the quickest and then drives. A DBMS does the same with a query, and **choosing the route** is query optimization.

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

> [!POINTS]
> - **Scanning:** the query text is divided into *tokens*: keywords, names, operators and constants.
> - **Parsing:** the tokens are checked against SQL grammar. Writing `SELEC` fails here.
> - **Validation:** the catalog is checked to see that the tables and columns exist and types fit. A wrong column name fails here.
> - **Translation:** the correct query is changed into an internal form, a *query tree* of relational algebra.
> - **Optimization:** different ways of running the tree are compared, and a cheap one is chosen.
> - **Execution plan:** the chosen tree with an exact method for each operation, such as "use the index on Dno".
> - **Code generation:** the plan is changed into code that can run, either at once (*interpreted*) or stored for later (*compiled*).
> - **Execution:** the runtime processor runs the code and returns the rows, or reports an error.
> - **Catalog:** the DBMS's own tables, which describe all tables, columns, indexes and their statistics.

## SQL to relational algebra | must | 2082

> [!PLAIN] Turn the wish (SQL) into a list of steps the computer can rearrange and run.

> [!KEY]
> SQL says **what** you want; algebra says ==how, step by step==, and can be rewritten using equivalence rules.

> [!WHY]
> "Bring me tea" says what you want, not how to make it. SQL is like this. The computer needs steps: boil the water, add the leaves, pour. Relational algebra supplies these steps, and because it follows mathematical rules, the DBMS can rearrange them safely to reach the same result with less work.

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

> [!POINTS]
> - **Declarative language:** states the wanted result and leaves the method to the system (SQL).
> - **Procedural expression:** gives operations in an order (relational algebra).
> - **Query block:** the basic unit of translation: one SELECT-FROM-WHERE, with GROUP BY and HAVING if present. A nested query makes a separate block.
> - **Uncorrelated nested query:** the inner query does not use the outer row, so it is run once and its result is used as a constant, as in the example.
> - **Correlated nested query:** the inner query uses a value of the outer row, so in principle it is repeated for each row. The optimizer tries to turn it into a join.
> - **Extended operators:** ordinary algebra has no aggregates, so ℱ was added for SUM, COUNT, MAX and grouping.
> - **Equivalence:** two expressions are equivalent if they always give the same result. This is what permits optimization.

## Why optimize a query | must | 2081, 2080, 2079

> [!PLAIN] Two routes give the same answer, but one can be a thousand times slower.

> [!KEY]
> Many plans give the **same answer** with ==very different cost==; the DBMS, not the user, should pick the cheap one.

> [!WHY]
> You can go from Kathmandu to Pokhara directly, or by way of Biratnagar. Both arrive, but one wastes a day. A query also has many correct routes, and the slow one may take hours where the good one takes a second. SQL users only state what they want and should not need to know about indexes and disk blocks, so the DBMS must choose.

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

> [!POINTS]
> - **Query optimization, definition:** the process of choosing the most efficient execution plan among many equivalent ones. In practice the aim is a *reasonably good* plan, since checking all of them would take too long.
> - **Less disk I/O:** reading blocks from disk is the slowest part, so reducing it gives the largest gain.
> - **Smaller intermediate results:** filtering early means that later operations handle fewer rows.
> - **Shorter response time:** the user receives the answer sooner.
> - **Higher throughput:** each query uses fewer resources, so the system serves more users.
> - **Proper use of indexes and join methods:** the optimizer knows which exist and when they help.
> - **Independence for the user:** a query need not be written in a clever way, and it can improve by itself when an index is added.

## Query trees and query graphs | must | 2081

> [!PLAIN] A drawing of the steps: tables at the bottom, the answer at the top.

> [!KEY]
> A query tree shows an algebra expression: ==leaves are tables, inner nodes are operations, the root is the result==. It runs **bottom-up**.

> [!WHY]
> To calculate (3 + 4) × 5 you do the addition first. A tree makes this order visible: the inner calculation is lower down. A **query tree** does the same with tables: raw tables at the bottom, operations above, and the answer at the top. A **query graph** shows only which tables are connected and by which condition, with no order at all, like a map without a route.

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

> [!POINTS]
> - **Query tree, definition:** a tree structure that represents a relational algebra expression, with relations as leaf nodes and operations as internal nodes.
> - **Execution order:** a node runs once its inputs are ready, and is then replaced by its result. This continues up to the root.
> - **Canonical (initial) tree:** the first, unoptimized tree made straight from SQL: Cartesian products, then all selections, then the projection. It is correct but very slow, and it is where optimization starts.
> - **Query graph, definition:** a graph with relations and constants as nodes, and selection and join conditions as edges.
> - **Why the tree is preferred:** an optimizer must decide the order of operations, and a graph cannot show it.

## Heuristic optimization | must | 2082, 2081, 2080

> [!PLAIN] Rules of thumb: throw away unneeded rows and columns first, combine tables last.

> [!KEY]
> Transform the query tree with general rules, without computing costs: ==do SELECT and PROJECT early, JOIN late==.

> [!WHY]
> Suppose you must find the phone numbers of the ten students from Pokhara in a college of 5,000. You would first pick out those ten and then look up their numbers. You would not copy all 5,000 numbers and throw most away. That common sense is the main heuristic: **reduce first, combine later**. A *heuristic* is a rule of thumb that usually works well, though it is not guaranteed to be the best.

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

> [!POINTS]
> - **Heuristic optimization, definition:** improving a query tree by applying general rules that usually reduce the size of intermediate results.
> - **Break up selections:** `σ a AND b` becomes two selections, so each can move to the table it concerns.
> - **Push SELECT down:** filter rows as soon as the table is read, so that later joins receive fewer rows.
> - **Most restrictive first:** begin with the condition that leaves the fewest rows. In the example only one project is called Aquarius.
> - **Avoid Cartesian products when reordering:** neighbouring tables should have a join condition between them.
> - **Combine product and selection into a join:** a product makes every possible pair, while a join makes only the matching ones.
> - **Push PROJECT down:** drop unneeded columns early, but keep those required for later joins and the final result.
> - **Identify subtrees for one algorithm:** a group of operations that can be done in a single pass needs no temporary files.
> - **Advantage:** quick and simple. **Disadvantage:** it ignores actual table sizes, so sometimes the result is not the best.

## Transformation rules | imp

> [!PLAIN] The moves you are allowed to make on the tree without changing the answer.

> [!KEY]
> These are the legal rewrites; each keeps the result the same.

> [!WHY]
> In arithmetic, 2 × (3 + 4) equals 2×3 + 2×4, so you may use whichever is easier. Relational algebra has similar rules. They are the optimizer's **permission** to change a tree: each guarantees that the result stays the same. Heuristics say which change is *useful*; these rules say which is *legal*.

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

> [!POINTS]
> - **Cascade of selections:** one selection with several AND conditions equals several selections in sequence. *Use:* splits a condition so that its parts can be pushed down.
> - **Commuting selections:** the order of two filters does not matter, so the stronger can go first.
> - **Cascade of projections:** only the last projection counts, so earlier unnecessary ones can be dropped.
> - **Selection with projection:** they may be exchanged if the condition uses only the kept columns.
> - **Selection through join:** if the condition concerns one table only, filter it before the join. This is the most useful rule.
> - **Commutative join:** R ⋈ S equals S ⋈ R apart from column order, so either may be the outer table.
> - **Associative join:** three tables can be joined in any grouping, so the smallest result can be made first.
> - **Product to join:** a product followed by a matching condition is a join.
> - **Set difference:** R − S is not the same as S − R, so it cannot be exchanged.

## Choice of query execution plans | imp | 2079

> [!PLAIN] Picking the actual method: use an index or not, which join, in what order.

> [!KEY]
> An execution plan is the tree **plus** ==an algorithm and access path for every operation==.

> [!WHY]
> A query tree says "join these two tables", but not **how**. There may be four ways to do it and two ways to read each table. An execution plan fills in all of these choices. It is the difference between "travel to Pokhara" and "take the 7 a.m. bus from Kalanki".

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

> [!POINTS]
> - **Execution plan, definition:** a query tree together with the access path for each table and the algorithm for each operation.
> - **Access path:** how a table's rows are reached: by *full scan* (read everything) or by an *index*. An index is good for few rows; for most of the table a scan is quicker.
> - **Nested-loop join:** for each row (or block) of the outer table, look through the inner table. Works for any condition, but slow for two big tables.
> - **Index nested-loop join:** the inner table is searched by its index and not scanned.
> - **Sort-merge join:** both tables are sorted on the join column and then read together once, like merging two sorted piles.
> - **Hash join:** both tables are divided by a hash of the join column, so only matching parts are compared. Works for equality only.
> - **Materialization:** each intermediate result is written to disk before the next step uses it.
> - **Pipelining:** each row passes to the next operation as soon as it is produced, which saves disk writing.
> - **Left-deep tree:** the right input of each join is always a stored table, so its index can be used and results can be pipelined.
> - **Bushy tree:** both inputs may be results of joins. There are more possible plans, so it costs more to search them.

## Cost-based optimization | must | 2082

> [!PLAIN] Estimate the price of each plan from statistics, then take the cheapest.

> [!KEY]
> Estimate the cost of several plans from ==catalog statistics== and choose the **cheapest**.

> [!WHY]
> Heuristics say "filter early" without looking at the data. Cost-based optimization **uses numbers**. The DBMS keeps statistics, such as "EMPLOYEE has 10,000 rows in 2,000 blocks and 125 different departments". From these it estimates how many blocks each plan would read, and chooses the lowest. A shopkeeper comparing the total price of three suppliers does the same.
>
> The figures are estimates. If statistics are old, the choice may be wrong, which is why databases have commands such as ANALYZE to refresh them.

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

> [!POINTS]
> - **Cost-based optimization, definition:** estimating the cost of different execution strategies with cost functions and choosing the one with the lowest estimate.
> - **Disk access cost:** reading and writing blocks. In large databases it is the main part.
> - **Storage cost:** space for temporary files made during the query.
> - **Computation cost:** CPU work in memory. Important for small databases that fit in memory.
> - **Memory cost:** the number of buffers used.
> - **Communication cost:** sending data between sites. Important in distributed databases.
> - **Catalog statistics:** stored facts about the data, such as number of rows, blocks and distinct values.
> - **Selectivity:** the fraction of rows that satisfy a condition, from 0 to 1. *Example:* for equality on a column with d distinct, evenly spread values it is about 1/d.
> - **Selection cardinality:** the expected number of rows, selectivity × r. *Example:* 10,000 rows and 125 departments give about 80 rows per department.
> - **Histogram:** a table of how values are distributed, which improves the estimate when they are uneven.
> - **Limit the search:** the number of join orders grows very quickly with the number of tables, so only some plans are examined.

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
