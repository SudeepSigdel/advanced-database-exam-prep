## Explain the features of the EER model. Compare specialization with generalization. | 10 | 2080:1
Keywords: semantic modelling; superclass/subclass; inheritance; specialization (top-down); generalization (bottom-up); disjoint/overlap; total/partial; union type; aggregation

**Introduction.** The **Enhanced Entity Relationship (EER)** model is the ER model extended with **semantic modelling concepts** so that complex applications can be modelled more accurately.

**Features**

1. **Superclass and subclass:** a superclass is a general entity type (EMPLOYEE); a subclass is a meaningful group inside it (ENGINEER). Every subclass member IS-A member of the superclass.
2. **Attribute and relationship inheritance:** a subclass automatically has all attributes and relationships of its superclass, so they are drawn and stored once. It may add **local** ones of its own.
3. **Specialization:** the process of dividing one entity type into subclasses according to a distinguishing feature, such as job type. It is **top-down**.
4. **Generalization:** the process of finding the common features of several entity types and forming one superclass. It is **bottom-up**.
5. **Constraints:** *disjointness* says whether an entity may be in several subclasses (d or o). *Completeness* says whether it must be in at least one (total or partial).
6. **Hierarchies and lattices:** in a hierarchy each subclass has one parent (single inheritance); in a lattice it may have several (multiple inheritance).
7. **Union types (categories):** a subclass whose members come from different kinds of superclass. *Example:* OWNER may be a PERSON or a BANK.
8. **Aggregation:** a relationship with its entities is treated as one higher-level entity, so that another relationship can connect to it.

```eer
canvas 640 290
rect E 320 40 EMPLOYEE / Ssn, Name
circ d 320 135 d
rect S 120 235 SECRETARY / Typing_speed
rect T 320 235 TECHNICIAN / Tgrade
rect G 520 235 ENGINEER / Eng_type
dbl E d
sub d S
sub d T
sub d G
```

**Example.** EMPLOYEE is specialized into SECRETARY, TECHNICIAN and ENGINEER, disjoint and total. An engineer inherits Ssn and Name and adds Eng_type.

**Specialization vs generalization**

| Basis | Specialization | Generalization |
|---|---|---|
| Direction | Top-down | Bottom-up |
| Starts with | One entity type | Several entity types |
| Focus | Differences | Similarities |
| Result | Subclasses with new attributes | Superclass with shared attributes |
| Applied to | A single entity set | Several entity sets |
| Schema size | Increases (new entity sets) | Reduces (repeated attributes removed) |
| Inheritance | Yes | Yes |
| Example | EMPLOYEE → ENGINEER, SECRETARY | CAR, TRUCK → VEHICLE |

**Conclusion.** Both produce the same IS-A structure; they differ in design direction. EER therefore models real-world classification that plain ER cannot.

## Discuss the two main types of constraints on specializations and generalizations. | 5 | 2082:7 2081:4
Keywords: disjointness; disjoint (d); overlapping (o); completeness; total (double line); partial (single line)

Constraints control **which superclass entities may belong to which subclasses**.

**1. Disjointness constraint:** can an entity belong to more than one subclass?

- **Disjoint (d):** at most one. An employee is a SECRETARY or an ENGINEER, not both.
- **Overlapping (o):** possibly several. A PART can be MANUFACTURED and PURCHASED.

**2. Completeness constraint:** must each superclass entity belong to some subclass?

- **Total (double line):** yes. Every VEHICLE is a CAR or a TRUCK.
- **Partial (single line):** no. Some employees belong to no subclass.

```eer
canvas 640 270
rect E 160 40 EMPLOYEE
circ d 160 135 d
rect S 80 230 SECRETARY
rect G 240 230 ENGINEER
line E d
sub d S
sub d G
rect P 480 40 PART
circ o 480 135 o
rect M 400 230 MANUFACTURED
rect U 565 230 PURCHASED
dbl P o
sub o M
sub o U
text 160 265 disjoint, partial
text 480 265 overlapping, total
```

The two are independent, giving **four combinations**: disjoint-total, disjoint-partial, overlapping-total, overlapping-partial.

