**Unit map:** ER (the base) → EER (adds *is-a*, categories, aggregation) → map it to tables → SQL → how tables are stored on disk (files, hashing, indexing).

```mermaid
flowchart LR
  A["ER model"] --> B["EER model"] --> C["Relational tables"] --> D["SQL"] --> E["Files, hashing, indexes"]
```

## ER model revised | basic

> [!PLAIN] Before building a database, draw it: which things exist, what we know about them, and how they connect.

> [!KEY]
> An ER model is a picture of data: **entities** (things), **attributes** (their properties) and **relationships** (links between things).

> [!WHY]
> Nobody builds a house without a plan, and nobody should build a database without one. The ER model is that plan. You look at the real situation (a college, say), list the **things** you must remember (student, course), the **facts** about each (name, roll number) and the **links** between them (a student enrolls in a course). A person who knows no SQL can check the drawing before any table is made.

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

> [!POINTS]
> - **Entity:** a real thing or concept that we store data about, such as the student Ram. An **entity type** is the whole group, STUDENT.
> - **Attribute:** a property that describes an entity, such as Name or Age.
> - **Key attribute:** an attribute whose value is different for every entity, so it identifies one exactly. *Example:* Roll_no.
> - **Composite attribute:** can be divided into smaller parts. *Example:* Name into First and Last.
> - **Multivalued attribute:** can hold several values for one entity. *Example:* phone numbers.
> - **Derived attribute:** calculated from another, so it need not be stored. *Example:* Age from date of birth.
> - **Relationship:** an association between entities. *Example:* a student ENROLLS in a course.
> - **Cardinality ratio:** how many entities can be linked on each side: 1:1, 1:N or M:N.
> - **Participation:** *total* means every entity must take part in the relationship; *partial* means some may not.
> - **Weak entity:** has no full key of its own and is identified through its owner. *Example:* a DEPENDENT (child) of an EMPLOYEE.

## EER model and its features | must | 2080, 2079

> [!PLAIN] ER could not say “a secretary is a kind of employee”. EER adds that, and a few related tools.

> [!KEY]
> ==EER = ER + subclasses/superclasses, inheritance, specialization/generalization with constraints, union types and aggregation.==

> [!WHY]
> Suppose a company has employees, and some are engineers, some secretaries. In plain ER you must either put every possible attribute in EMPLOYEE (most of them empty) or make separate entities and repeat name and address in each. Both are poor. The **Enhanced ER** model lets you say "an engineer **is a kind of** employee", so common facts are written once. It keeps everything in ER and adds the features below.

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

> [!POINTS]
> - **Superclass and subclass:** the superclass is the general group (EMPLOYEE) and a subclass is a special group inside it (ENGINEER).
> - **Inheritance:** a subclass automatically has all attributes and relationships of its superclass, so they are not repeated.
> - **Specialization:** dividing a general class into subclasses according to their differences (top-down).
> - **Generalization:** joining several classes into one general class according to what they share (bottom-up).
> - **Constraints:** rules about membership. *Disjoint/overlapping* says whether an entity can be in many subclasses; *total/partial* says whether it must be in one.
> - **Hierarchy and lattice:** in a hierarchy each subclass has one parent; in a lattice a subclass may have several.
> - **Union type (category):** one subclass whose members come from different kinds of superclass. *Example:* OWNER may be a person or a bank.
> - **Aggregation:** treating a relationship together with its entities as one unit, so that something else can be related to it.

## Superclass, subclass and inheritance | must | 2082

> [!PLAIN] A general group and a special group inside it. The special one gets everything the general one has, plus extras.

> [!KEY]
> A **subclass** is a meaningful sub-group of a **superclass**. Every subclass member ==IS-A== member of the superclass and **inherits** all its attributes and relationships.

> [!WHY]
> Every secretary is an employee, but not every employee is a secretary. So SECRETARY is a smaller group **inside** EMPLOYEE. We make a subclass for two reasons: the group has **extra attributes** (typing speed has no meaning for an engineer), or it takes part in **its own relationships** (only managers manage a project). Remember that Sita the secretary and Sita the employee are one person, described at two levels.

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

