# Unit 1 — Enhanced ER Model and Relational Model (8 hrs) ⭐⭐⭐

> 🔥 EER constraints/aggregation asked in **every** paper. Hashing 2/4, Indexing 1/4, Mapping 2/4.

---

## 1.1 ER Model Revised ⭐
**Simple idea:** ER model = a picture of data: **entities** (things), **attributes** (properties), **relationships** (links).

| Concept | Meaning | Symbol |
|---|---|---|
| **Entity** | Real-world object (Student) | Rectangle |
| **Weak entity** | No key of its own; depends on owner | Double rectangle |
| **Attribute** | Property (name) | Oval |
| **Key attribute** | Unique identifier | Underlined oval |
| **Multivalued attribute** | Many values (phones) | Double oval |
| **Derived attribute** | Computed (age from DOB) | Dashed oval |
| **Composite attribute** | Made of parts (name = first+last) | Oval with sub-ovals |
| **Relationship** | Association among entities | Diamond |
| **Cardinality** | 1:1, 1:N, M:N | 1 / N labels |
| **Participation** | **Total** (double line) / **Partial** (single) | |

The basic ER model **cannot** express "is-a" relationships, categories or relationships between relationships → hence **EER**.

---

## 1.2 Enhanced ER (EER) Model — Features ⭐⭐⭐
**Asked in:** 2080 (Q1), 2079 (Q1)

**Definition:** **EER model** = ER model **plus** semantic-modelling concepts: **subclass/superclass, inheritance, specialization/generalization, constraints, union types (categories) and aggregation**.

**Features of EER:** (1) Subclasses & superclasses (2) Attribute & relationship **inheritance** (3) **Specialization** (4) **Generalization** (5) **Constraints** on them (disjoint/overlap, total/partial) (6) **Union types / categories** (7) **Aggregation** (8) Hierarchies and **lattices**, multiple inheritance.

---

## 1.3 Subclasses, Superclasses and Inheritance (Super type / Sub type) ⭐⭐⭐
**Asked in:** 2082 (Q8)

**Simple idea:** An EMPLOYEE can be a SECRETARY, ENGINEER or TECHNICIAN. Each of these **is still an employee** (has name, ssn) but has **extra** things (typing speed, engineering degree).

- **Superclass (super type):** the **general** entity type (EMPLOYEE).
- **Subclass (sub type):** a **more specific, meaningful subgrouping** of the superclass (SECRETARY, ENGINEER).
- Every subclass entity **is a** (IS-A) member of the superclass: *same real-world entity* in a distinct role.
- **Type inheritance:** subclass **inherits all attributes and relationships** of its superclass, and may have **its own (local/specific) attributes** and relationships.

```mermaid
flowchart TD
    E["EMPLOYEE<br/>Ssn, Name, Birth_date, Address"] --> D(("d"))
    D --> S["SECRETARY<br/>Typing_speed"]
    D --> T["TECHNICIAN<br/>Tgrade"]
    D --> G["ENGINEER<br/>Eng_type"]
```
**Draw it like:** rectangle EMPLOYEE → line to a circle with **d** (or **o**) → lines to subclasses with a **⊂ (U-shaped)** symbol facing the superclass; **double line** from superclass to circle if **total**.

**Example:** `STUDENT` ISA `PERSON`: PERSON(Id, Name, DOB); STUDENT(Major, GPA). Student inherits Id, Name, DOB.

**Hierarchy vs lattice:** hierarchy = each subclass has **one** superclass (**single inheritance**); lattice = a subclass can have **several** superclasses (**multiple inheritance**) — e.g., ENGINEERING_MANAGER ⊂ ENGINEER, MANAGER, SALARIED_EMPLOYEE (**shared subclass**).

---

## 1.4 Specialization and Generalization ⭐⭐⭐
**Asked in:** 2080 (Q1)

