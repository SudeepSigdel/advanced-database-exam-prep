## ER model revised
def :: picture of data = ==entities + attributes + relationships==
Entity :: real thing; type = description; set = all stored now
Attributes :: simple; composite (Name → First + Last); multivalued (phones); derived (Age); key (Roll_no)
Relationship :: association; cardinality 1:1, 1:N, M:N
Participation :: total = double line, every entity; partial = single line, some
Weak entity :: no own key; partial key; owner; identifying relationship; total participation
Associative entity :: relationship with own attributes; diamond in rectangle
fig :: keyoval a1 60 40 Aid
| Strong entity | Weak entity |
| Own primary key | Partial key only |
| Exists independently | Depends on owner |
| Single rectangle | Double rectangle |
| Ordinary diamond | Double diamond |
cons :: no is-a hierarchy; no categories; no relationship of a relationship

fig :: rect S 90 60 STUDENT
ex :: STUDENT —ENROLLS (M:N)— COURSE. Weak entity: EDITION of a BOOK.
mem :: SCMDK | Some Cats Make Delicious Kheer | Simple, Composite, Multivalued, Derived, Key
tip :: **D**ashed = **D**erived. **Double** oval = many values, double box = weak, double line = total.

## EER model and its features
def :: ==EER = ER + subclass/superclass + inheritance + specialization/generalization + union + aggregation==
Why needed :: complex objects; CAD/CAM, telecom, GIS; avoid NULLs; avoid repeated attributes
Superclass and subclass :: general group; special subgroup
Inheritance :: subclass gets attributes + relationships
Specialization :: split; top-down
Generalization :: merge; bottom-up
Constraints :: disjoint / overlapping; total / partial
Hierarchy, lattice :: one parent; many parents
Union type :: subclass of a union of different superclasses
Aggregation :: relationship treated as an entity
fig :: root((EER))
fig :: rect Q 50 215 SQUARE

ex :: EMPLOYEE → SECRETARY, ENGINEER (specialization). OWNER = PERSON ∪ BANK (union). MANAGER monitors WORKS_ON (aggregation).
mem :: SISGCHUA | Some Indian Students Get Coaching; Hari Uses Apps | Subclass, Inheritance, Specialization, Generalization, Constraints, Hierarchy, Union, Aggregation

## Superclass, subclass and inheritance
def :: subclass = meaningful subgroup of a superclass; every member ==IS-A== member of the superclass
Superclass :: common attributes; EMPLOYEE(Ssn, Name, Address)
Subclass :: local attributes; own relationships; SECRETARY(Typing_speed)
Attribute inheritance :: all superclass attributes
Relationship inheritance :: all superclass relationships
Membership rule :: never only in a subclass; must be in the superclass too
Shared subclass :: more than one superclass; multiple inheritance
Why make one :: extra attributes; own relationships
fig :: rect S 120 235 SECRETARY / Typing_speed
| | Hierarchy | Lattice |
| Parents | Exactly one | More than one |
| Inheritance | Single | Multiple |
| Example | SECRETARY | ENGINEERING_MANAGER |

ex :: PERSON(Id, Name, DOB) → STUDENT(Major, GPA). Sita has Id, Name, DOB (inherited) + Major, GPA (local).
mem :: I ARM | - | IS-A, Attribute inheritance, Relationship inheritance, Membership rule
tip :: Think of a **child**: gets everything the parent has, plus something of its own.

## Specialization vs generalization
def :: ==specialization = split a superclass (top-down)==; ==generalization = merge into a superclass (bottom-up)==
| Basis | Specialization | Generalization |
| Direction | Top-down | Bottom-up |
| Starts with | One entity type | Several entity types |
| Looks for | Differences | Similarities |
| Creates | New subclasses | New superclass |
| Schema size | Increases | Reduces |
| Thinking | Refinement | Abstraction |
| Inheritance | Yes | Yes |
| Example | EMPLOYEE → SECRETARY, ENGINEER | CAR, TRUCK → VEHICLE |
Why specialize :: avoid NULLs; special attributes; special relationships
Why generalize :: remove repetition; store shared attributes once
fig :: rect G 390 205 TIGER

ex :: Specialization: EMPLOYEE → DEVELOPER, TESTER. Generalization: TIGER, LION, ELEPHANT → ANIMAL.
tip :: **S** = **S**plit. **G** = **G**ather. Splitting goes down, gathering goes up.

