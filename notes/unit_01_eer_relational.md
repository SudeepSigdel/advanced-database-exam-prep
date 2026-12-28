**Unit map:** ER (the base) → EER (adds *is-a*, categories, aggregation) → map it to tables → SQL → how tables are stored on disk (files, hashing, indexing).

```mermaid
flowchart LR
  A["ER model"] --> B["EER model"] --> C["Relational tables"] --> D["SQL"] --> E["Files, hashing, indexes"]
```

## ER model revised | basic

> [!PLAIN] Before building a database, draw it: which things exist, what we know about them, and how they connect.

> [!KEY]
> An ER model is a picture of data: **entities** (things), **attributes** (their properties) and **relationships** (links between things).

| Symbol (Chen notation) | Meaning | Example |
|---|---|---|
| Rectangle | **Entity type** | STUDENT |
| Double rectangle | **Weak entity**: no key of its own, depends on an owner | DEPENDENT of EMPLOYEE |
| Oval | Attribute | Name |
| Underlined oval | **Key attribute**: unique for every entity | Roll_no |
| Double oval | **Multivalued** attribute | Phone numbers |
| Dashed oval | **Derived** attribute | Age (from DOB) |
| Oval with sub-ovals | **Composite** attribute | Name = First + Last |
| Diamond | **Relationship** | ENROLLS |
| 1, N, M on the lines | **Cardinality ratio**: 1:1, 1:N, M:N | one department, many employees |
| Double line | **Total participation**: every entity takes part | every LOAN has a BOOK |

```eer
canvas 620 150
rect S 90 60 STUDENT
dia R 310 60 ENROLLS
rect C 530 60 COURSE
line S R M
line R C N
text 90 125 entity
text 310 125 relationship (M:N)
text 530 125 entity
```

> [!REMEMBER]
> Plain ER **cannot** show "is-a" hierarchies, categories, or a relationship connected to another relationship. That is why **EER** exists.

## EER model and its features | must | 2080, 2079

> [!PLAIN] ER could not say “a secretary is a kind of employee”. EER adds that, and a few related tools.

> [!KEY]
> ==EER = ER + subclasses/superclasses, inheritance, specialization/generalization with constraints, union types and aggregation.==

| # | Feature | One-line meaning |
|---|---|---|
| 1 | **Superclass and subclass** | General type and its special sub-groups |
| 2 | **Inheritance** | Subclass gets the superclass's attributes and relationships |
| 3 | **Specialization** | Split a superclass into subclasses (top-down) |
| 4 | **Generalization** | Merge classes into a superclass (bottom-up) |
| 5 | **Constraints** | Disjoint/overlap and total/partial |
| 6 | **Hierarchy and lattice** | Single or multiple inheritance |
| 7 | **Union type (category)** | Subclass of a union of different superclasses |
| 8 | **Aggregation** | A relationship treated as an entity |

```mermaid
mindmap
  root((EER))
    Superclass and subclass
      Inheritance
    Specialization
    Generalization
    Constraints
      Disjoint or overlap
      Total or partial
    Union type
    Aggregation
```

> [!REMEMBER]
> **S-I-S-G-C-H-U-A**: "Some Indian Students Get Coaching; Hari Uses Apps" → Subclass, Inheritance, Specialization, Generalization, Constraints, Hierarchy, Union, Aggregation.

## Superclass, subclass and inheritance | must | 2082

> [!PLAIN] A general group and a special group inside it. The special one gets everything the general one has, plus extras.

> [!KEY]
> A **subclass** is a meaningful sub-group of a **superclass**. Every subclass member ==IS-A== member of the superclass and **inherits** all its attributes and relationships.

- **Superclass (supertype):** holds what is common, for example EMPLOYEE(Ssn, Name, Address).
- **Subclass (subtype):** adds its own **local (specific)** attributes and relationships, for example SECRETARY(Typing_speed).
- It is the **same real-world entity** in a more specific role, not a second object.