> [!POINTS]
> - **Superclass:** the general entity type that holds the common attributes and relationships.
> - **Subclass:** a meaningful subgroup of the superclass, with its own additional (local) attributes or relationships.
> - **IS-A relationship:** the link between them. Each member of the subclass *is a* member of the superclass.
> - **Attribute inheritance:** the subclass gets all attributes of the superclass. SECRETARY has Ssn, Name and Address without their being drawn again.
> - **Relationship inheritance:** if EMPLOYEE works for DEPARTMENT, then SECRETARY does too.
> - **Membership rule:** an entity cannot exist only in a subclass; it must also be in the superclass.
> - **Shared subclass:** a subclass with more than one superclass. It inherits from all of them (*multiple inheritance*).

## Specialization vs generalization | must | 2080

> [!PLAIN] The same family tree built two ways: split one big group, or join small groups into a big one.

> [!KEY]
> ==Specialization splits (top-down); generalization gathers (bottom-up).== The final diagram can be identical; only the design direction differs.

> [!WHY]
> Imagine sorting a box of clothes. If you start with "clothes" and divide them into shirts and trousers, you are **specializing**. If you start with shirts and trousers, notice that both have a size and a colour, and call them all "clothes", you are **generalizing**. The final diagram may look the same. What differs is where the designer started and what they were looking for.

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

> [!POINTS]
> - **Specialization, definition:** the process of defining a set of subclasses of one entity type, based on some distinguishing feature. *Example:* EMPLOYEE split by job type into SECRETARY and ENGINEER.
> - **Why specialize:** to give attributes only to the entities that need them, which avoids many empty (NULL) values.
> - **Generalization, definition:** the process of finding the common features of several entity types and forming one superclass from them. *Example:* CAR and TRUCK both have a price and a licence number, so they form VEHICLE.
> - **Why generalize:** to remove repetition, because shared attributes are stored once.
> - **Direction:** specialization is *top-down* (general to specific); generalization is *bottom-up* (specific to general).
> - **Several specializations:** the same superclass can be split in more than one way, such as EMPLOYEE by job type and also by salary method.

## Constraints on specialization and generalization | must | 2082, 2081

> [!PLAIN] Two yes/no questions: can someone be in two subgroups at once, and must everyone be in one?

> [!KEY]
> Two main constraints: ==Disjointness== (can one entity be in **several** subclasses?) and ==Completeness== (must it be in **at least one**?).

> [!WHY]
> After drawing subclasses, two questions remain, and the diagram must answer them. Can Ram be **both** a secretary and an engineer? That is *disjointness*. Can Ram be **neither**? That is *completeness*. The answers are business rules that the database will enforce, so a wrong choice either blocks valid data or allows wrong data.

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

> [!POINTS]
> - **Disjointness constraint:** states whether an entity may belong to more than one subclass of the specialization.
> - **Disjoint (d):** at most one subclass. *Example:* a vehicle is a car or a truck, never both.
> - **Overlapping (o):** may be in several at once. *Example:* a person who is a student and also an employee of the college.
> - **Completeness constraint:** states whether every superclass entity must belong to some subclass.
> - **Total (double line):** everyone must be in at least one subclass.
> - **Partial (single line):** some may be in none.
> - **Predicate-defined subclass:** a condition decides membership automatically, such as Job_type = 'Secretary'.
> - **Attribute-defined specialization:** all the subclasses are decided by the value of one attribute.
> - **User-defined subclass:** no condition exists; a person decides for each entity.
> - **Why the insert and delete rules follow:** a subclass member *is* a superclass member, so deleting the employee must also remove the engineer record.

## Union types (categories) | basic

> [!PLAIN] One role that can be filled by very different things: an owner may be a person, a bank or a company.

> [!KEY]
> A **category** is a subclass of the ==UNION of superclasses of different entity types==. Each member comes from **exactly one** of them.

> [!WHY]
> A vehicle needs an owner. The owner might be a person, a bank or a company. These are quite different things with different keys (citizenship number, bank code, registration number), so no ordinary superclass fits them. A **union type** collects them into one role, OWNER, so that the vehicle needs only one relationship, "owned by".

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