## Constraints on specialization and generalization
def :: two constraints: ==disjointness== (in how many subclasses?) and ==completeness== (must it be in one?)
Disjoint (d) :: at most one subclass; mutually exclusive; car or truck
Overlapping (o) :: several subclasses; student and employee
Total :: double line; at least one subclass; VEHICLE → CAR, TRUCK
Partial :: single line; may be in none; EMPLOYEE
Four combinations :: disjoint-total; disjoint-partial; overlapping-total; overlapping-partial
Membership :: predicate-defined (condition); attribute-defined (same attribute); user-defined (by hand)
Delete rule :: delete from superclass → deleted from all subclasses
Insert rule :: insert into superclass → matching predicate-defined subclass; total → at least one
Bracket notation :: {Mandatory} = total; {Optional} = partial; {Or} = disjoint; {And} = overlapping
fig :: rect P 480 40 PART

fig :: text 255 110 {Mandatory, Or}
ex :: Disjoint + total: STUDENT → GRADUATE or UNDERGRADUATE. Overlapping + partial: UNIVERSITY_MEMBER → STAFF, STUDENT.
mem :: PAU | - | Predicate-defined, Attribute-defined, User-defined
tip :: Ask two questions about Ram. **Both?** → disjoint or overlapping. **Neither?** → total or partial.

## Union types (categories)
def :: category = subclass of the ==UNION of different superclasses==; each member from exactly one
Symbol :: circle with U
Example :: OWNER = PERSON or BANK or COMPANY
Selective inheritance :: only from its own superclass
Total category :: holds every entity of all superclasses
Partial category :: holds only some
Mapping :: table for the category; surrogate key (Owner_id); FK in each superclass
fig :: rect P 110 40 PERSON
| | Shared subclass | Union type |
| Set operation | Intersection | Union |
| Member of | All superclasses | One superclass |
| Inherits from | All | Its own only |
| Example | ENGINEERING_MANAGER | OWNER |

ex :: Vehicle OWNER = PERSON or BANK or COMPANY. OWNER(Owner_id), PERSON(Ssn, Name, Owner_id), BANK(Bcode, Bname, Owner_id).
mem :: ONE | - | Only one superclass, No common key (so surrogate key), Either total or partial
tip :: Shared subclass = **AND**. Union = **OR**.

## Aggregation
def :: ==relationship + its entities treated as one higher-level entity==
Why :: ER cannot link a relationship to a relationship
How to draw :: box around the relationship; join the second diamond to the box
Example :: EMPLOYEE works_on PROJECT, monitored by MANAGER
Tables :: WORKS_ON(Emp_id, Proj_id); MONITORS(Emp_id, Proj_id, Mgr_id)
Keys :: outer table uses the inner key as a foreign key
Not the same as ternary :: ternary = one fact; aggregation = fact about a fact
fig :: area 40 20 560 100 WORKS_ON
| Aggregation | Specialization |
| has-a / part-of | is-a |
| Groups a relationship | Classifies entities |
| No inheritance | Inheritance |
pros :: relationship of a relationship; no repeated pairs; clear meaning

fig :: area 40 20 560 100 OFFER
ex :: STUDENT enquires about (COLLEGE offers COURSE). OFFER(Cid, CoId), ENQUIRY(Sid, Cid, CoId).
mem :: BOX | - | Box the relationship, Outer relationship joins the box, X-tra table uses the inner key

## Relational model revised
def :: data in ==relations (tables)==; Codd, 1970; linked by matching values
Terms :: relation = table; tuple = row; attribute = column; domain = allowed values
Degree :: number of columns
Cardinality :: number of rows
Superkey :: any set that identifies a row
Candidate key :: minimal superkey
Primary key :: chosen candidate; not NULL
Alternate key :: candidates not chosen
Foreign key :: refers to a primary key
Composite key :: two or more attributes
Integrity rules :: domain; key; entity (PK not NULL); referential (FK matches or NULL)
Algebra :: σ rows; π columns; ⋈ join; × product; ∪ ∩ −; ÷ division; ρ rename
fig :: Superkeys: anything that identifies a row

fig :: R["Relation STUDENT"]
ex :: STUDENT(Stu_id, Name, Address, Dept_id): PK = Stu_id, FK = Dept_id, superkey = {Stu_id, Name}, degree 4, 3 rows = cardinality 3.
mem :: SCPAF | Some Cooks Prepare Amazing Food | Super, Candidate, Primary, Alternate, Foreign
mem :: DKER | Don't Keep Empty References | Domain, Key, Entity integrity, Referential integrity
tip :: **D**egree = **D**own-lines (columns). Cardinality = **c**ount the rows.

