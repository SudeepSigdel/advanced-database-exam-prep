## Explain the features of the EER model. Compare specialization with generalization. | 10 | 2080:1
Keywords: semantic modelling; superclass/subclass; inheritance; specialization (top-down); generalization (bottom-up); disjoint/overlap; total/partial; union type; aggregation

**Introduction.** The **Enhanced Entity Relationship (EER)** model is the ER model extended with **semantic modelling concepts** so that complex applications can be modelled more accurately.

**Features**

1. **Superclass and subclass:** a general entity type and its meaningful sub-groups. Every subclass member IS-A member of the superclass.
2. **Attribute and relationship inheritance:** a subclass gets all of the superclass's attributes and relationships and may add local ones.
3. **Specialization:** defining subclasses of an entity type (top-down).
4. **Generalization:** forming a superclass from common features (bottom-up).
5. **Constraints:** *disjointness* (d or o) and *completeness* (total or partial).
6. **Hierarchies and lattices:** single and multiple inheritance.
7. **Union types (categories):** a subclass of the union of different superclasses.
8. **Aggregation:** a relationship treated as a higher-level entity.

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

## Distinguish between disjointness and overlap constraints. | 5 | 2082:9
Keywords: at most one subclass; more than one subclass; d and o; mutually exclusive; intersecting sets

Both answer: *how many subclasses may one superclass entity belong to?*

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

**Note:** disjointness is separate from **completeness** (total or partial).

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

**Why use them:** avoids repeating attributes, avoids NULLs, and lets a relationship apply only to the subtype (only TEACHER *teaches* a COURSE).

**Tables:** `PERSON(Id, Name, DOB)`, `STUDENT(Id→PERSON, Major, GPA)`, `TEACHER(Id→PERSON, Salary, Dept)`.

## What is aggregation? Explain with a suitable example. | 5 | 2080:5 2079:5
Keywords: relationship treated as entity; higher-level entity; has-a / part-of; relationship between relationships

**Definition.** **Aggregation** is an abstraction in which a **relationship set, together with its participating entities, is treated as a single higher-level entity** so that it can take part in another relationship.

**Need.** The ER model cannot connect one relationship directly to another.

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

**Relational schema**

- `WORKS_ON(Emp_id, Proj_id)`, primary key (Emp_id, Proj_id)
- `MONITORS(Emp_id, Proj_id, Mgr_id)`, with (Emp_id, Proj_id) → WORKS_ON and Mgr_id → MANAGER

| Aggregation | Generalization |
|---|---|
| has-a / part-of | is-a |
| Combines a relationship into a unit | Combines similar entity types |
| No inheritance | Inheritance |

## How do you map EER to relations? Illustrate with an example. | 5 | 2082:11
Keywords: 7 ER steps; foreign key; new relation; options 8A, 8B, 8C, 8D; surrogate key

**A. ER constructs**

| Construct | Mapping |
|---|---|
| Strong entity | Relation with primary key |
| Weak entity | Relation; key = owner key + partial key |
| 1:1 | Foreign key on one side |
| 1:N | Foreign key on the N side |
| M:N, multivalued, n-ary | New relation |

**B. Specialization** (superclass C, subclasses Si)

- **8A:** relation for C plus one per Si sharing the key. Works for all cases.
- **8B:** relations for Si only. Needs total (preferably disjoint).
- **8C:** single relation with a type attribute. Disjoint.
- **8D:** single relation with Boolean flags. Overlapping.

**C. Union type:** category relation with a **surrogate key**.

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

## Why is hashing important to store data? What is primary file organization? | 5 | 2080:4
Keywords: hash function h(K); bucket; direct access; O(1); collision; heap, sorted, hashed

**Hashing** computes the **disk block (bucket) address** of a record from its **hash key** using a function such as `h(K) = K mod M`.

```mermaid
flowchart LR
  K["Key"] --> H["h(K) = K mod M"] --> B["Bucket"] --> R[("Record")]
```

**Importance**

- About **one disk access** for an equality search.
- No index to traverse or maintain.
- Fast insertion and deletion.
- Used in hash joins and data partitioning.

**Primary file organization** is the way records are **physically placed in disk blocks**, which fixes the main access method.

| Organization | Placement | Search |
|---|---|---|
| Heap | End of file | Linear |
| Sorted | By ordering field | Binary |
| Hashed | By h(key) | Direct |

**Example.** With M = 7, key 23 goes to bucket 23 mod 7 = 2.

## What is hashing? How does hashing improve database efficiency? | 5 | 2081:5
Keywords: hash function; bucket; collision; chaining; open addressing; extendible and linear hashing; fewer disk I/O

**Hashing** maps a search key to a **bucket address** with a hash function, so the record is **calculated**, not searched for.

**How it improves efficiency**

| Operation | Heap file | Sorted file | Hashed file |
|---|---|---|---|
| Equality search | b/2 blocks | log₂ b blocks | **about 1 block** |

So a 3000-block file needs about 1500 reads (heap), 12 (sorted) or **1** (hashed).

It also gives fast insert and delete, saves index space and supports **hash joins** and **sharding**.

**Collision** (two keys, one bucket) is handled by **chaining**, **open addressing** or **multiple hashing**.

**Example** (M = 7, keys 23, 14, 31, 42, 9, 17):

| Bucket | 0 | 2 | 3 |
|---|---|---|---|
| Keys (chained) | 14 → 42 | 23 → 9 | 31 → 17 |

**Dynamic hashing** (extendible, linear) lets the file grow without full reorganization.

**Limitation:** no help for range or ordered queries.

## Why is indexing important? What is a multilevel index? | 5 | 2079:4
Keywords: (key, pointer); fewer disk accesses; primary, clustering, secondary; index on an index; fan-out; t + 1 accesses; B+ tree

**Index:** an auxiliary ordered file of **(search key, pointer)** entries, like a book's index.

**Importance:** fewer disk accesses; faster search, range queries, sorting and joins. The cost is extra space and slower updates.

**Types:** **primary** (sparse, on the ordering key), **clustering** (ordering non-key), **secondary** (dense, non-ordering field).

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

**Example.** A vehicle OWNER is a person, a bank or a company, and inherits only that one's attributes.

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