- **Specialization (top-down):** defining a **set of subclasses** of an entity type, based on distinguishing characteristics. EMPLOYEE → {SECRETARY, TECHNICIAN, ENGINEER} by *job type*.
- **Generalization (bottom-up):** **abstracting** common features of several entity types into a **superclass**. CAR and TRUCK → VEHICLE (common: Vehicle_id, Price, License_no).

```mermaid
flowchart LR
    subgraph Specialization["SPECIALIZATION (top-down)"]
    A1["Superclass"] --> A2["Sub 1"]
    A1 --> A3["Sub 2"]
    end
    subgraph Generalization["GENERALIZATION (bottom-up)"]
    B2["Class 1"] --> B1["Superclass"]
    B3["Class 2"] --> B1
    end
```

### Compare specialization with generalization
| Basis | Specialization | Generalization |
|---|---|---|
| Direction | **Top-down** | **Bottom-up** |
| Starts with | One entity set (superclass) | Several entity sets |
| Process | **Splits** into sub-groups by differences | **Merges** by common features |
| Emphasis | **Differences** between entities | **Similarities** |
| Result | New subclasses with **extra attributes** | New **superclass** with shared attributes |
| Attributes | Adds specific (local) attributes | Pulls common attributes up |
| Example | EMPLOYEE → SECRETARY, ENGINEER | CAR, TRUCK → VEHICLE |
| Concept | Refinement | Abstraction |

> 💡 Both give the **same final structure** (ISA hierarchy); they differ only in *design direction*.

---

## 1.5 Constraints and Characteristics of Specialization & Generalization ⭐⭐⭐
**Asked in:** 2082 (Q7, Q9), 2081 (Q4)

### A. Constraints on **membership** (how entities are assigned to subclasses)
- **Predicate-defined (condition-defined):** subclass members decided by a **condition on an attribute** of the superclass, e.g., `Job_type = 'Secretary'`.
- **Attribute-defined:** all subclasses defined by the **same attribute** (**defining attribute**) — `Job_type`.
- **User-defined:** **user** manually assigns entities to a subclass (no condition).

### B. The **two main constraints** (always answer these)
**1. Disjointness (disjoint / overlap) constraint** — can an entity belong to more than one subclass?
- **Disjoint (d):** an entity can be a member of **at most ONE** subclass. e.g., EMPLOYEE is *either* SECRETARY *or* ENGINEER.
- **Overlapping (o):** an entity **may be a member of more than one** subclass. e.g., a PART can be both MANUFACTURED and PURCHASED; a person can be STUDENT and EMPLOYEE.

**2. Completeness (totalness) constraint** — must every superclass entity be in a subclass?
- **Total (double line):** **every** entity in the superclass **must** be a member of **at least one** subclass. e.g., every VEHICLE is a CAR or TRUCK.
- **Partial (single line):** an entity **need not** belong to any subclass. e.g., some EMPLOYEEs are neither SECRETARY, ENGINEER nor TECHNICIAN.

**Four combinations:** disjoint-total, disjoint-partial, overlap-total, overlap-partial.

```mermaid
flowchart TD
    subgraph one["Disjoint + Partial"]
    P1["EMPLOYEE"] --- D1(("d")) --> S1["SECRETARY"]
    D1 --> E1["ENGINEER"]
    end
    subgraph two["Overlapping + Total"]
    P2["PART"] === O2(("o")) --> M2["MANUFACTURED"]
    O2 --> U2["PURCHASED"]
    end
```
*(Double line = total. In your exam, draw `=` double line between superclass and circle.)*

### Disjointness vs overlap (asked 2082 Q9)
| Basis | Disjoint | Overlap |
|---|---|---|
| Symbol | **d** in circle | **o** in circle |
| Meaning | Entity in **at most one** subclass | Entity may be in **several** subclasses |
| Subclass sets | **Mutually exclusive** | **Intersect** |
| Example | Employee: Secretary / Engineer | Person: Student & Employee |
| Representation | Subclass sets don't intersect | Venn diagram circles intersect |

### Total vs partial
| Total | Partial |
|---|---|
| Every superclass entity is in ≥1 subclass | Some entities are in none |
| **Double line** | **Single line** |