## Types of joins
def :: join (⋈) = ==Cartesian product + selection==; combines related tuples
Inner join :: matching rows only
Theta :: any comparison: =, <, >, ≤, ≥, ≠
Equi :: only =; common column twice
Natural :: = on common columns; column once
Outer join :: matching + unmatched rows; NULL fills the gap
Left (⟕) :: all left rows
Right (⟖) :: all right rows
Full (⟗) :: all rows of both
Use of outer join :: find what is missing (departments with no staff)
fig :: venn inner 90 60 Inner join
fig :: J["Join"] --> I
```
SELECT d.dept_name, s.staff_name
FROM department d LEFT JOIN staff s ON d.dept_id = s.dept_id;
```

ex :: DEPARTMENT {1 Computer, 2 Maths, 3 Economics}, STAFF {Mohan 1, Pratima 2, Madan 1, Sita NULL}
| Join | Rows in the result |
| Inner / natural | Computer–Mohan, Computer–Madan, Maths–Pratima |
| Left outer | inner rows + Economics–NULL |
| Right outer | inner rows + NULL–Sita |
| Full outer | inner rows + Economics–NULL + NULL–Sita |
mem :: TEN LRF | - | Theta, Equi, Natural, Left, Right, Full
tip :: **TEN** is **IN**ner. **L**eft, **R**ight, **F**ull are outer.

## Mapping ER and EER to relations
def :: ==7 ER steps + step 8 (specialization) + step 9 (union)==
1. Strong entity :: own table; composite → simple parts; PK
2. Weak entity :: table; PK = owner key + partial key
3. 1:1 :: FK on the total side
4. 1:N :: FK on the N side
5. M:N :: new table; PK = both FKs; relationship attributes here
6. Multivalued :: new table; PK = owner key + value
7. n-ary :: new table; FK of every participant
8A :: superclass table + subclass tables; any case; needs joins
8B :: subclass tables only; total (and disjoint); no join
8C :: one table + type column; disjoint; many NULLs
8D :: one table + flag per subclass; overlapping; many NULLs
9. Union type :: category table; surrogate key; FK in superclasses
Aggregation :: outer relationship table; inner key as FK
fig :: Q{"What are you mapping?"}
```
8A: STUDENT(Sid, Dept)  GRADUATE(Sid, Age)  UNDERGRADUATE(Sid, Class)
8B: GRADUATE(Sid, Dept, Age)  UNDERGRADUATE(Sid, Dept, Class)
8C: STUDENT(Sid, Dept, Age, Class, Type)
8D: STUDENT(Sid, Dept, IsGrad, Age, IsUndergrad, Class)
```

Weak entity ::
fig :: wdia H 215 60 has
M:N relationship ::
fig :: oval g 310 25 Rating
Composite and multivalued attributes ::
fig :: multoval e 60 170 Email
ex :: PUBLISHER 1:N BOOK → BOOK(ISBN, Title, Price, Pid). AUTHOR M:N BOOK → REVIEWS(Aid, ISBN, Rating).
mem :: SWOOMMN | Sita Went Out; Our Mother Made Noodles | Strong, Weak, One-to-one, One-to-many, Many-to-many, Multivalued, N-ary
tip :: Step 8: **A** = **A**ll cases. **B** = **B**oth total and disjoint. **C** = type **C**olumn. **D** = **D**igital flags.

## SQL and advanced features
def :: SQL = ==declarative== language to define, query and control data
DDL :: CREATE; ALTER; DROP
DML :: SELECT; INSERT; UPDATE; DELETE
DCL :: GRANT; REVOKE
TCL :: COMMIT; ROLLBACK
Set operations :: UNION (no duplicates); UNION ALL (duplicates); INTERSECT; EXCEPT / MINUS
View :: virtual table; saved query; hides columns
CHECK, assertion :: rule on one table; rule over many tables
Trigger :: runs on an event
Stored procedure, function :: code in the database; function returns a value
Outer join :: keeps unmatched rows
Window function :: RANK() OVER; no grouping of rows
Embedded, dynamic SQL :: SQL inside a program; built at run time; JDBC
Recursive query :: WITH RECURSIVE; hierarchies
fig :: SQL --> DDL
```
CREATE VIEW rich AS SELECT * FROM employee WHERE salary > 90000;
SELECT dno, COUNT(*) FROM employee GROUP BY dno HAVING COUNT(*) > 5;
UPDATE student SET name = 'Mina' WHERE id = 10;
```

ex :: A = {Ram, Sita, Hari}, B = {Sita, Gita}: UNION = Ram, Sita, Hari, Gita. INTERSECT = Sita. EXCEPT = Ram, Hari.
mem :: VAT SOWER | - | View, Assertion, Trigger, Stored procedure, Outer join, Window function, Embedded SQL, Recursive query
tip :: D**D**L **d**efines, D**M**L **m**odifies, D**C**L **c**ontrols, **T**CL ends the **t**ransaction.

