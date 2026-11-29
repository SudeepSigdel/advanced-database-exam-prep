# Model Answers — Unit 1: EER, Relational Model, Files ⭐⭐⭐

---

## A1.1 [5] Discuss the two main types of constraints on specialization and generalization. / Explain different constraints. / Distinguish disjointness and overlap. 
**Asked: 2082 Q7 & Q9, 2081 Q4**

**Intro:** When a superclass is specialized (or subclasses generalized), **constraints** control **which entities may belong to which subclasses**. Two main constraints:

**1. Disjointness constraint** — can an entity be in more than one subclass?
- **Disjoint (d):** entity in **at most one** subclass. *EMPLOYEE → SECRETARY / ENGINEER / TECHNICIAN.*
- **Overlapping (o):** entity may be in **several** subclasses. *PERSON → STUDENT, EMPLOYEE (a person can be both).*

**2. Completeness (participation) constraint** — must each superclass entity be in a subclass?
- **Total (double line):** every superclass entity **must** be in **≥ 1** subclass. *VEHICLE → CAR/TRUCK.*
- **Partial (single line):** entity **may belong to none**. *EMPLOYEE → …(some are neither).*

→ **Four combinations:** disjoint-total, disjoint-partial, overlap-total, overlap-partial.

```mermaid
flowchart TD
    EMP["EMPLOYEE"] --- D(("d"))
    D --> SEC["SECRETARY"]
    D --> ENG["ENGINEER"]
    D --> TEC["TECHNICIAN"]
```
*(single line to circle = partial; draw double line for total.)*

**Also (membership constraints):** **predicate-defined** (`Job_type='Secretary'`), **attribute-defined**, **user-defined**.

**Distinguish disjoint vs overlap:**
| Basis | Disjoint | Overlap |
|---|---|---|
| Symbol | d | o |
| Entity may belong to | **≤ 1 subclass** | **≥ 1 subclasses** |
| Subclass sets | Mutually exclusive | Intersect |
| Example | Secretary / Engineer | Student & Employee |

> *Full marks:* both constraints defined with symbols, examples, combination table, diagram.

---

## A1.2 [10] Explain different features of enhanced ER (EER) model. Compare specialization with generalization. 
**Asked: 2080 Q1**

**Intro:** EER = ER + **semantic modelling concepts** for complex applications.

**Features:** 
1. **Subclass & superclass** (is-a, **supertype/subtype**).
2. **Inheritance** — attributes & relationships.
3. **Specialization** (top-down). 4. **Generalization** (bottom-up).
5. **Constraints** — disjoint/overlap, total/partial; predicate/attribute/user-defined.
6. **Hierarchies and lattices** (single vs multiple inheritance, shared subclass).
7. **Union types / categories**.
8. **Aggregation** (relationship as entity).

**Diagram:** EMPLOYEE → d → SECRETARY/TECHNICIAN/ENGINEER (see A1.1).

**Compare specialization vs generalization:** *table from notes §1.4* (top-down vs bottom-up; splits vs merges; differences vs similarities; examples EMPLOYEE→ENGINEER; CAR+TRUCK→VEHICLE).

**Conclusion:** EER provides richer modelling, enabling accurate representation of real-world hierarchies.

---

## A1.3 [5] Discuss super type and sub type with an example. 
**Asked: 2082 Q8**

- **Supertype (superclass):** generic entity type holding **common attributes** (PERSON: Id, Name, DOB).
- **Subtype (subclass):** specific subgrouping with **its own attributes**, an **is-a** member of the supertype (STUDENT: Major, GPA; TEACHER: Salary).
- **Inheritance:** subtype inherits all attributes & relationships of supertype.
- Subtype entity **is the same real-world entity** as in the supertype.

```mermaid
flowchart TD
    P["PERSON (supertype)<br/>Id, Name, DOB"] --- O(("o"))
    O --> S["STUDENT (subtype)<br/>Major, GPA"]
    O --> T["TEACHER (subtype)<br/>Salary, Dept"]
```
**Example:** A person with Id=7 who is a STUDENT has Id, Name, DOB (inherited) + Major, GPA (local). **Constraints** (d/o, total/partial) apply. **Mapped:** PERSON(Id,…), STUDENT(Id FK,…), TEACHER(Id FK,…).

---

## A1.4 [5] Explain aggregation with a suitable example. 
**Asked: 2080 Q5, 2079 Q5**

**Definition:** **Aggregation** is an abstraction where a **relationship (with its participating entities) is treated as a higher-level entity** so it can participate in another relationship; models **"part-of / has-a"**.

**Why needed:** basic ER cannot connect a **relationship** to an entity.

**Example:** EMPLOYEE **works_on** PROJECT; a MANAGER **monitors** every (employee, project) assignment.
```mermaid
flowchart LR
    subgraph AGG["Aggregation (box)"]
    E["EMPLOYEE"] --- W{"works_on"} --- P["PROJECT"]
    end
    AGG --- M{"monitors"} --- MG["MANAGER"]
```
**Relational schema:** WORKS_ON(Emp_id, Proj_id); MONITORS(Emp_id, Proj_id, Mgr_id) with FK(Emp_id,Proj_id) → WORKS_ON, FK(Mgr_id) → MANAGER.
**Aggregation vs generalization:** has-a vs is-a.