### Characteristics (rules) of specialization/generalization hierarchies
- A subclass **inherits** all superclass attributes & relationships (and transitively through levels).
- A subclass may have **local** attributes/relationships.
- A subclass can **participate in relationships** not shared by superclass.
- **Hierarchy** (single inheritance) vs **lattice** (multiple inheritance).
- A subclass entity **must also exist in superclass** (same entity, different role).
- Can have **multiple specializations** of the same superclass (by job type AND by pay method).

---

## 1.6 Union Types (Categories) ⭐
**Simple idea:** Sometimes a subclass must pick its members from **different, unrelated** superclasses. e.g., an **OWNER** of a vehicle can be a PERSON, a BANK, or a COMPANY.

**Definition:** A **union type (category)** is a **subclass of the UNION of two or more superclasses** of **different entity types**; each member belongs to **exactly one** of the superclasses (not all) → inherits **selectively**.

```mermaid
flowchart TD
    PE["PERSON"] --> U(("U"))
    BA["BANK"] --> U
    CO["COMPANY"] --> U
    U --> OW["OWNER"]
    OW --- REG["REGISTERED_VEHICLE"]
```
**Difference from shared subclass:** shared subclass (multiple inheritance) member belongs to **ALL** superclasses (**intersection**); category member belongs to **ONE of** them (**union**).

| Shared subclass | Union type (category) |
|---|---|
| ENGINEERING_MANAGER ⊂ ENGINEER ∩ MANAGER | OWNER ⊂ PERSON ∪ COMPANY ∪ BANK |
| Must be in **all** superclasses | In **one** superclass |
| Superclasses same type | Superclasses of **different types** |
| **Total/partial** both | Total or partial |

---

## 1.7 Aggregation ⭐⭐⭐
**Asked in:** 2080 (Q5), 2079 (Q5)

**Problem:** ER model can't relate a **relationship** to another entity directly.

**Definition:** **Aggregation** is an abstraction where a **relationship set (together with its participating entities) is treated as a single higher-level entity**, so it can take part in **another relationship**. It represents a **"has-a / part-of"** relationship.

**Example:** EMPLOYEE *works_on* PROJECT. A **MANAGER** *monitors* each (employee, project) assignment — i.e., monitors the whole works_on relationship.

```mermaid
flowchart LR
    subgraph AGG["Aggregation: WORKS_ON"]
    EMP["EMPLOYEE"] --- W{"works_on"} --- PRJ["PROJECT"]
    end
    AGG --- MON{"monitors"} --- MGR["MANAGER"]
```
**Draw:** put a **dotted/solid box around** (EMPLOYEE – works_on – PROJECT); connect the *monitors* diamond to that box; other end MANAGER.

**Mapping to tables**
- `EMPLOYEE(Emp_id, ...)`, `PROJECT(Proj_id, ...)`, `MANAGER(Mgr_id, ...)`
- `WORKS_ON(Emp_id, Proj_id)` — PK(Emp_id, Proj_id)
- `MONITORS(Emp_id, Proj_id, Mgr_id)` — PK(Emp_id, Proj_id, Mgr_id); FK(Emp_id, Proj_id) → WORKS_ON; FK(Mgr_id) → MANAGER

**Other examples:** CUSTOMER *buys* PRODUCT (sale) and SALESPERSON *approves* each sale; Doctor *treats* Patient, *Lab* tests each treatment.

| Aggregation | Specialization/Generalization |
|---|---|
| **has-a / part-of** | **is-a** |
| Combines related entities+relationship | Classifies entities |
| No inheritance | Inheritance |

> ⚠️ **COMMON MISTAKE:** Confusing aggregation with generalization; or drawing a ternary relationship instead. Use ternary only when all three entities participate jointly in one relationship.

---