**Membership** can also be *predicate-defined* (`Job_type = 'Engineer'`), *attribute-defined* or *user-defined*.

**Other notation.** Some books write the same rules in brackets beside an ISA triangle: **{Mandatory}** = total, **{Optional}** = partial, **{Or}** = disjoint, **{And}** = overlapping. So {Mandatory, Or} means total and disjoint.

**Why they matter.** They are business rules that the database enforces. With a total specialization, for example, a new superclass entity must also be inserted into a subclass.

## Distinguish between disjointness and overlap constraints. | 5 | 2082:9
Keywords: at most one subclass; more than one subclass; d and o; mutually exclusive; intersecting sets

Both answer the question: *how many subclasses may one superclass entity belong to?*

- **Disjointness constraint:** the subclasses have no common member. An entity can belong to **at most one** of them.
- **Overlap constraint:** the subclasses may have common members. The same entity can belong to **more than one** of them at the same time.

| Basis | Disjointness | Overlap |
|---|---|---|
| Meaning | Entity is in **at most one** subclass | Entity may be in **several** subclasses |
| Symbol | **d** in the circle | **o** in the circle |
| Subclass sets | Mutually exclusive | Can intersect |
| Instance check | Ram ∈ ENGINEER means Ram ∉ SECRETARY | Sita ∈ STUDENT and ∈ EMPLOYEE |
| Mapping to one table | One type attribute (8C) | One Boolean flag per subclass (8D) |

```eer
canvas 640 250
rect E 160 35 EMPLOYEE
circ d 160 125 d
rect S 80 215 SECRETARY
rect G 240 215 ENGINEER
line E d
sub d S
sub d G
rect P 480 35 PERSON
circ o 480 125 o
rect T 410 215 STUDENT
rect F 550 215 STAFF
line P o
sub o T
sub o F
```

**Explanation of the figure.** An employee is a secretary or an engineer but never both, so the circle has **d**. A person may study and also work for the college, so the circle has **o**.

**Note:** this is separate from **completeness**, which asks whether an entity must be in *any* subclass (total or partial).

## Discuss super type and sub type with an example. | 5 | 2082:8
Keywords: superclass; subclass; IS-A; inheritance; local attributes; same real-world entity

- A **supertype (superclass)** is a generic entity type holding the **common attributes and relationships**.
- A **subtype (subclass)** is a meaningful sub-group with **its own local attributes and relationships**.
- The relationship is **IS-A**: a subtype entity is the **same real-world entity** as in the supertype.
- **Type inheritance:** the subtype inherits everything from the supertype.

```eer
canvas 620 260
rect P 310 40 PERSON / Id, Name, DOB
circ o 310 130 o
rect S 170 220 STUDENT / Major, GPA
rect T 450 220 TEACHER / Salary, Dept
line P o
sub o S
sub o T
```

**Example.** Person 7, "Sita", is a STUDENT: she has Id, Name, DOB (inherited) and Major, GPA (local).

**Why use them**

- **No repetition:** common attributes are stored once, in the supertype.
- **Fewer NULLs:** GPA is not stored for a teacher, who has none.
- **Specific relationships:** only a TEACHER *teaches* a COURSE, so the relationship is joined to the subtype.

**Rule to state:** an entity cannot exist only in a subtype; it must also be a member of the supertype.

**Tables:** `PERSON(Id, Name, DOB)`, `STUDENT(Id→PERSON, Major, GPA)`, `TEACHER(Id→PERSON, Salary, Dept)`.

## What is aggregation? Explain with a suitable example. | 5 | 2080:5 2079:5
Keywords: relationship treated as entity; higher-level entity; has-a / part-of; relationship between relationships

**Definition.** **Aggregation** is an abstraction in which a **relationship set, together with its participating entities, is treated as a single higher-level entity** so that it can take part in another relationship.

**Need.** In an ER diagram a relationship can connect only entities, so one relationship cannot be connected directly to another. Aggregation solves this by drawing a box around the first relationship and treating the box as an entity.

**Example.** EMPLOYEE *works_on* PROJECT. A MANAGER *monitors* each such assignment.