```eer
canvas 640 290
rect E 320 40 EMPLOYEE / Ssn, Name, Address
circ d 320 135 d
rect S 120 235 SECRETARY / Typing_speed
rect T 320 235 TECHNICIAN / Tgrade
rect G 520 235 ENGINEER / Eng_type
line E d
sub d S
sub d T
sub d G
```

**How to draw it in the exam:** superclass rectangle → line to a small circle containing **d** or **o** → one line to each subclass with the **⊂ symbol** (open side facing the superclass).

> [!EXAMPLE]
> PERSON(Id, Name, DOB) with subclass STUDENT(Major, GPA). The student "Sita" has Id, Name and DOB (inherited) **plus** Major and GPA (local).

| | Hierarchy | Lattice |
|---|---|---|
| Parents per subclass | **Exactly one** | **More than one** |
| Inheritance | Single | Multiple (**shared subclass**) |
| Example | SECRETARY under EMPLOYEE | ENGINEERING_MANAGER under ENGINEER and MANAGER |

## Specialization vs generalization | must | 2080

> [!PLAIN] The same family tree built two ways: split one big group, or join small groups into a big one.

> [!KEY]
> ==Specialization splits (top-down); generalization gathers (bottom-up).== The final diagram can be identical; only the design direction differs.

```mermaid
flowchart TB
  subgraph G["Generalization: start specific, merge"]
    direction BT
    CAR["CAR"] --> V["VEHICLE"]
    TR["TRUCK"] --> V
  end
  subgraph S["Specialization: start general, split"]
    direction TB
    E["EMPLOYEE"] --> SE["SECRETARY"]
    E --> EN["ENGINEER"]
  end
```

| Basis | Specialization | Generalization |
|---|---|---|
| Direction | **Top-down** | **Bottom-up** |
| Starts with | One entity type | Several entity types |
| Looks for | **Differences** | **Similarities** |
| Result | New subclasses with extra attributes | New superclass with shared attributes |
| Thinking | Refinement | Abstraction |
| Example | EMPLOYEE → SECRETARY, ENGINEER | CAR, TRUCK → VEHICLE |

## Constraints on specialization and generalization | must | 2082, 2081

> [!PLAIN] Two yes/no questions: can someone be in two subgroups at once, and must everyone be in one?

> [!KEY]
> Two main constraints: ==Disjointness== (can one entity be in **several** subclasses?) and ==Completeness== (must it be in **at least one**?).

### 1. Disjointness

| | Disjoint | Overlapping |
|---|---|---|
| Letter in circle | **d** | **o** |
| An entity can be in | **At most one** subclass | **Several** subclasses |
| Subclass sets | Mutually exclusive | Intersect |
| Example | An employee is a Secretary **or** an Engineer | A person is a Student **and** an Employee |

### 2. Completeness (totalness)