> [!POINTS]
> - **Union type (category):** a subclass that represents a collection of entities from two or more different superclasses.
> - **One source only:** each member belongs to exactly one of the superclasses; an owner is a person OR a bank, not both.
> - **Selective inheritance:** a member inherits the attributes of only its own superclass. An owner who is a person has a name and date of birth, not a bank code.
> - **Total category:** every entity of all the superclasses must be in it. **Partial category:** only some are. *Example:* not every person owns a vehicle.
> - **Symbol:** a circle containing **U**.
> - **Difference from a shared subclass:** a shared subclass member must be in *all* its superclasses (intersection), while a category member is in *one* (union).
> - **Surrogate key:** an artificial key such as Owner_id, needed in the table because the superclasses have different keys.

## Aggregation | must | 2080, 2079

> [!PLAIN] Wrap a relationship in a box and treat the box as a single thing, so something else can relate to it.

> [!KEY]
> ==Aggregation treats a relationship, with its participating entities, as one higher-level entity== so it can take part in another relationship.

> [!WHY]
> Hari works on Project X. That fact, "Hari works on X", is a relationship. Now a manager supervises **that assignment**, not Hari everywhere and not all of Project X. In ER, a relationship can join only entities, so a line from MANAGER to the WORKS_ON diamond is not allowed. Aggregation solves this by drawing a box around the whole fact and treating it as an entity.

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

> [!POINTS]
> - **Aggregation, definition:** an abstraction in which a relationship and its participating entities are treated as one higher-level entity.
> - **Purpose:** to show a relationship between a relationship and an entity, which plain ER cannot express.
> - **How to draw it:** put a rectangle around the first relationship and its entities, then connect the second relationship to the edge of that rectangle.
> - **Order of facts:** the inner relationship can exist alone. An assignment may exist before any manager monitors it.
> - **Mapping to tables:** the inner relationship becomes a table, and the outer relationship's table uses its key as a foreign key.
> - **Benefit:** it avoids repeating the same employee-project pair in two unrelated relationships.
> - **Other meaning:** aggregation also names a *part-of* link, in which a whole is built from parts, as a car from engine and wheels.

## Relational model revised | basic

> [!PLAIN] Everything is a table. Keys say which row is which and how tables point to each other.

> [!KEY]
> Data is stored in **relations (tables)**; rows are **tuples**, columns are **attributes**.

> [!WHY]
> E. F. Codd proposed the relational model in 1970 with one simple idea: store everything in **tables**, and link tables by **matching values** instead of physical pointers. If the STUDENT table has Dno = 5, you find the department by looking for 5 in the DEPARTMENT table. Because the user only thinks about tables, the system is free to change how data is kept on disk.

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

> [!POINTS]
> - **Relation:** a table with a name, columns and rows. No two rows are identical, and row order has no meaning.
> - **Tuple:** one row; the facts about one entity.
> - **Attribute and domain:** a column, and the set of values allowed in it. *Example:* marks from 0 to 100.
> - **Degree and cardinality:** the number of columns, and the number of rows.
> - **Superkey:** any set of columns that identifies a row, even with unnecessary extra columns.
> - **Candidate key:** a superkey from which nothing can be removed (*minimal*).
> - **Primary key:** the candidate key chosen to identify rows.
> - **Foreign key:** a column that refers to the primary key of another table (or the same one), and so connects them.
> - **Entity integrity:** a primary key cannot be NULL, because an unidentified row could not be found.
> - **Referential integrity:** a foreign key must match an existing row or be NULL. It prevents a student from belonging to a department that does not exist.
> - **Relational algebra:** a set of operations (select, project, join and others) that take tables and give a new table. Queries are translated into it.

## Mapping ER and EER to relations | must | 2082, 2079

> [!PLAIN] The recipe for turning a diagram into actual tables.

> [!KEY]
> ER part: **7 steps**. EER part: ==options 8A, 8B, 8C, 8D== for specialization and **step 9** for union types.

> [!WHY]
> A diagram cannot store data; a DBMS needs tables. Mapping is the fixed recipe that turns one into the other. The reasoning behind each step is simple: a single value fits in a **column**, a link to **one** thing fits in a **foreign key**, and a link to **many** things needs a **new table**, because one cell cannot hold many values.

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