```eer
canvas 640 300
area 40 20 560 100 WORKS_ON (aggregate)
rect E 130 75 EMPLOYEE
dia W 320 75 works_on
rect P 510 75 PROJECT
dia M 320 180 monitors
rect G 320 265 MANAGER
line E W
line W P
line 320,120 M
line M G
```

**Explanation.** "Hari works on Project X" is one fact. The manager monitors **that assignment**, not Hari in general and not the whole project. So *monitors* is joined to the box and not to EMPLOYEE or PROJECT.

**Relational schema**

- `WORKS_ON(Emp_id, Proj_id)`, primary key (Emp_id, Proj_id)
- `MONITORS(Emp_id, Proj_id, Mgr_id)`, with (Emp_id, Proj_id) → WORKS_ON and Mgr_id → MANAGER

| Aggregation | Generalization |
|---|---|
| has-a / part-of | is-a |
| Combines a relationship into a unit | Combines similar entity types |
| No inheritance | Inheritance |

**Second example:** a COLLEGE *offers* a COURSE, and a STUDENT *enquires* about that offer.

## How do you map EER to relations? Illustrate with an example. | 5 | 2082:11
Keywords: 7 ER steps; foreign key; new relation; options 8A, 8B, 8C, 8D; surrogate key

**A. ER constructs**

| Construct | Mapping | Reason |
|---|---|---|
| Strong entity | Relation with its own primary key; composite attributes are split into parts | One column holds one simple value |
| Weak entity | Relation; key = owner key + partial key | It cannot be identified alone |
| 1:1 | Foreign key on one side, preferably the total side | Then the column is never NULL |
| 1:N | Foreign key on the N side | Each N-side row has only one partner |
| M:N | New relation; key = both foreign keys | One cell cannot hold many values |
| Multivalued attribute | New relation (owner key, value) | One row for each value |
| n-ary relationship | New relation with a foreign key to each participant | It joins more than two entities |

**B. Specialization** (superclass C, subclasses Si)

- **8A:** relation for C plus one per Si sharing the key. Works for all cases.
- **8B:** relations for Si only. Needs total (preferably disjoint).
- **8C:** single relation with a type attribute. Disjoint.
- **8D:** single relation with Boolean flags. Overlapping.

**C. Union type:** a relation for the category with a **surrogate key** (an artificial key), because its superclasses have different keys. The key is also added to each superclass relation as a foreign key.

**D. Aggregation:** a relation for the outer relationship, holding the key of the inner relationship and the key of the other entity.

**Example.** EMPLOYEE(Ssn, Name) specialized into SECRETARY(Speed) and ENGINEER(Type), disjoint and partial.

```eer
canvas 560 240
rect E 280 35 EMPLOYEE / Ssn, Name
circ d 280 120 d
rect S 140 205 SECRETARY / Speed
rect G 420 205 ENGINEER / Type
line E d
sub d S
sub d G
```

```text
8A:  EMPLOYEE(Ssn, Name)
     SECRETARY(Ssn → EMPLOYEE, Speed)
     ENGINEER (Ssn → EMPLOYEE, Type)

8C:  EMPLOYEE(Ssn, Name, Job_type, Speed, Type)
```

**8B is not suitable** because participation is partial: ordinary employees would be lost.

## Design an EER model for a library management system with generalization and specialization, disjoint and overlapping constraints and total participation. Convert it into a relational model. | 10 | 2079:1
Keywords: assumptions; disjoint; overlapping; total participation (double line); 8A mapping; primary and foreign keys

**Assumptions**

- MEMBER is **specialized** into STUDENT and FACULTY: **disjoint, total** (every member is exactly one).
- BOOK, JOURNAL and DVD are **generalized** into ITEM: **overlapping, total** (a kit can be a book and a DVD).
- A member borrows items (M:N) with issue and return dates.
- Every item is supplied by exactly one publisher (**total participation** of ITEM in *publishes*).
- Authors write books (M:N).

**EER diagram** (double line = total)