| | Total | Partial |
|---|---|---|
| Line from superclass | **Double** | **Single** |
| Meaning | **Every** superclass entity is in some subclass | Some entities may be in **none** |
| Example | Every VEHICLE is a CAR or a TRUCK | Some employees have no special job type |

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
text 160 265 disjoint + partial
text 480 265 overlapping + total
```

**Four combinations:** disjoint-total, disjoint-partial, overlapping-total, overlapping-partial.

### 3. How membership is decided

| Type | Membership decided by | Example |
|---|---|---|
| **Predicate (condition) defined** | A condition on a superclass attribute | `Job_type = 'Secretary'` |
| **Attribute defined** | All subclasses use the **same** defining attribute | Job_type |
| **User defined** | A user assigns each entity by hand | Manager picks team members |

### 4. Insertion and deletion rules

- Deleting from a superclass **deletes it from all its subclasses**.
- Inserting into a superclass must also insert it into the matching predicate-defined subclass.
- With **total** specialization, a new superclass entity **must** be put into at least one subclass.

> [!TRAP]
> Writing "disjoint means total". They are **independent**: d/o is about **overlap**; total/partial is about **completeness**.

## Union types (categories) | basic

> [!PLAIN] One role that can be filled by very different things: an owner may be a person, a bank or a company.

> [!KEY]
> A **category** is a subclass of the ==UNION of superclasses of different entity types==. Each member comes from **exactly one** of them.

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

> [!EXAMPLE]
> A vehicle OWNER can be a person, a bank **or** a company. An owner inherits the attributes of only the one it actually is (**selective inheritance**).

| | Shared subclass | Union type (category) |
|---|---|---|
| Set operation | **Intersection** | **Union** |
| A member belongs to | **All** superclasses | **One** superclass |
| Inherits | From all of them | Only from its own |
| Example | ENGINEERING_MANAGER | OWNER |

A category can be **total** (holds every entity of the union) or **partial**.

## Aggregation | must | 2080, 2079

> [!PLAIN] Wrap a relationship in a box and treat the box as a single thing, so something else can relate to it.

> [!KEY]
> ==Aggregation treats a relationship, with its participating entities, as one higher-level entity== so it can take part in another relationship.

**Why:** ER cannot connect a diamond to another diamond.

```eer
canvas 640 300
area 40 20 560 100 WORKS_ON (treated as one entity)
rect E 130 75 EMPLOYEE
dia W 320 75 works_on
rect P 510 75 PROJECT
dia M 320 180 monitors
rect G 320 265 MANAGER
line E W M
line W P N
line 320,120 M
line M G
```

> [!EXAMPLE]
> Employees work on projects. A manager monitors **each (employee, project) assignment**, not just the employee or just the project.

**Tables:**

| Table | Primary key | Foreign keys |
|---|---|---|
| WORKS_ON | (Emp_id, Proj_id) | → EMPLOYEE, → PROJECT |
| MONITORS | (Emp_id, Proj_id, Mgr_id) | (Emp_id, Proj_id) → WORKS_ON; Mgr_id → MANAGER |

| Aggregation | Specialization |
|---|---|
| **has-a / part-of** | **is-a** |
| Groups a relationship | Classifies entities |
| No inheritance | Inheritance |

> [!TRAP]
> Drawing a ternary relationship instead. A ternary means all three join **in one fact**; aggregation means one relationship happens first and another relates **to it**.

## Relational model revised | basic

> [!PLAIN] Everything is a table. Keys say which row is which and how tables point to each other.

> [!KEY]
> Data is stored in **relations (tables)**; rows are **tuples**, columns are **attributes**.

```mermaid
flowchart LR
  R["Relation STUDENT"] --> A["Attribute = column"]
  R --> T["Tuple = row"]
  A --> D["Domain = allowed values"]
  R --> Dg["Degree = number of columns"]
  R --> C["Cardinality = number of rows"]