## 1.8 Relational Model Revised ⭐
- **Relation** = table; **tuple** = row; **attribute** = column; **domain** = allowed values; **degree** = #attributes; **cardinality** = #tuples.
- **Keys:** **superkey** (unique set), **candidate key** (minimal superkey), **primary key** (chosen CK, NOT NULL), **alternate key**, **foreign key** (references PK of another relation).
- **Integrity constraints:** **domain**, **key**, **entity integrity** (PK not null), **referential integrity** (FK matches existing PK or null), **semantic/business rules**.
- **Relational algebra:** σ select, π project, ∪, ∩, −, ×, ⋈ join, ÷ division, ρ rename.

---

## 1.9 Converting ER and EER Model to Relational Model ⭐⭐⭐
**Asked in:** 2082 (Q11), 2079 (Q1)

### Part 1 — ER → Relational (7 steps)
| Step | ER construct | Relational mapping |
|---|---|---|
| 1 | **Strong entity** | Relation with all simple attributes (composite → its simple parts); choose **PK** |
| 2 | **Weak entity** | Relation with own attributes + **FK = PK of owner**; PK = **owner PK + partial key** |
| 3 | **1:1 relationship** | Add **FK** in one side (prefer total participation side) *(or merge / cross-reference)* |
| 4 | **1:N relationship** | Add **FK on the N side** (referencing the 1 side) + relationship attributes |
| 5 | **M:N relationship** | **New relation** with FKs of both; PK = combination; + relationship attrs |
| 6 | **Multivalued attribute** | **New relation** (attribute + FK to owner); PK = (FK, attribute) |
| 7 | **n-ary relationship (n>2)** | **New relation** with FKs for all participants |

### Part 2 — EER → Relational (specialization / generalization)
Superclass **C** with attributes {k, a1…an} (k = PK); subclasses S1…Sm.

| Option | Method | Best for | Drawback |
|---|---|---|---|
| **8A — Multiple relations: superclass & subclasses** | Relation **L** for C (k, a1…an); relation **Li** for each Si with {k} ∪ attrs(Si); **PK(Li) = k (also FK → L)** | **Any** specialization: disjoint/overlap, total/partial | Joins needed to get full info |
| **8B — Multiple relations: subclass relations only** | Relation **Li** for each Si with **all** attributes of C + attrs(Si); PK = k | **Total + disjoint** (every entity in a subclass; else would lose entities) | Overlap ⇒ duplication; no superclass relation |
| **8C — Single relation with one type attribute** | One relation with {k, a1…an} ∪ attrs of all subclasses ∪ **type attribute t** | **Disjoint** only | Many **NULLs** |
| **8D — Single relation with multiple type attributes** | Single relation + **Boolean flag per subclass** | **Overlapping** (also works for disjoint) | Many NULLs |

**Union type (category) → option 9:** create a relation for the category (e.g., OWNER) with a **surrogate key** (Owner_id) and map to each superclass with the surrogate key as FK in each (since superclasses have different keys).

### Worked example (EER → tables)
EER: **PERSON**(Pid, Name, DOB) specialized into **STUDENT**(Major) and **TEACHER**(Salary); constraint: **overlapping, partial**.

Option **8A** (works for any):
```
PERSON(Pid PK, Name, DOB)
STUDENT(Pid PK/FK → PERSON, Major)
TEACHER(Pid PK/FK → PERSON, Salary)
```
Option **8D** (overlapping):
```
PERSON(Pid PK, Name, DOB, IsStudent, Major, IsTeacher, Salary)
```
Option 8B is **not** suitable here: partial ⇒ persons who are neither would be lost; overlap ⇒ duplicates.

