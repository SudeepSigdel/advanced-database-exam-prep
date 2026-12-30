## Query processing and its steps
def :: ==all the work from an SQL statement to its result==
1. Scanning :: tokens; keywords, names
2. Parsing :: syntax; grammar
3. Validation :: names exist; types fit; catalog
4. Translation :: relational algebra; query tree
5. Optimization :: compare plans; cheapest
6. Code generation :: interpreted or compiled
7. Execution :: runtime processor; rows or error
fig :: A["SQL query"] --> B["1. Scanner
| Basis | Query processing | Query optimization |
| Scope | Whole journey | One step |
| Goal | Correct result | Cheapest plan |
| Output | Result tuples | Execution plan |

ex :: SELEC name → fails in parsing. Wrong column nmae → fails in validation. Correct query → tree → plan → rows.
mem :: SPVTOCR | Sita Picks Very Tasty Oranges, Carrots, Radish | Scan, Parse, Validate, Translate, Optimize, Code, Run

## SQL to relational algebra
def :: SQL = ==what==; algebra = ==how, step by step==
Tree form :: easy to rearrange and cost
Algorithms :: σ → scan or index; ⋈ → join method
Procedural :: gives an order
Equivalence rules :: rewrite cheaper, same result
Declarative SQL :: no execution order
Query block :: one SELECT-FROM-WHERE + GROUP BY, HAVING
Nested query :: uncorrelated = run once; correlated = repeated per row
| SQL | Algebra |
| SELECT columns | π |
| WHERE | σ |
| FROM | × or ⋈ |
| GROUP BY, aggregates | ℱ |
fig :: FROM employee, works_on, project
```
SELECT Lname FROM EMPLOYEE WHERE Salary > 50000
π Lname ( σ Salary > 50000 (EMPLOYEE) )
```

ex :: Salary > (SELECT MAX(Salary) … Dno = 5). Inner block: c = ℱ MAX Salary (σ Dno=5 (EMPLOYEE)). Outer block: π Lname (σ Salary > c (EMPLOYEE)).
mem :: TAPED | - | Tree form, Algorithms, Procedural, Equivalence rules, Declarative SQL
tip :: Order of work: **F**rom, **W**here, **S**elect = "**F**ind, **W**eed out, **S**how".

## Why optimize a query
def :: choosing the ==most efficient plan among many equivalent ones==
Disk I/O :: less; the main cost
Intermediate results :: smaller
Response time :: shorter
Throughput :: more users
Indexes, join methods :: used properly
User independence :: no clever SQL needed
Resources :: less CPU, disk, network; lower cost
Scalability :: good when data grows
Complex queries :: too many join orders for a person
Example :: product first = 1,000,000 rows; select first = 10,000 × 1
fig :: Plan A: product first

ex :: EMPLOYEE 10,000 rows, DEPARTMENT 100 rows, find 'Research' staff. σ(E × D) builds 1,000,000 rows. E ⋈ σ(D) uses 1 department.
mem :: DIRT | - | Disk I/O less, Intermediate results smaller, Response faster, Throughput higher
tip :: Optimization **cleans the DIRT**.

## Query trees and query graphs
def :: query tree: ==leaves = tables, inner nodes = operations, root = result==; runs bottom-up
Canonical tree :: × first, then σ, then π; correct but slow
Query graph :: nodes = relations, constants; edges = conditions
Uses :: internal form; order of execution; rearranging by rules; cost estimation; pipelining; input to code generator; plan caching
fig :: E[("EMPLOYEE")] --> J["⋈ Dno = Dnumber"]
fig :: E(("E")) ---
| Query tree | Query graph |
| Procedural, fixes order | Declarative, no order |
| Many per query | One per query |
| Nodes = operations | Nodes = relations |

ex :: Names of Research employees: π Name (EMPLOYEE ⋈ Dno=Dnumber (σ Dname='Research' (DEPARTMENT))).
mem :: PI CORE | - | Pipelining, Internal form, Cost estimation, Order of execution, Rearranging by rules, Easy to understand
tip :: Like a real tree: food enters at the **bottom** (tables), fruit is at the **top** (result).

## Heuristic optimization
def :: transform the tree by ==rules, no cost estimates==: SELECT and PROJECT early, JOIN late
1. Break up σ :: cascade; each condition moves alone
2. Push σ down :: fewer rows
3. Reorder leaves :: most restrictive first; avoid ×
4. × + σ → ⋈ :: no Cartesian product
5. Push π down :: fewer columns; keep join columns
6. Pipeline subtrees :: no temporary files
Before (canonical tree) ::
fig :: J --> A["σ sub_id = 20"]
After (optimized tree) ::
fig :: S1["σ stu_id = 10"] --> S2
pros :: simple; quick; no statistics needed
cons :: ignores table sizes; not always the best; does not adapt

ex :: Marks of student 10 in subject 20: π stu_name, marks_obtained ((σ stu_id=10 (STUDENT)) ⋈ (σ sub_id=20 (MARKS))).
mem :: BPOJTP | Big People Often Jump The Puddle | Break, Push, Order, Join, Trim, Pipe

## Transformation rules
def :: ==legal rewrites that keep the result the same==
| Rule | Form |
| Cascade σ | σ c1∧c2 (R) ≡ σ c1 (σ c2 (R)) |
| Commute σ | σ c1 (σ c2 (R)) ≡ σ c2 (σ c1 (R)) |
| Cascade π | π L1 (π L2 (R)) ≡ π L1 (R) |
| σ with π | σ c (π L (R)) ≡ π L (σ c (R)), c uses only L |
| Commute ⋈, × | R ⋈ S ≡ S ⋈ R |
| Push σ past ⋈ | σ c (R ⋈ S) ≡ σ c (R) ⋈ S, c uses only R |
| Push π past ⋈ | Split list, keep join attributes |
| Associate | (R ⋈ S) ⋈ T ≡ R ⋈ (S ⋈ T) |
| Product to join | σ c (R × S) ≡ R ⋈c S |
| Set operations | ∪, ∩ commute; − does not |
fig :: Before: σ c (R ⋈ S)

ex :: σ Dno=5 (EMPLOYEE ⋈ WORKS_ON) ≡ σ Dno=5 (EMPLOYEE) ⋈ WORKS_ON. {1,2} − {2,3} = {1}, but {2,3} − {1,2} = {3}.
mem :: CCPAP | Cool Cats Play And Purr | Cascade, Commute, Push down, Associate, Product to join
tip :: **Minus is moody**: R − S is not S − R.

## Query optimization strategies: cost, heuristic, semantic
def :: three strategies: ==cost-based, heuristic, semantic==
Cost-based :: many plans; statistics; lowest estimate
Heuristic :: rules; select early, project early; most restrictive first
Semantic :: integrity constraints; remove a join; remove a condition; empty result
Semantic example :: "no employee earns more than supervisor" → empty answer, no table read
In practice :: combined
fig :: Cost-based: which plan has the lowest estimate?
| Aspect | Heuristic | Cost-based |
| Approach | Rules | Estimated cost |
| Based on | Experience | Statistics |
| Complexity | Simple | Complex |
| Adapts to data | No | Yes |
| Overhead | Low | High |
| Plans explored | Few | Many |
| Best plan? | Not guaranteed | Likely, if statistics are correct |

ex :: Heuristic: filter before join. Cost-based: plan 1 = 2,010 blocks, plan 2 = 4,000 → plan 1. Semantic: constraint says salary ≤ supervisor's → empty result.
mem :: CHS | Count, Habit, Sense | Cost-based, Heuristic, Semantic

## Choice of query execution plans
def :: execution plan = query tree + ==access path + algorithm for each operation==
Pipelined or materialized :: pass rows on; write to disk
Join order :: smallest result first
Access path :: full scan; index
Method of join :: nested loop; index; sort-merge; hash
Shape of tree :: left-deep; bushy
Factors :: table size; statistics; indexes; memory; sorted output
fig :: P["Plan choices"]
| Join method | Idea | Best when |
| Nested loop | Scan inner for each outer | One small table |
| Index loop | Look up by index | Index on join column |
| Sort-merge | Sort both, merge | Sorted or large |
| Hash join | Partition by hash | Large, equality |
| Materialized | Pipelined |
| Writes to disk | Passes rows straight on |
| More I/O | Less I/O, first rows sooner |

| Left-deep | Bushy |
| Right input = base table | Both inputs = joins |
| Pipelining, indexes | More options, more search |

fig :: Generate equivalent plans
ex :: Plan 1 = 2,010, plan 2 = 4,000, plan 3 = 22,000 blocks → choose plan 1.
mem :: P JAMS | - | Pipelined or materialized, Join order, Access path, Method of join, Shape of tree
mem :: NISH | - | Nested loop, Index loop, Sort-merge, Hash

## Cost-based optimization
def :: estimate cost of many plans from ==catalog statistics==; choose the cheapest
Disk access :: block reads, writes; dominant
Storage :: temporary files
Computation :: CPU
Memory :: buffers
Communication :: between sites; distributed
Statistics :: r records; b blocks; bfr; d distinct; x index levels; sl selectivity; s = sl × r
Histogram :: distribution of values
fig :: Q["Query"] --> G["Generate plans"]
| Selection method | Cost (blocks) |
| Linear search | b (b/2 average, key) |
| Binary search | log₂ b + ⌈s/bfr⌉ − 1 |
| Primary index, key | x + 1 |
| Hash key | About 1 |
| Secondary index, non-key | x + 1 + s |
Nested-loop join :: b_outer + ⌈b_outer / (n_B − 2)⌉ × b_inner; smaller table outside
Time formula :: b × tT + S × tS; tT = 0.1 ms transfer; tS = 4 ms seek
Example :: scan 400 blocks = 4 + 40 = 44 ms; 3-level index = 16 + 0.4 = 16.4 ms
pros :: real numbers; adapts to data; usually better plan
cons :: needs fresh statistics; more optimizer time; complex; only estimates

ex :: b_R = 2000, b_S = 10, n_B = 12. R outside = 2000 + 200 × 10 = 4,000. S outside = 10 + 1 × 2000 = 2,010 (better).
mem :: DSCMC | Dad Sells Cheap Mobile Covers | Disk access, Storage, Computation, Memory, Communication
tip :: Join rule: **small one outside**.