```

| Key | Meaning |
|---|---|
| **Superkey** | Any set of attributes that identifies a tuple |
| **Candidate key** | A **minimal** superkey |
| **Primary key** | The chosen candidate key; cannot be NULL |
| **Alternate key** | Candidate keys not chosen |
| **Foreign key** | References the primary key of another relation |

| Integrity constraint | Rule |
|---|---|
| Domain | Values come from the attribute's domain |
| Key | No two tuples have the same key |
| **Entity integrity** | Primary key is never NULL |
| **Referential integrity** | A foreign key matches an existing key or is NULL |

| Algebra symbol | Operation |
|---|---|
| σ | Select rows |
| π | Project columns |
| ⋈ | Join |
| × | Cartesian product |
| ∪ ∩ − | Union, intersection, difference |
| ÷ ρ | Division, rename |

## Mapping ER and EER to relations | must | 2082, 2079

> [!PLAIN] The recipe for turning a diagram into actual tables.

> [!KEY]
> ER part: **7 steps**. EER part: ==options 8A, 8B, 8C, 8D== for specialization and **step 9** for union types.

### Steps 1 to 7 (ER)

| Step | ER construct | Becomes |
|---|---|---|
| 1 | Strong entity | A table; composite → simple parts; choose PK |
| 2 | Weak entity | A table; PK = **owner PK + partial key** |
| 3 | 1:1 relationship | **FK** in one side (prefer the total side), or merge, or cross-reference table |
| 4 | 1:N relationship | FK on the **N side** |
| 5 | M:N relationship | **New table**; PK = both FKs |
| 6 | Multivalued attribute | **New table**; PK = (owner FK, value) |
| 7 | n-ary relationship (n > 2) | **New table** with an FK per participant |

```mermaid
flowchart TD
  Q{"What are you mapping?"} -->|entity| E["Own table"]
  Q -->|"1:1 or 1:N"| F["Foreign key"]
  Q -->|"M:N, multivalued, n-ary"| N["New table"]
  Q -->|specialization| S{"Constraint?"}
  S -->|any| A["8A"]
  S -->|"total + disjoint"| B["8B"]
  S -->|"disjoint"| C["8C"]
  S -->|"overlapping"| D["8D"]
```

### Step 8: specialization (superclass C, subclasses S1…Sm)

| Option | Tables | Use when | Cost |
|---|---|---|---|
| **8A** | One for C **and** one per subclass (PK = FK to C) | **Any** case | Needs joins |
| **8B** | Only subclass tables, each with all C's attributes | **Total** (disjoint recommended) | Duplicates if overlapping |
| **8C** | One table + **one type attribute** | **Disjoint** | Many NULLs |
| **8D** | One table + **one Boolean flag per subclass** | **Overlapping** (also disjoint) | Many NULLs |

### Step 9: union type

Create a table for the category with a **surrogate key** (Owner_id), and add Owner_id as a foreign key in each superclass table, because the superclasses have different keys.

> [!EXAMPLE]
> PERSON(Pid, Name) specialized into STUDENT(Major) and TEACHER(Salary), **overlapping, partial**.
> - **8A:** `PERSON(Pid, Name)`, `STUDENT(Pid→PERSON, Major)`, `TEACHER(Pid→PERSON, Salary)`
> - **8D:** `PERSON(Pid, Name, IsStudent, Major, IsTeacher, Salary)`
> - **8B is wrong here:** a person who is neither would be lost.

> [!REMEMBER]
> **A = All cases. B = only if Both total (and disjoint). C = one tyPe Column. D = many Digital flags.**

## SQL and advanced features | basic

> [!PLAIN] The language used to create tables and ask them questions, plus extras that let the database do more work.

> [!KEY]
> SQL has DDL (define), DML (query and change), DCL (grant) and TCL (commit), plus advanced features such as views, triggers and recursion.

```mermaid
flowchart LR
  SQL --> DDL["DDL: CREATE, ALTER, DROP"]
  SQL --> DML["DML: SELECT, INSERT, UPDATE, DELETE"]
  SQL --> DCL["DCL: GRANT, REVOKE"]
  SQL --> TCL["TCL: COMMIT, ROLLBACK"]
```

```sql
CREATE TABLE employee(
  ssn CHAR(9) PRIMARY KEY, name VARCHAR(30) NOT NULL,
  salary DECIMAL(9,2) CHECK (salary > 0),
  dno INT REFERENCES department(dno));