### Worked example — Library Management EER (asked 2079 Q1)
**Design (assumptions):**
- **MEMBER**(Member_id, Name, Address, Phone) — specialized into **STUDENT**(Roll_no, Program) and **FACULTY**(Dept, Designation): **disjoint**, **partial**.
- **ITEM**(Item_id, Title, Publisher, Year) — generalization of **BOOK**(ISBN, Edition), **JOURNAL**(Volume, Issue), **DVD**(Duration): **overlapping** (a *kit* item may be both book + DVD), **total** (every item is at least one type).
- **BORROWS**: MEMBER M:N ITEM (Issue_date, Due_date, Return_date). A **LOAN** has **total participation** from ITEM? Choose: ITEM total participation in ITEM_SPECIALIZATION.
- **AUTHOR**–**BOOK** M:N *writes*; **PUBLISHER** 1:N ITEM; **LIBRARIAN** 1:N *issues* to BORROWS.

```mermaid
flowchart TD
    M["MEMBER<br/>Member_id, Name, Address, Phone"] --- D(("d")) 
    D --> ST["STUDENT<br/>Roll_no, Program"]
    D --> FA["FACULTY<br/>Dept, Designation"]
    I["ITEM<br/>Item_id, Title, Publisher, Year"] === O(("o"))
    O --> B["BOOK<br/>ISBN, Edition"]
    O --> J["JOURNAL<br/>Volume, Issue"]
    O --> DV["DVD<br/>Duration"]
    M --- BR{"BORROWS<br/>Issue_date, Due_date, Return_date"} --- I
    B --- WR{"WRITES"} --- AU["AUTHOR<br/>Author_id, Name"]
```
**Relational conversion:**
```
MEMBER(Member_id PK, Name, Address, Phone)                       -- 8A
STUDENT(Member_id PK/FK→MEMBER, Roll_no, Program)
FACULTY(Member_id PK/FK→MEMBER, Dept, Designation)

ITEM(Item_id PK, Title, Publisher_id FK, Year)                    -- 8A (overlapping+total)
BOOK(Item_id PK/FK→ITEM, ISBN, Edition)
JOURNAL(Item_id PK/FK→ITEM, Volume, Issue)
DVD(Item_id PK/FK→ITEM, Duration)

AUTHOR(Author_id PK, Name)
WRITES(Item_id FK→BOOK, Author_id FK→AUTHOR)  PK(Item_id, Author_id)
BORROWS(Member_id FK, Item_id FK, Issue_date, Due_date, Return_date) PK(Member_id, Item_id, Issue_date)
```
> Total participation of ITEM in specialization: enforce by requiring every ITEM to have a row in at least one of BOOK/JOURNAL/DVD (via application logic/trigger). 

---

## 1.10 SQL and Advanced Features ⭐
**Quick recap with examples:**
```sql
-- DDL
CREATE TABLE employee(ssn CHAR(9) PRIMARY KEY, name VARCHAR(30) NOT NULL,
                      salary DECIMAL(9,2) CHECK (salary > 0),
                      dno INT REFERENCES department(dno));
-- Joins, nested query, aggregation
SELECT d.dname, COUNT(*), AVG(e.salary)
FROM employee e JOIN department d ON e.dno = d.dno
GROUP BY d.dname HAVING COUNT(*) > 5 ORDER BY 3 DESC;

SELECT name FROM employee WHERE salary > (SELECT AVG(salary) FROM employee);
```
**Advanced features:**
- **Views:** `CREATE VIEW dept_avg AS SELECT dno, AVG(salary) a FROM employee GROUP BY dno;` (virtual table; security/simplicity)
- **Assertions / CHECK constraints**
- **Triggers** (Unit 5), **stored procedures & functions**, **cursors**
- **Embedded SQL / dynamic SQL / JDBC / ODBC**
- **Outer joins** (LEFT/RIGHT/FULL), **set operations** (UNION, INTERSECT, EXCEPT), **recursive queries** (`WITH RECURSIVE`), **window functions** (`RANK() OVER`)
- **Transactions** (COMMIT/ROLLBACK), **authorization** (GRANT/REVOKE)
- **Object-relational features** (Unit 2): UDTs, arrays, REF.

---

## 1.11 File Structures — Primary File Organization ⭐⭐
**Asked in:** 2080 (Q4)

**Concept:** Data is stored on disk in **files of records**, which are stored in fixed-size **blocks (pages)**. **Primary file organization** determines **how the file records are physically placed on disk** — and hence how they can be accessed.