```eer
canvas 850 470
rect M 200 40 MEMBER / Member_id, Name
circ d 200 130 d
rect S 100 215 STUDENT / Roll_no
rect F 290 215 FACULTY / Dept
dbl M d
sub d S
sub d F
dia B 405 40 BORROWS
rect I 600 40 ITEM / Item_id, Title
circ o 600 140 o
rect K 450 240 BOOK / ISBN
rect J 600 240 JOURNAL / Volume
rect V 730 240 DVD / Duration
line M B M
line B I N
dbl I o
sub o K
sub o J
sub o V
dia W 450 330 WRITES
rect A 450 420 AUTHOR / Author_id, Name
line K W M
line W A N
dia Pb 765 40 publishes
rect P 765 140 PUBLISHER
dbl I Pb N
line Pb P 1
```

**Relational model** (8A for both hierarchies)

```text
MEMBER(Member_id PK, Name, Address, Phone)
STUDENT(Member_id PK/FK→MEMBER, Roll_no, Program)
FACULTY(Member_id PK/FK→MEMBER, Dept, Designation)

PUBLISHER(Pub_id PK, Pname, City)
ITEM(Item_id PK, Title, Year, Pub_id FK→PUBLISHER NOT NULL)
BOOK(Item_id PK/FK→ITEM, ISBN, Edition)
JOURNAL(Item_id PK/FK→ITEM, Volume, Issue)
DVD(Item_id PK/FK→ITEM, Duration)

AUTHOR(Author_id PK, Name)
WRITES(Item_id FK→BOOK, Author_id FK→AUTHOR)        PK(Item_id, Author_id)
BORROWS(Member_id FK, Item_id FK, Issue_date,
        Due_date, Return_date)                       PK(Member_id, Item_id, Issue_date)
```

**Justification.** 8A is used because it handles both disjoint and overlapping cases without NULLs. Total participation of ITEM in *publishes* is enforced by `NOT NULL`; total specialization is enforced by triggers or application checks.

**How each requirement is met**

| Requirement | Where it appears |
|---|---|
| Specialization, disjoint | MEMBER split into STUDENT and FACULTY, circle **d** |
| Generalization, overlapping | BOOK, JOURNAL, DVD joined into ITEM, circle **o** |
| Total participation | Double lines from MEMBER, from ITEM, and from ITEM to *publishes* |

## Why is hashing important to store data? What is primary file organization? | 5 | 2080:4
Keywords: hash function h(K); bucket; direct access; O(1); collision; heap, sorted, hashed

**Hashing** computes the **disk block (bucket) address** of a record from its **hash key** using a function such as `h(K) = K mod M`.

```mermaid
flowchart LR
  K["Key"] --> H["h(K) = K mod M"] --> B["Bucket"] --> R[("Record")]
```

**Importance**

- **Direct access:** the address is calculated, so an equality search needs about **one disk access**, however large the file is.
- **No index needed for the hash key:** nothing extra has to be searched or updated.
- **Fast insertion and deletion:** the correct bucket is found at once.
- **Useful elsewhere:** the same idea is used in hash joins and in dividing data among servers (sharding).

**Collision:** two keys may give the same bucket. It is handled by *chaining* (linking an overflow record) or *open addressing* (using the next free place).

**Primary file organization** is the way records are **physically placed in disk blocks**, which fixes the main access method.

| Organization | Placement | Search | Best for |
|---|---|---|---|
| **Heap** | At the end, in any order | Linear, about b/2 blocks | Fast insertion |
| **Sorted (sequential)** | In order of a field | Binary, log₂ b blocks | Range queries |
| **Hashed** | At the address h(key) | Direct, about 1 block | Exact-match search |
| **Clustered** | Related records of several tables together | Few blocks for a join | Tables often joined |

**Example.** With M = 7, key 23 goes to bucket 23 mod 7 = 2.

## What is hashing? How does hashing improve database efficiency? | 5 | 2081:5
Keywords: hash function; bucket; collision; chaining; open addressing; extendible and linear hashing; fewer disk I/O

**Hashing** maps a search key to a **bucket address** with a hash function, so the record is **calculated**, not searched for.

```mermaid
flowchart LR
  K["Key 23"] --> H["h(23) = 23 mod 7 = 2"] --> B["Bucket 2: 23 → 9"] --> R[("Record on disk")]
```