> [!POINTS]
> - **Strong entity → table:** each simple attribute is a column. For a composite attribute only its parts are stored.
> - **Weak entity → table with the owner's key:** a weak entity cannot be identified alone, so its key is owner key + partial key.
> - **1:1 → foreign key on one side:** choose the side with total participation, because then the column is never empty.
> - **1:N → foreign key on the N side:** each employee has one department, so the department number fits in the employee row.
> - **M:N → new table:** a student has many courses and a course has many students, so each pair becomes a row in a third table.
> - **Multivalued attribute → new table:** one row for each value, such as one row per phone number.
> - **n-ary relationship → new table:** holds a foreign key for every participant.
> - **Option 8A (superclass and subclass tables):** common data is in one table and special data in others. Always correct, but reading everything needs a join.
> - **Option 8B (subclass tables only):** no join, but it works only when every entity is in some subclass (total).
> - **Option 8C (one table with a type column):** one type value per row, so only for disjoint subclasses. Unused columns are NULL.
> - **Option 8D (one table with a flag per subclass):** several flags can be true, so it handles overlapping.
> - **Union type → table with a surrogate key:** one common Owner_id replaces the different keys.

## SQL and advanced features | basic

> [!PLAIN] The language used to create tables and ask them questions, plus extras that let the database do more work.

> [!KEY]
> SQL has DDL (define), DML (query and change), DCL (grant) and TCL (commit), plus advanced features such as views, triggers and recursion.

> [!WHY]
> SQL is **declarative**: you say what you want, and the DBMS decides how to get it. Basic SQL creates tables and reads or changes rows. The advanced features exist because applications kept repeating the same work: the same long query (so views), the same checking (so constraints and triggers), the same steps (so procedures). Moving this into the database means that every application follows the same rules.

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

> [!POINTS]
> - **DDL (data definition):** creates or changes the structure: CREATE, ALTER, DROP.
> - **DML (data manipulation):** works on the rows: SELECT, INSERT, UPDATE, DELETE.
> - **DCL (data control):** gives or removes permission: GRANT, REVOKE.
> - **TCL (transaction control):** COMMIT makes changes permanent; ROLLBACK cancels them.
> - **View:** a saved query that is used like a table. It stores no rows itself, simplifies long queries and hides private columns.
> - **CHECK and assertion:** CHECK is a rule on a table's own values. An assertion is a rule over several tables, though few systems support it.
> - **Trigger:** code that runs automatically when a row is inserted, updated or deleted.
> - **Stored procedure and function:** named code kept in the database. A function returns a value; a procedure performs steps.
> - **Outer join:** keeps rows that have no match, and fills the missing side with NULL.
> - **Recursive query:** repeats itself to follow a chain, such as employee → manager → manager's manager.
> - **Window function:** calculates over related rows without merging them, such as a rank beside each employee.
> - **Embedded and dynamic SQL:** SQL inside a program. *Dynamic* means the query text is built while the program runs.

## File structures: primary file organization | imp | 2080

> [!PLAIN] How rows are arranged on disk, like books piled anyhow, sorted on a shelf, or in numbered lockers.

> [!KEY]
> ==Primary file organization decides how records are physically placed in disk blocks==, and so how they can be found.

> [!WHY]
> A disk is much slower than memory, and it is read one **block** at a time, not one row at a time. So the speed of a query depends mostly on **how many blocks must be read**. File organization decides this. Compare storing books: thrown in a pile (heap), arranged by title (sorted), or placed in a locker whose number is calculated from the title (hashed).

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

> [!POINTS]
> - **Block (page):** the smallest amount that is moved between disk and memory in one read.
> - **Blocking factor (bfr):** how many records fit in one block.
> - **Heap file:** a new record goes at the end. Inserting is very fast, but a search must read block after block, on average half the file.
> - **Sorted file:** records are kept in order of one field. Binary search halves the remaining blocks each time, and ranges are easy. Inserting is slow, because room must be made in the middle.
> - **Hashed file:** a function applied to the key gives the block address, so one record is found in about one access. It cannot help with ranges, because neighbouring keys go to unrelated blocks.
> - **B-tree file:** records are kept in a balanced tree. Both single searches and ranges are good, but the tree must be maintained.
> - **Primary and secondary organization:** *primary* decides where the records physically are, so a file has only one. *Secondary* is an additional index, and there can be many.

## Hashing | must | 2081, 2080

> [!PLAIN] Work out where a record is from its key with a sum, instead of looking for it.