| Organization | How records are placed | Search | Insert | Best for |
|---|---|---|---|---|
| **Heap (unordered)** | Appended at end | Linear: **b/2** avg | **Fast** | Bulk loading, small files |
| **Sorted (sequential / ordered)** | Ordered on **ordering field** | Binary: **⌈log₂ b⌉** | Slow (reorder) | Range queries, sorted output |
| **Hashed** | Address computed by **hash function** on **hash field** | **~1 access** (equality) | Fast | Equality search |
| **Clustered / B-tree (index-organized)** | By tree structure | **log** | Moderate | Range + equality |

**Secondary file organization** = auxiliary access structure (**indexes**) on top of the primary organization.
**Blocking factor** **bfr = ⌊B / R⌋** records per block (B block size, R record size); **blocks b = ⌈r / bfr⌉**.

---

## 1.12 Hashing ⭐⭐⭐
**Asked in:** 2081 (Q5), 2080 (Q4)

**Simple idea:** Instead of searching, **calculate** where the record is. A **hash function** converts the key (e.g., roll number) directly into a **bucket (disk block) address**.

**Definition:** **Hashing** is a technique to provide **very fast access** to records on the basis of a **search (hash) key** by computing the record's address with a **hash function h(K)**.

```mermaid
flowchart LR
    K["Hash key K<br/>(e.g., 23)"] --> H["Hash function<br/>h(K) = K mod M"] --> B["Bucket / block address"] --> R[("Record(s) on disk")]
```
**Static hashing:** fixed number of buckets **M**; bucket = a block (or cluster of blocks) holding several records.
**Common hash function:** **h(K) = K mod M** (M often prime).

### Collision & resolution
**Collision:** two keys hash to the **same bucket address**.
1. **Open addressing (linear probing):** place in next free slot.
2. **Chaining:** each bucket has a **linked list/overflow chain**.
3. **Multiple hashing:** apply a **second hash function**.

**Worked example (chaining), M = 7, h(K) = K mod 7, insert 23, 14, 31, 42, 9, 17:**
| K | K mod 7 | Bucket |
|---|---|---|
| 23 | 2 | 2 |
| 14 | 0 | 0 |
| 31 | 3 | 3 |
| 42 | 0 | 0 (collision with 14 → chain) |
| 9 | 2 | 2 (collision with 23 → chain) |
| 17 | 3 | 3 (collision with 31 → chain) |

Final: B0: 14 → 42 | B1: – | B2: 23 → 9 | B3: 31 → 17 | B4–B6: –.

**Linear probing** result (same keys): 23→2, 14→0, 31→3, 42→0 taken → try 1 → **slot 1**, 9→2 taken →3 taken →4 → **slot 4**, 17→3 taken →4 taken →5 → **slot 5**. Table: [14, 42, 23, 31, 9, 17, –].

### Dynamic hashing (file grows/shrinks)
- **Extendible hashing:** a **directory** of 2^d pointers indexed by first **d bits** of hash value (global depth); each bucket has a **local depth**; on overflow bucket **splits** and directory may **double**. No overflow chains; 2 disk accesses.
- **Linear hashing:** grows one bucket at a time in round-robin (**split pointer**), no directory.

### How hashing improves database efficiency (asked 2081)
- **Direct computation of address** → **O(1)** ≈ **1 disk access** for equality search (vs. log n for index / n for heap).
- **No index structure** to traverse/maintain → less storage & I/O.
- **Fast insertion and deletion**.
- Supports **dynamic file growth** (extendible/linear).
- Used in **hash join**, **hash indexes**, partitioning in **distributed/NoSQL** (sharding) systems.
- ❌ Not good for **range queries** or ordered access.

> 🔥 **IMPORTANT:** Write both **why important** (speed O(1), direct access) AND **limitation** (collisions, range queries).

---

## 1.13 Indexing ⭐⭐⭐
**Asked in:** 2079 (Q4)