**How it improves efficiency**

| Operation | Heap file | Sorted file | Hashed file |
|---|---|---|---|
| Equality search | b/2 blocks | log₂ b blocks | **about 1 block** |

So a 3000-block file needs about 1500 reads (heap), 12 (sorted) or **1** (hashed).

**Other gains**

- **Fast insert and delete:** the bucket is found by one calculation.
- **Saves space and upkeep:** no index is needed for the hash key.
- **Faster joins and sharding:** equal keys always go to the same bucket or server.

**Collision** means that two keys get the same bucket. It is handled by:

- **Chaining:** the extra record is linked to the bucket.
- **Open addressing:** the next free place is used.
- **Multiple hashing:** a second hash function is tried.

**Example** (M = 7, keys 23, 14, 31, 42, 9, 17):

| Bucket | 0 | 2 | 3 |
|---|---|---|---|
| Keys (chained) | 14 → 42 | 23 → 9 | 31 → 17 |

**Static and dynamic hashing.** In *static* hashing the number of buckets is fixed, so overflow chains grow with the file. In *dynamic* hashing (extendible, linear) full buckets are **split**, so the file grows without being reorganized completely.

**Limitation:** no help for range or ordered queries.

## Why is indexing important? What is a multilevel index? | 5 | 2079:4
Keywords: (key, pointer); fewer disk accesses; primary, clustering, secondary; index on an index; fan-out; t + 1 accesses; B+ tree

**Index:** an auxiliary ordered file of **(search key, pointer)** entries, like a book's index.

**Importance**

- **Fewer disk accesses:** the small index is searched, not the whole table.
- **Faster range queries and sorting:** the entries are already in order.
- **Faster joins:** matching rows are found through the index.
- **Cost to mention:** an index takes extra space and slows insert, update and delete.

**Types**

- **Primary index:** on the key by which the file is sorted; one entry per block (sparse).
- **Clustering index:** on a non-key field by which the file is sorted; one entry per distinct value.
- **Secondary index:** on a field by which the file is not sorted; an entry for every record (dense).

**Multilevel index.** A large single-level index is itself slow to search, so we build **a sparse index on the index**, repeating until the top level is **one block**. Cost = **t + 1** block accesses.

```mermaid
flowchart TD
  T["Level 2: 1 block"] --> L["Level 1: 45 blocks"] --> D[("Data: 3000 blocks")]
```

**Example.** 3000 data blocks, fan-out 68: level 1 has ⌈3000/68⌉ = 45 blocks, level 2 has 1. So t = 2 and the cost is **3 accesses**, against 12 for binary search on the data.

**B-trees and B+ trees** are dynamic multilevel indexes; in a B+ tree data pointers are only in **linked leaves**.

## Explain union types (categories) and how they differ from shared subclasses. | 5 | predicted
Keywords: union of superclasses; different entity types; selective inheritance; shared subclass; intersection; surrogate key

A **union type (category)** is a subclass that is a subset of the **union** of superclasses representing **different entity types**.

```eer
canvas 640 270
rect P 110 40 PERSON
rect B 320 40 BANK
rect C 530 40 COMPANY
circ u 320 135 U
rect O 320 230 OWNER
line P u
line B u
line C u
sub u O
```

**Why it is needed.** The owner of a vehicle may be a person, a bank or a company. These have different attributes and different keys, so no ordinary superclass fits all of them. A category gathers them into one role.

**Example.** An OWNER who is a person inherits only a person's attributes, not those of a bank. This is **selective inheritance**.

A category is **total** if it contains every member of all its superclasses, and **partial** otherwise.

| Shared subclass | Category |
|---|---|
| Member of **all** superclasses (∩) | Member of **one** (∪) |
| Inherits from all | Selective inheritance |

**Mapping:** `OWNER(Owner_id, ...)` with surrogate key `Owner_id` added as a foreign key in PERSON, BANK and COMPANY.

## Explain the advanced features of SQL with examples. | 5 | predicted
Keywords: views; constraints and assertions; triggers; stored procedures; outer join; recursive query; window function; transactions; GRANT