SELECT d.dname, COUNT(*), AVG(e.salary)
FROM employee e JOIN department d ON e.dno = d.dno
GROUP BY d.dname HAVING COUNT(*) > 5;
```

| Advanced feature | What it does | Tiny example |
|---|---|---|
| **View** | Virtual table | `CREATE VIEW rich AS SELECT * FROM employee WHERE salary > 90000` |
| **Assertion / CHECK** | Declarative rule | `CHECK (salary > 0)` |
| **Trigger** | Runs on an event (Unit 5) | `AFTER UPDATE ON employee` |
| **Stored procedure / function** | Code kept in the database | `CREATE PROCEDURE raise_pay(...)` |
| **Outer join** | Keeps unmatched rows | `LEFT JOIN` |
| **Recursive query** | Walks hierarchies | `WITH RECURSIVE` |
| **Window function** | Ranking without grouping | `RANK() OVER (ORDER BY salary)` |
| **Embedded / dynamic SQL, JDBC** | SQL from a program | `PreparedStatement` |
| **Object-relational** | Types, REF, arrays (Unit 2) | `CREATE TYPE` |

## File structures: primary file organization | imp | 2080

> [!PLAIN] How rows are arranged on disk, like books piled anyhow, sorted on a shelf, or in numbered lockers.

> [!KEY]
> ==Primary file organization decides how records are physically placed in disk blocks==, and so how they can be found.

```mermaid
flowchart LR
  F["File"] --> B["Blocks (pages)"] --> R["Records"]
```

| Organization | Placement | Equality search cost | Good for | Weak at |
|---|---|---|---|---|
| **Heap** (unordered) | Added at the end | Linear, about b/2 | Fast insert, bulk load | Searching |
| **Sorted** (sequential) | Ordered by a field | Binary, ⌈log₂ b⌉ | Range queries | Inserting |
| **Hashed** | Address = h(key) | About 1 | Exact-match search | Ranges |
| **B-tree organized** | In a tree | Tree height | Both | Extra upkeep |

**Secondary organization** = indexes added on top, without moving the records.

> [!EXAMPLE]
> Block size B = 1024 bytes, record size R = 100 bytes, r = 30,000 records.
> Blocking factor **bfr = ⌊B/R⌋ = 10**; blocks **b = ⌈r/bfr⌉ = 3000**.

## Hashing | must | 2081, 2080

> [!PLAIN] Work out where a record is from its key with a sum, instead of looking for it.

> [!KEY]
> ==Hashing computes the block address directly from the key==, so an equality search needs about **one disk access**.

```mermaid
flowchart LR
  K["Key K = 23"] --> H["h(K) = K mod 7"] --> B["Bucket 2"] --> R[("Record on disk")]
```

### Collision resolution

A **collision** is when two keys get the same bucket.

| Method | What happens |
|---|---|
| **Open addressing** (linear probing) | Use the next free slot |
| **Chaining** | Link an overflow record or block to the bucket |
| **Multiple hashing** | Apply a second hash function |

> [!EXAMPLE]
> M = 7, insert **23, 14, 31, 42, 9, 17**. Home buckets are 2, 0, 3, 0, 2, 3.

| Bucket | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| **Chaining** | 14 → 42 | – | 23 → 9 | 31 → 17 | – | – | – |
| **Linear probing** | 14 | 42 | 23 | 31 | 9 | 17 | – |

### Static vs dynamic hashing

| | Static | Extendible | Linear |
|---|---|---|---|
| Number of buckets | Fixed | Grows | Grows one at a time |
| Extra structure | Overflow chains | **Directory** (2^d entries) | **Split pointer**, no directory |
| On overflow | Chain grows | Split bucket; directory may double | Split the next bucket in order |

```mermaid
flowchart LR
  subgraph Dir["Directory, global depth 2"]
    a["00"]
    b["01"]
    c["10"]
    d["11"]
  end
  a --> A["Bucket A, local depth 2"]
  b --> B["Bucket B, local depth 2"]
  c --> C["Bucket C, local depth 1"]
  d --> C