> [!KEY]
> ==Hashing computes the block address directly from the key==, so an equality search needs about **one disk access**.

> [!WHY]
> At a cloakroom, the attendant does not search every coat. Your ticket number leads straight to the hook. Hashing does the same: it **calculates** the place from the key. If h(K) = K mod 7, the record with key 23 is in bucket 2, because 23 divided by 7 leaves 2.
>
> The difficulty is that different keys can give the same number (9 also leaves 2). This is a **collision**, and most of the topic is about handling it, and about what to do when the file grows.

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

> [!POINTS]
> - **Hash function:** a calculation that converts a key into a bucket number. A good one is quick and spreads keys evenly.
> - **Bucket:** a place holding one or more records, usually one disk block or a few.
> - **Collision:** two different keys get the same bucket. With space left in the bucket this is harmless; when it is full there is *overflow*.
> - **Open addressing:** look at the following positions until an empty one is found.
> - **Chaining:** keep the extra records in an overflow area and link them to the bucket.
> - **Multiple hashing:** use a second function if the first gives a full place.
> - **Static hashing:** the number of buckets never changes. If the file grows, chains become long and slow; if it shrinks, space is wasted.
> - **Extendible hashing:** a **directory** of pointers uses the first d bits of the hash value. When a bucket is full only that bucket splits, and the directory doubles if necessary. (d is the *global depth*; the bits a bucket really uses are its *local depth*.)
> - **Linear hashing:** needs no directory. Buckets are split one after another in a fixed order, so the file grows gradually.

## Indexing | must | 2079

> [!PLAIN] A short sorted list that says where each record is, like the index of a book.

> [!KEY]
> An index is a small ordered file of ==(key value, pointer)== entries, like the index at the back of a book.

> [!WHY]
> To find "hashing" in a textbook you do not read every page. You open the index at the back, find the word in alphabetical order, and go to the page number. A database index is the same: a small sorted file of (value, pointer). Being small, it is read in a few block accesses, and the pointer then leads to the right data block. The price is that each insert or delete must also update the index.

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

> [!POINTS]
> - **Primary index:** built on the key by which the file is physically sorted. One entry for each data block is enough, since the order tells you which block to open.
> - **Clustering index:** the file is sorted on a field that is not unique, such as department number. There is one entry per distinct value, pointing to the first block with it.
> - **Secondary index:** built on a field by which the file is not sorted. It gives another way to search, and needs an entry for every record because matching rows are scattered.
> - **Dense index:** has an entry for every record (or every search value). Bigger, but it can tell you directly whether a value exists.
> - **Sparse index:** has entries for only some records. Smaller, but it needs a sorted file.
> - **Why only one primary or clustering index:** a file can be physically sorted in only one way.
> - **Advantage:** far fewer disk reads for searching, sorting and joining.
> - **Disadvantage:** extra space, and slower INSERT, UPDATE and DELETE.

## Multilevel index, B-tree and B+ tree | imp | 2079

> [!PLAIN] When the index gets big, make an index for the index.

> [!KEY]
> A multilevel index is ==an index on the index==, repeated until the top level fits in **one block**. Search cost = **t + 1** block accesses (t levels).

> [!WHY]
> If the index itself has thousands of blocks, searching it is slow too. So we index the index, and repeat until the top is one block. A country directory works this way: province, then district, then ward. A few steps reach any place.
>
> A fixed multilevel index is hard to update, however. **B-trees and B+ trees** are multilevel indexes that rearrange themselves on insert and delete and always stay balanced. Most databases use B+ trees.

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

> [!POINTS]
> - **Multilevel index:** an index built over another index, so each level is much smaller than the one below.
> - **Fan-out:** how many entries, and so how many children, fit in one index block. A higher fan-out means fewer levels.
> - **Balanced tree:** all leaves are at the same depth, so every search costs about the same.
> - **Node splitting:** when a full node gets a new key it divides in two, and one key moves up. This is how the tree grows.
> - **B-tree:** each key appears once, with its data pointer, in whichever node it lies. A search may finish early.
> - **B+ tree:** inner nodes hold only keys to guide the search; all data pointers are in the leaves.
> - **Why B+ trees are preferred:** inner nodes hold more keys, so the tree is shallower, and linked leaves let a range be read by moving sideways.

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