| Feature | Purpose | Example |
|---|---|---|
| View | Virtual table, security | `CREATE VIEW v AS SELECT ...` |
| Assertion / CHECK | Integrity rule | `CHECK (salary > 0)` |
| Trigger | React to events | `AFTER UPDATE ON emp` |
| Stored procedure | Server-side code | `CALL raise_pay(5)` |
| Outer join | Keep unmatched rows | `emp LEFT JOIN dept ON ...` |
| Recursive query | Hierarchies | `WITH RECURSIVE` |
| Window function | Rank within groups | `RANK() OVER (PARTITION BY dno ORDER BY salary)` |
| Transaction control | Atomic changes | `COMMIT`, `ROLLBACK` |
| Authorization | Access control | `GRANT SELECT ON emp TO ram` |

| Set operation | Result |
|---|---|
| `UNION` | Rows in either query, duplicates removed |
| `UNION ALL` | The same, duplicates kept |
| `INTERSECT` | Rows in both queries |
| `EXCEPT` (Oracle: `MINUS`) | Rows in the first query but not in the second |
| `LIMIT n` | Only the first n rows |

**Recursive query example:** find all superiors of every employee.

```sql
WITH RECURSIVE boss(emp, mgr) AS (
    SELECT ssn, super_ssn FROM employee
  UNION
    SELECT b.emp, e.super_ssn FROM boss b JOIN employee e ON b.mgr = e.ssn
)
SELECT * FROM boss;
```

```mermaid
flowchart TD
  E1["Worker"] --> E2["Supervisor"] --> E3["Manager"]
```

## What is a join? Explain the types of joins with examples. | 5 | predicted
Keywords: Cartesian product plus selection; inner; theta; equi; natural; left, right, full outer; NULL

**Definition.** A **join** (⋈) combines related tuples of two relations into single tuples, keeping only the pairs that satisfy a condition. It equals a Cartesian product followed by a selection.

```eer
canvas 680 150
venn inner 90 60 Inner join
venn left 255 60 Left outer join
venn right 420 60 Right outer join
venn full 585 60 Full outer join
```

**1. Inner join:** keeps only matching tuples.

- **Theta join:** the condition may use any comparison (=, <, >, <>).
- **Equi join:** the condition uses only **=**; the common column appears twice.
- **Natural join:** an equi join on the columns with the same name, shown **once**.

**2. Outer join:** also keeps tuples without a match, filling the empty side with **NULL**.

- **Left:** all tuples of the left relation. **Right:** all of the right. **Full:** all of both.

**Example.** DEPARTMENT = {(1, Computer), (3, Economics)}; STAFF = {(Mohan, 1), (Sita, NULL)}.

| Join | Result (Dept, Staff) |
|---|---|
| Natural (inner) | (Computer, Mohan) |
| Left outer | (Computer, Mohan), (Economics, **NULL**) |
| Right outer | (Computer, Mohan), (**NULL**, Sita) |
| Full outer | (Computer, Mohan), (Economics, NULL), (NULL, Sita) |

## Differentiate between indexing and hashing. | 5 | predicted
Keywords: search key and pointer; hash function; bucket; range query; exact match; B+ tree; static and dynamic

**Indexing** uses a separate sorted file of (key, pointer) entries to find records. **Hashing** calculates the address of a record from its key.

```mermaid
flowchart LR
  K1["Key 25"] --> I["Search index"] --> P["Pointer"] --> R1[("Record")]
  K2["Key 25"] --> H["h(25) = 25 mod 7 = 4"] --> R2[("Bucket 4")]
```

| Basis | Indexing | Hashing |
|---|---|---|
| Method | Search, then follow a pointer | Calculate the address |
| Extra structure | Index file | None for the hash key |
| Exact match | A few block reads | About one block read |
| Range query | **Good**, entries are in order | **Poor**, neighbours are scattered |
| Sorted output | Yes | No |
| Main problem | Space and slower updates | Collisions and overflow |
| Types | Primary, clustering, secondary, multilevel | Static, dynamic |

**When to use:** hashing for "roll number = 25"; a B+ tree index for "marks between 60 and 80".