**Simple idea:** An **index** is like the **index at the back of a book** — find the page without reading the entire book.

**Definition:** An **index** is an **auxiliary file/structure** with **(search-key value, pointer)** entries that speeds up **retrieval** of records on the **indexing field**, without scanning the whole data file.

**Why important:** faster **search** (log n vs n); speeds up **range queries/sorting/joins**; **reduces disk I/O**; supports **ordered access**. Cost: extra **storage**, **slower insert/update/delete** (index must be maintained).

### Types
| Type | Indexing field | Entries |
|---|---|---|
| **Primary index** | **Ordering key** field of ordered file | **Sparse** — one entry per **block** (anchor record) |
| **Clustering index** | Ordering **non-key** field | One entry per **distinct value** |
| **Secondary index** | **Non-ordering** field (key or non-key) | **Dense** — one entry per record (or value) |
| **Dense** vs **Sparse** | Dense: entry for **every** record; Sparse: entries for **some** (per block) | |

### Multilevel index (asked 2079)
**Problem:** a single-level index can itself be large (many blocks) → binary search over it still costs log₂ b₁.
**Idea:** treat the first-level index as an **ordered file** and **build another (sparse) index on it**; repeat until the top level fits in **one block**. Search cost = **number of levels t + 1** block accesses.

```mermaid
flowchart TD
    T["Top (2nd) level index<br/>1 block"] --> F1["First-level index block 1"]
    T --> F2["First-level index block 2"]
    T --> F3["First-level index block 3"]
    F1 --> D1[("Data block")]
    F1 --> D2[("Data block")]
    F2 --> D3[("Data block")]
    F3 --> D4[("Data block")]
```
**fan-out (fo)** = entries per index block (= bfri). Number of levels **t = ⌈log_fo (b₁)⌉ + ...**

**Worked numeric example.** r = 30,000 records, block size B = 1024 B, record size R = 100 B, index entry = 15 B (key 9 + pointer 6), primary index.
1. bfr = ⌊1024/100⌋ = **10** → data blocks b = ⌈30,000/10⌉ = **3000**
2. bfri = ⌊1024/15⌋ = **68** (fan-out)
3. 1st-level (sparse: 1 entry/block): entries = 3000 → blocks = ⌈3000/68⌉ = **45**
4. 2nd level: entries = 45 → blocks = ⌈45/68⌉ = **1** → stop. **t = 2 levels**
- **Without index (binary search on data):** ⌈log₂ 3000⌉ = **12** block accesses
- **Single-level index (binary search on index):** ⌈log₂ 45⌉ + 1 = 6 + 1 = **7**
- **Multilevel index:** t + 1 = 2 + 1 = **3** accesses  ✔

**B-tree & B⁺-tree (practical multilevel indexes):** balanced, self-adjusting trees (nodes ≥ half full); **B⁺-tree**: data pointers **only in leaves**; leaves **linked** (fast range scan); internal nodes hold only keys → higher fan-out → shallower tree. Most DBMS indexes are B⁺-trees.

| B-tree | B⁺-tree |
|---|---|
| Keys + data pointers in all nodes | Data pointers **only in leaves** |
| No leaf linking | **Leaves linked** (range queries) |
| Lower fan-out | Higher fan-out |

---

## Common mistakes & memory aids (Unit 1)
- ⚠️ Writing "disjoint = total". They are **different** axes: d/o is *overlap*, total/partial is *completeness*.
- ⚠️ Using 8B for overlapping/partial specializations.
- ⚠️ Forgetting FK = PK in subclass tables in 8A.
- 💡 **"d/o = Duplication; total/partial = Totality."** *Disjoint/Overlap* asks **how many** subclasses; *Total/Partial* asks **whether at least one**.
- 💡 **Spec = Split (top-down); Gen = Gather (bottom-up).**
- 💡 **Mapping memory:** *8A All cases; 8B Both total&disjoint; 8C single table, one type attribute; 8D single table, Digital flags (overlap).*