## File structures: primary file organization
def :: ==how records are physically placed in disk blocks==
Goal :: fewest disk block reads
Terms :: block = unit of transfer; bfr = ⌊B/R⌋; blocks b = ⌈r/bfr⌉
| Type | Placement | Search | Good | Bad |
| Heap | At the end | b/2 | Insert | Search |
| Sorted | By a field | log₂ b | Range | Insert |
| Hashed | h(key) | About 1 | Exact match | Range |
| B-tree | Balanced tree | Tree height | Both | Upkeep |
| Clustered | Related rows together | – | Joins | Single table |
Primary organization :: physical place; only one
Secondary organization :: extra index; many
fig :: area 15 15 150 150 Heap: any order

ex :: B = 1024, R = 100, r = 30,000 → bfr = 10, b = 3000 blocks. Heap search = 1500 reads, binary search = 12 reads.
mem :: HHSBC | - | Heap, Hashed, Sorted, B-tree, Clustered
tip :: The **HSBC** bank with one extra **H**.

## Hashing
def :: ==block address computed directly from the key==; h(K) = K mod M; about one disk access
Terms :: hash function; bucket; collision; overflow
Good hash function :: quick; spreads keys evenly
Chaining :: linked overflow records
Open addressing :: next free slot; linear probing
Multiple hashing :: second hash function
Example :: 23 mod 7 = 2; 9 mod 7 = 2 → collision
fig :: K["Key K = 23"]
fig :: Static hashing: the chain grows
| | Static | Extendible | Linear |
| Buckets | Fixed | Grow | Grow one by one |
| Extra | Overflow chain | Directory (2^d) | Split pointer |
| Overflow | Longer chain | Split; directory doubles | Split next in order |
pros :: direct address; O(1) access; no index; fast insert and delete; hash joins; sharding
cons :: no range queries; no sorted output; collisions; overflow; wasted space (static); hash key only

fig :: subgraph Dir[
ex :: M = 7, insert 23, 14, 31, 42, 9, 17
| Bucket | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| Chaining | 14 → 42 | – | 23 → 9 | 31 → 17 | – | – | – |
| Linear probing | 14 | 42 | 23 | 31 | 9 | 17 | – |
mem :: COM | - | Chaining, Open addressing, Multiple hashing
tip :: **E**xtendible has an **E**xtra directory. **L**inear splits in a **l**ine.

## Indexing
def :: small ordered file of ==(key value, pointer)==; like the index of a book
Primary :: ordering key; sparse; one per block
Clustering :: ordering non-key; sparse; one per distinct value
Secondary :: non-ordering field; dense; many allowed
Dense :: entry for every record
Sparse :: entry for some records; needs a sorted file
Limit :: one primary or clustering; many secondary
fig :: i1["1 → block 1"]
pros :: fewer disk reads; fast search; fast range, sort, join
cons :: extra storage; slower INSERT, UPDATE, DELETE
| Basis | Indexing | Hashing |
| Finds by | Searching the index | Calculating the address |
| Exact match | Few reads | About one read |
| Range | Good | Poor |
| Sorted output | Yes | No |
| Extra file | Index file | None |
| Types | Primary, clustering, secondary | Static, dynamic |

ex :: File sorted by Roll_no: primary index on Roll_no. File sorted by Dept_no: clustering index on Dept_no. Search by Name: secondary index.
mem :: PCS | - | Primary, Clustering, Secondary
tip :: **P**rimary = **p**roper order on a key. **C**lustering = **c**ommon values together. **S**econdary = **s**cattered rows.

## Multilevel index, B-tree and B+ tree
def :: ==index on the index==, until the top level is one block; cost = t + 1
Fan-out :: entries per block; higher → fewer levels
Balanced :: all leaves at the same depth
Growth :: full node splits; middle key moves up
Example :: 3000 blocks: binary search 12; single index 7; multilevel 3
fig :: T["Level 2: 1 block"]
fig :: R["30 | 60"]
| B-tree | B+ tree |
| Data pointers in all nodes | Only in leaves |
| Leaves not linked | Leaves linked |
| Lower fan-out, deeper | Higher fan-out, shallower |
| May finish early | Always reaches a leaf |
| Slow range scan | Fast range scan |
pros :: few disk reads; always balanced; range queries (B+)
cons :: extra space; splits and merges on update

ex :: 3000 data blocks, fan-out ⌊1024/15⌋ = 68. Level 1 = ⌈3000/68⌉ = 45 blocks, level 2 = 1 block, t = 2 → 3 block accesses.
tip :: The **+** means **plus a chain** between the leaves. Search = **t** levels **+ 1** data block.