```

### Why hashing improves efficiency

| Benefit | Limitation |
|---|---|
| Direct address, **O(1)** access | Bad for **range** and ordered queries |
| No index to read or keep up to date | **Collisions** and overflow |
| Fast insert and delete | Static hashing wastes space or overflows |
| Used in hash joins and sharding | Only helps searches on the **hash key** |

## Indexing | must | 2079

> [!PLAIN] A short sorted list that says where each record is, like the index of a book.

> [!KEY]
> An index is a small ordered file of ==(key value, pointer)== entries, like the index at the back of a book.

**Gain:** fewer disk accesses, faster search, range, sort and join. **Cost:** extra storage and slower insert, update, delete.

| Index type | Built on | Dense or sparse | Entries |
|---|---|---|---|
| **Primary** | **Ordering key** field | Sparse | One per **block** |
| **Clustering** | Ordering **non-key** field | Sparse | One per **distinct value** |
| **Secondary** | **Non-ordering** field | Dense (for keys) | One per record or value |

```mermaid
flowchart LR
  subgraph I["Sparse primary index"]
    i1["1 → block 1"]
    i2["21 → block 2"]
  end
  subgraph D["Data file, sorted"]
    b1[("1, 5, 9, 15")]
    b2[("21, 25, 30, 34")]
  end
  i1 --> b1
  i2 --> b2
```

> [!REMEMBER]
> **Dense** = an entry for **every** record. **Sparse** = an entry for **some** (usually one per block). A file can have only one primary or clustering index, but many secondary ones.

## Multilevel index, B-tree and B+ tree | imp | 2079

> [!PLAIN] When the index gets big, make an index for the index.

> [!KEY]
> A multilevel index is ==an index on the index==, repeated until the top level fits in **one block**. Search cost = **t + 1** block accesses (t levels).

```mermaid
flowchart TD
  T["Level 2: 1 block"] --> A["Level 1: block 1"]
  T --> B["Level 1: block 2 ... 45"]
  A --> D1[("Data blocks")]
  B --> D2[("Data blocks")]
```

> [!EXAMPLE]
> 30,000 records, B = 1024, R = 100, index entry = 15 bytes.
> 1. bfr = 10, data blocks = 3000.
> 2. Fan-out = ⌊1024/15⌋ = 68.
> 3. Level 1: ⌈3000/68⌉ = 45 blocks. Level 2: ⌈45/68⌉ = 1 block. So t = 2.

| Method | Block accesses |
|---|---|
| Binary search on the data file | ⌈log₂ 3000⌉ = **12** |
| Single-level index | ⌈log₂ 45⌉ + 1 = **7** |
| Multilevel index | t + 1 = **3** |

```mermaid
flowchart TD
  R["30 | 60"] --> L1["10 | 20"]
  R --> L2["40 | 50"]
  R --> L3["70 | 80"]
  L1 -.leaf link.-> L2
  L2 -.leaf link.-> L3
```

| B-tree | B+ tree |
|---|---|
| Data pointers in **all** nodes | Data pointers **only in leaves** |
| Leaves not linked | **Leaves linked**: fast range scan |
| Lower fan-out, deeper | Higher fan-out, shallower |

## Which is which | must

> [!PLAIN] The pairs in this unit that are easiest to swap by mistake. Cover the middle columns and test yourself.

| Don't mix up | First one is | Second one is | Quick test |
|---|---|---|---|
| **Specialization** / **Generalization** | Split one into many | Merge many into one | Did you start with the big group? |
| **Disjoint** / **Overlapping** | At most one subgroup | Several allowed | Can Ram be both? |
| **Total** / **Partial** | Everyone is in a subgroup | Some are in none | Can Ram be in neither? |
| **Shared subclass** / **Union type** | Member of **all** parents | Member of **one** parent | AND or OR? |
| **Aggregation** / **Specialization** | has-a: boxes a relationship | is-a: kinds of an entity | Say “is a”. Does it make sense? |
| **Primary** / **Secondary index** | On the field the file is sorted by | On any other field | Is the file sorted on it? |
| **Dense** / **Sparse index** | Entry per record | Entry per block | Count the entries |
| **B-tree** / **B+ tree** | Data pointers everywhere | Data pointers in linked leaves | Are leaves chained? |