---

## A1.5 [5] How do you map EER to relation? Illustrate with an example. 
**Asked: 2082 Q11**

**Step 1 – ER constructs:** strong entity → relation; weak entity → relation + owner FK; 1:1 → FK; 1:N → FK on N side; M:N → new relation; multivalued attribute → new relation; n-ary → new relation.
**Step 2 – EER (specialization/generalization):** options **8A** (superclass + subclass tables; PK(sub)=k=FK; all cases), **8B** (subclass tables only; total+disjoint), **8C** (one table + type attribute; disjoint), **8D** (one table + boolean flags; overlap). **Union type:** surrogate key table.

**Example:** EMPLOYEE(Ssn, Name, Address) specialized into SECRETARY(Typing_speed), ENGINEER(Eng_type); **disjoint, partial**.
- **8A:** `EMPLOYEE(Ssn PK, Name, Address)`, `SECRETARY(Ssn PK/FK, Typing_speed)`, `ENGINEER(Ssn PK/FK, Eng_type)`
- **8C:** `EMPLOYEE(Ssn PK, Name, Address, Job_type, Typing_speed, Eng_type)` (NULLs for non-applicable)
- 8B not ok (partial: other employees would be lost).

---

## A1.6 [10] Design an EER model for a library management system with generalization and specialization hierarchies, disjoint & overlapping constraints, total participation. Convert to relational model. 
**Asked: 2079 Q1**

Follow the **complete worked answer in notes §1.9 (Library Management EER)**: entities MEMBER (d, partial → STUDENT/FACULTY), ITEM (o, total → BOOK/JOURNAL/DVD), AUTHOR, PUBLISHER, relationships BORROWS (M:N), WRITES (M:N), PUBLISHES (1:N).
**Exam steps:** (1) State assumptions (2) Draw EER (double line for total, d/o circles) (3) Show relational tables with PK/FK (4) Mention mapping option used (8A) and why.

```mermaid
flowchart TD
    M["MEMBER"] --- D(("d")) --> ST["STUDENT"]
    D --> FA["FACULTY"]
    I["ITEM"] === O(("o")) --> B["BOOK"]
    O --> J["JOURNAL"]
    O --> DV["DVD"]
    M --- BR{"BORROWS"} --- I
    PU["PUBLISHER"] --- PB{"publishes"} --- I
```
**Relations:** MEMBER, STUDENT, FACULTY, ITEM, BOOK, JOURNAL, DVD, AUTHOR, WRITES, BORROWS, PUBLISHER (as in notes).

---

## A1.7 [5] Why is hashing important to store data in databases? What is primary file organization? / What is hashing? How does hashing improve efficiency? 
**Asked: 2081 Q5, 2080 Q4**

**Hashing:** technique computing the **address (bucket)** of a record from its **hash key** with function **h(K)** (e.g., K mod M).
**Importance / improves efficiency:** **direct access** (~1 disk access, O(1)) for equality search; no index to traverse; **fast insert/delete**; handles growth (extendible/linear); used in hash joins, sharding. **Limitation:** collisions; poor for range/ordered queries.
**Collision resolution:** open addressing, chaining, multiple hashing.
**Example (M=7):** keys 23,14,31,42,9,17 → buckets 2,0,3,0,2,3 → chains B0:14→42, B2:23→9, B3:31→17.

**Primary file organization:** the way **records are physically placed in file blocks on disk** — **heap (unordered), sorted (sequential), hashed** (also clustered/B-tree). Determines the primary access path (heap: linear; sorted: binary search; hashed: direct address).

---

## A1.8 [5] Why is indexing important? What is a multilevel index? 
**Asked: 2079 Q4**

**Indexing:** auxiliary structure of (key, pointer) entries giving **fast access** without scanning the file (like a book index).
**Importance:** **fewer disk accesses** (log n vs n), speeds up **search, range, sort, joins**, supports ordered access. (Cost: extra space, slower updates.)
**Types:** primary (sparse), clustering, secondary (dense).

**Multilevel index:** an index built **on the index** itself (each level sparse) until the top fits in **one block**; **search cost = t + 1** block accesses (t = levels). Basis of **B-tree / B⁺-tree**.
**Example:** 3000 data blocks, fan-out 68 → level 1: 45 blocks; level 2: 1 block → t = 2 → **3 accesses** vs 12 for binary search on data file.

```mermaid
flowchart TD
    T["Top index (1 block)"] --> L1["Level-1 blocks (45)"] --> D[("Data blocks (3000)")]
```

---

## A1.9 [5] *(PREDICTED)* Union types (categories) / SQL advanced features 
- **Union type:** subclass of **union of superclasses of different entity types** (OWNER ⊂ PERSON ∪ COMPANY ∪ BANK); member in **one** superclass; vs shared subclass (**all**). Mapping: surrogate key table. Draw the U-circle diagram (notes §1.6).
- **SQL advanced features:** views, assertions/CHECK, triggers, stored procedures/functions, cursors, embedded/dynamic SQL, outer joins, recursive queries, window functions, transactions, GRANT/REVOKE, object-relational extensions — each with one-line SQL example (notes §1.10).
