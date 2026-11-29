# Unit 2 — Object and Object-Relational Databases (10 hrs) ⭐⭐⭐

> 🔥 **ODMG object model asked 3/4 years; object DB concepts 2/4; OODB vs ORDB 2/4.** Sections that appeared only in 2082: ODL notation, persistence.

---

## 2.1 Overview of Object Database Concepts ⭐⭐⭐
**Asked in:** 2081 (Q1, 10 marks), 2079 (Q2, 10 marks), 2080 (Q2)

**Simple idea:** Relational DBs store flat tables. Real-world applications (CAD, multimedia, GIS) need **complex objects** (a car with parts, each with parts). **Object databases** store data as **objects**, just like OOP languages (Java/C++), so no mismatch.

**Definition:** An **Object Database (ODB / OODBMS)** stores data as **objects** — each combining **state (attributes)** and **behaviour (methods)** — with **identity (OID)**, **classes, inheritance, encapsulation**, directly integrating with OO programming languages.

### Main concepts / features

| # | Concept | Explanation |
|---|---|---|
| 1 | **Object identity (OID)** | Every object has a **system-generated, unique, immutable** identifier **independent of its values**. Two objects with equal attribute values are still different objects (unlike primary key, which is value-based and can change). |
| 2 | **Object structure** | Object = **(OID, type constructor, state/value)**. State can be an atom, tuple, set, list... |
| 3 | **Type constructors** | Build **complex types**: **atom, struct (tuple), set, list, array, bag** (see §2.2). |
| 4 | **Encapsulation** | **Bundle data + operations**; hide internals; access only through **interface (methods)**. |
| 5 | **Class & instance** | **Class** = template (type + methods); objects = **instances**. |
| 6 | **Inheritance** | Subclass **inherits** attributes & methods from superclass; supports reuse; **multiple inheritance** (some systems). |
| 7 | **Polymorphism / operator overloading** | **Same operation name behaves differently** for different types (e.g., `area()` for Circle vs Rectangle). **Late (dynamic) binding.** |
| 8 | **Complex objects** | Objects containing other objects (nested/composite) — structured or unstructured (BLOB). |
| 9 | **Persistence** | Objects can **outlive** the program (persistent) vs **transient** (exist only during execution). |
| 10 | **Versioning / schema evolution** | Multiple versions of objects, class changes over time. |
| 11 | **Methods & behaviour** | Operations stored in DB, **executed on server**. |

```mermaid
flowchart TD
    OBJ["Object"] --> ID["OID (identity)"]
    OBJ --> ST["State: attributes / relationships"]
    OBJ --> BE["Behaviour: methods / operations"]
    ST --> TC["built with type constructors:<br/>atom, struct, set, list, array, bag"]
```

**Example (object):** `Employee` object: OID = #101; state = (name:"Ram", dob:"1990-1-1", dept: ref(#7), skills: set{"SQL","Java"}); methods = `age()`, `give_raise(x)`.

### Advantages / disadvantages
**Adv:** handles **complex data**, **no impedance mismatch**, reuse via inheritance, **fast navigation** by OID.
**Dis:** no universal standard (ODMG fading), steep learning curve, weaker ad-hoc query/optimization, less mature than RDBMS.

---

## 2.2 Type Constructors ⭐⭐⭐
**Asked in:** 2081 (Q1)

**Definition:** **Type constructors** (type generators) are **operators used to build complex object structures from simpler (atomic) types**. Constructors are applied **recursively** (nesting).

| Constructor | Meaning | Example |
|---|---|---|
| **Atom** | Basic built-in value: integer, real, string, char, boolean, date, enum | `age = 25` |
| **Struct (tuple / record)** | Fixed set of **named** components of (possibly different) types | `struct Name{string Fname; string Lname}` |
| **Set** | **Unordered**, **no duplicates** collection | `set<string> {"SQL","Java"}` |
| **Bag (multiset)** | Unordered, **duplicates allowed** | `bag<int> {5,5,7}` |
| **List** | **Ordered**, duplicates allowed | `list<string> ("a","b","a")` |
| **Array** | **Ordered, indexed**, fixed/variable size, indexed by position | `array<float>[10]` |

**Object definition with constructors (E&N):** object = **triple (i, c, v)** — *i* = OID, *c* = type constructor (atom, set, tuple, list, array, bag), *v* = value/state.
Example (EMPLOYEE):
```
o1 = (i1, atom, 'Research')
o3 = (i3, set, {i1, i2})                         -- set of OIDs
o4 = (i4, tuple, <Name: Ram, Dept: i7, Skills: i3>)
```
**Define in ODL/pseudo:**
```
define type Employee:
   tuple( Fname: string, Lname: string, Address: tuple(city:string, street:string),
          Salary: float, Skills: set(string), Projects: list(Project) );
```
> 🔥 In exam: list **6 constructors in a table with an example each** and mention they can be **nested** (a set of tuples of lists…).

---

## 2.3 Object Persistence, Naming and Reachability ⭐⭐
**Asked in:** 2082 (Q12)

- **Transient object:** exists **only while the program runs** (in memory).
- **Persistent object:** **stored permanently** in the database; survives program termination.

### How an object becomes persistent (ODMG)
**1. Persistence by naming:** the object is given a **unique persistent name** (**entry point / root object**) through a **naming mechanism** (`bind`/`set_object_name`). Programs look it up by name — usually used for **extents** (collections) and a **few** key objects.
```
d = new Department;            // transient
database.bind(d, "Research_Dept");   // now persistent, accessible by the name
```
**2. Persistence by reachability:** an object is persistent if it is **reachable (by a chain of references) from a persistent (named) object**. Like a **graph of objects** rooted at named roots; when a root is stored, **everything it references** is stored automatically.
```
Research_Dept.has_emps.add(e1)   // e1 now reachable from named object → persistent
```
```mermaid
flowchart LR
    N["Named root: Research_Dept<br/>(persistent by naming)"] --> E1["Employee e1<br/>(persistent by reachability)"]
    N --> E2["Employee e2<br/>(persistent by reachability)"]
    E1 --> A["Address a1<br/>(persistent)"]
    X["Object x<br/>(not reachable)"] -. transient .-> NONE[" "]
```
- Objects **not reachable** from any named object → **transient** (garbage collected).
- ODMG also: explicit persistence in **C++ binding** via `new(db)` placement.

| Naming | Reachability |
|---|---|
| Explicit **name** assigned | **Implicit** by reference chain |
| Gives **entry points** to DB | Everything under a root persists |
| Few objects | Most objects |

---

## 2.4 Object Database Extensions to SQL (Object-Relational) ⭐⭐⭐
**Asked in:** 2080 (Q2: "What are different object database features included in SQL?"), 2079 (Q2: object relational model)

**Simple idea:** Don't throw away SQL. **Add object features to relational DBs** → **Object-Relational DBMS (ORDBMS)**. Standardized in **SQL:1999 / SQL:2003** (also called SQL/Object, SQL3).

### Object features included in SQL
1. **User-defined types (UDTs):** `CREATE TYPE ... AS (...)` — **structured (composite) types** with attributes and **methods**.
2. **Row types / typed tables:** table whose rows are objects of a UDT (`CREATE TABLE ... OF type`) → rows have **OIDs (REF)**.
3. **Reference types (REF):** **pointer/OID** to a row; dereference with `->`.
4. **Collection types:** **ARRAY**, **MULTISET** (also LIST/SET in some) — **nested relations**.
5. **Inheritance:** **UNDER** keyword for **type** and **table** inheritance (single inheritance; **substitutability**).
6. **Encapsulation & methods:** `CREATE METHOD`, functions; `INSTANTIATE`, `CONSTRUCTOR`.
7. **Polymorphism / overloading** of functions/methods.
8. **Large objects:** **BLOB, CLOB** for multimedia.
9. **Path expressions** using dot notation.

**Example (SQL:1999-style):**
```sql
CREATE TYPE AddressType AS (street VARCHAR(30), city VARCHAR(20), zip CHAR(5));

CREATE TYPE PersonType AS (name VARCHAR(30), dob DATE, address AddressType)
    NOT FINAL;                                   -- can be inherited

CREATE TYPE StudentType UNDER PersonType AS (major VARCHAR(20), grades INTEGER ARRAY[5]);

CREATE TABLE person OF PersonType (REF IS pid SYSTEM GENERATED);
CREATE TABLE student OF StudentType UNDER person;

-- Query using path expression
SELECT p.name, p.address.city FROM person p WHERE p.address.zip = '44600';
```
(Oracle: `CREATE TYPE ... AS OBJECT`, `VARRAY`, `NESTED TABLE`, `REF`.)

---

## 2.5 OODB vs ORDB (Compare) ⭐⭐⭐
**Asked in:** 2080 (Q2)

**Object-Relational Model (2079):** a hybrid that **extends the relational model** with **object-oriented features** (UDTs, inheritance, nested collections, REF, methods) while **keeping SQL & tables**.

| Basis | **OODB (Object-Oriented DB)** | **ORDB (Object-Relational DB)** |
|---|---|---|
| Basis | **Pure OO** model; DB built around **objects & classes** | **Relational** model **extended** with objects |
| Data stored as | **Objects** | **Tables (rows)** with object-like columns/types |
| Query language | **OQL**, ODL, language-integrated | **SQL (extended: SQL:1999/2003)** |
| Identity | **OID** for every object | Primary key (+ REF for typed rows) |
| Relationships | **References / pointers** | **Foreign keys** (+ REF) |
| Relation to programming languages | **Seamless** (C++, Java) → no impedance mismatch | Impedance mismatch partly remains |
| Inheritance | Full, incl. **multiple** (some) | Limited (single, UNDER) |
| Standard | **ODMG** (obsolete) | **SQL standard** |
| Performance | Fast **navigational** access | Good for **ad hoc** queries, mature optimizer |
| Maturity | Less mature, niche | Mature, widely used |
| Examples | **ObjectStore, db4o, Versant, GemStone** | **Oracle, PostgreSQL, IBM DB2, Informix** |
| Ideal for | CAD/CAM, engineering, GIS | Business apps needing some complexity |

> 💡 **Memory:** *OODB = "revolution" (new model). ORDB = "evolution" (extend old model).*

---

## 2.6 The ODMG Object Model ⭐⭐⭐
**Asked in:** 2081 (Q6), 2080 (Q6), 2079 (Q6), 2082 (Q10, Q12)

**Simple idea:** ODMG (Object Data Management Group) made a **standard** so object databases from different vendors look alike: a common **object model**, a **definition language (ODL)**, a **query language (OQL)**, and **language bindings** (C++, Java, Smalltalk).

**Definition:** The **ODMG object model** is the **data model** on which ODL and OQL are based; it provides the **standard model for object definition & manipulation** in an ODBMS and supports **portability** among vendors.

```mermaid
flowchart TD
    ODMG["ODMG 3.0 Standard"] --> OM["Object Model"]
    ODMG --> ODL["ODL: Object Definition Language"]
    ODMG --> OQL["OQL: Object Query Language"]
    ODMG --> LB["Language bindings:<br/>C++, Java, Smalltalk"]
```

### Key features of the ODMG object model
- **Objects & literals:** the basic building blocks.
  - **Object:** has **OID**; mutable; **state + behaviour**.
  - **Literal:** has **value only, no OID**; **immutable**.
- **Types:** **atomic** (long, short, float, double, boolean, char, string, enum), **collection** (set, bag, list, array, dictionary), **structured** (Date, Time, Timestamp, Interval, struct).
- **Object lifetime:** **transient** vs **persistent**.
- **Interfaces, classes, literals:** 
  - **Interface** = abstract behaviour only (**not instantiable**; operation signatures).
  - **Class** = state + behaviour (**instantiable**); `extends` (inherit **behaviour & state** — single) vs `:` (inherit **behaviour only** — interface, multiple).
- **Properties:** **attributes** (state) and **relationships** (binary, with **inverse** maintained by system); **operations** (methods with signatures, exceptions).
- **Extent:** the **set of all current instances** of a class (like a table); **key** declaration (unique).
- **Object factory** (`ObjectFactory`: `new()`), **Database** (`bind`, `lookup`), **Transactions**.
- **Built-in basic interfaces:** `Object` (copy, delete, same_as), `Collection` (cardinality, is_empty, contains_element, insert/remove, create_iterator), `Iterator`.
- **Collection types:** Set<t>, Bag<t>, List<t>, Array<t>, Dictionary<k,v>.

### Object Definition Language (ODL) ⭐⭐⭐ (asked 2080 Q6)
**Definition:** **ODL** is a **language to define object database schema (classes/interfaces)**, independent of programming language, designed to support the ODMG model. A schema in ODL can be **mapped** to C++/Java.

**ODL syntax (E&N example):**
```
class Employee
( extent all_employees
  key ssn )
{
    attribute string               name;
    attribute string               ssn;
    attribute date                 birthdate;
    attribute enum Gender{M,F}     sex;
    attribute short                age;
    attribute struct Address {string city, string street} address;
    attribute set<string>          skills;
    relationship Department        works_for inverse Department::has_emps;
    relationship set<Employee>     supervises inverse Employee::supervisor;
    relationship Employee          supervisor inverse Employee::supervises;
    short  age();
    void   give_raise(in float pct) raises (invalid_pct);
};

class Department
( extent all_departments key dname )
{
    attribute string dname;
    attribute short  dnumber;
    relationship set<Employee> has_emps inverse Employee::works_for;
};

class Manager extends Employee ( extent all_managers )
{
    attribute short bonus;
};
```
**Explain:** `extent` = set of all instances; `key` = unique attribute; `relationship ... inverse` = two-way link kept consistent automatically; `extends` = inheritance.

### Graphical notations for representing ODL schemas ⭐⭐ (asked 2082 Q10)
*(Based on Elmasri & Navathe — object DB conceptual design diagram; state your interpretation in exam.)*
- **Class / interface** → **rectangle** with the name (and optionally attributes listed).
- **Relationship** → **line** connecting the two classes, with **name on both ends** (relationship name and its **inverse**).
- **Cardinality at each end**: **single-valued (1) end = single arrow / plain line**; **collection-valued (many) end = double arrow ( » )**. So:
  - **1:1** – single arrows at both ends
  - **1:N** – single arrow at the "1" end side and double arrow at the "N" end side
  - **M:N** – double arrows at both ends
- **Inheritance (is-a / extends)** → line with **triangle (▷)** pointing to the **superclass**.
- **Attributes** → listed inside class box; **operations** with ( ).
- **Interface vs class**: interface usually shown with `«interface»` stereotype.

```mermaid
classDiagram
    class Employee {
        string name
        string ssn
        date birthdate
        set~string~ skills
        age()
        give_raise()
    }
    class Department {
        string dname
        short dnumber
    }
    class Manager {
        short bonus
    }
    Employee <|-- Manager : extends
    Employee "many" --> "1" Department : works_for
    Department "1" --> "many" Employee : has_emps
```
> 💡 In the exam, draw boxes with 2 relationship names (works_for / has_emps), **double arrow = many**, **triangle = inheritance**.

---

## 2.7 Object Query Language (OQL) ⭐⭐⭐
**Asked in:** 2079 (Q6 part)

**Definition:** **OQL** is the **query language of the ODMG standard**, with an **SQL-like (select-from-where)** syntax but working on **objects, collections & path expressions**. It is **declarative** and can return **collections of objects/literals/structs**.

**Features:** SELECT-FROM-WHERE · **path expressions** (dot notation to navigate relationships: `e.works_for.dname`) · **entry points = extents / named objects** · **iterator variables** (`e IN all_employees`) · **struct()** result · **collection operators** (group by, order by, aggregate) · **method calls** in queries · **named queries** (`define`) · **DISTINCT / bag / set / list** results.

**Examples**
```
-- Q1: Names of employees in the Research department
SELECT e.name
FROM   e IN all_employees
WHERE  e.works_for.dname = "Research";

-- Q2: Return structure: department name + names of its employees
SELECT struct(dept: d.dname, emps: (SELECT e.name FROM e IN d.has_emps))
FROM   d IN all_departments;

-- Q3: Named query (view)
DEFINE research_emps AS
   SELECT e FROM e IN all_employees WHERE e.works_for.dname = "Research";

-- Q4: Aggregate
SELECT d.dname, avg_salary: AVG(SELECT e.salary FROM e IN d.has_emps)
FROM d IN all_departments
GROUP BY d.dname;

-- Q5: Quantifiers
SELECT d.dname FROM d IN all_departments
WHERE FOR ALL e IN d.has_emps: e.salary > 20000;
```
**OQL vs SQL:** OQL = **objects + path expressions + methods + collections**; SQL = **tables/rows** + joins. OQL needs **no joins** for related objects (navigate via path).

---

## 2.8 Language Binding in the ODMG Standard ⭐
**Idea:** The ODMG defines **bindings** that let **programs in an OO language directly manipulate persistent database objects** (no embedding strings of SQL — avoids impedance mismatch).
- **C++ binding:** persistent-capable classes via `d_Object`; collections `d_Set<T>`, `d_Bag`, `d_List`, `d_Array`; references `d_Ref<T>`; **OML (Object Manipulation Language)** = C++ syntax; **ODL → C++ class** mapping; OQL via `d_OQL_Query`.
- **Java binding:** ODL types → Java classes/interfaces; collections as `org.odmg.DSet`, etc.; transactions `begin/commit/abort`; `Database.open/bind/lookup`.
- **Smalltalk binding.**
- Each binding has **ODL → language class** (type mapping), **OML** (create/modify objects), **OQL** (queries embedded as strings or via `oql` objects), **iterators** over collections.

| Component | Role |
|---|---|
| **ODL** | Define schema (language independent) |
| **OML** | Manipulate objects in host language |
| **OQL** | Query |

---

## 2.9 Object Database Conceptual Design ⭐
- Conceptual design of ODB ≈ **EER design**, but also specifies **operations** (behaviour) early — design is **driven by behaviour** as well as structure.
- **Relational vs ODB design differences:**
  | Relational | Object DB |
  |---|---|
  | Relationships via **foreign keys** | **Relationship properties with inverse** (references) |
  | **Inheritance not natively supported** | **Inheritance** directly modelled |
  | Operations **not** part of schema | **Operations specified** in the schema (encapsulation) |
  | Normalization needed | **Not needed** (complex objects/collections) |
- **Mapping EER → ODL:** entity type → **class**; attributes → **attributes**; relationships → **relationship properties on both classes with inverse**; M:N → **set-valued relationships** on both sides; **specialization** → **subclass (`extends`)**; **weak entity** → nested **struct/set inside** the owner object; **multivalued attribute** → **set/list/bag**; **composite attribute** → **struct**.
- Steps: (1) Identify classes (2) attributes/structure (3) relationships + inverses (4) inheritance (5) **operations** (6) extents & keys.

---

## Common mistakes & memory aids (Unit 2)
- ⚠️ Treating **OID** as primary key. OID is **system-generated, immutable, value-independent**.
- ⚠️ Confusing **object** (has OID, mutable) with **literal** (no OID, immutable).
- ⚠️ Saying ORDB = OODB. ORDB = **relational + objects**.
- 💡 **ODMG = O-O-L-B:** *Object model, ODL, OQL, language Bindings.*
- 💡 **Type constructors: "A-S-S-B-L-A"** → Atom, Struct, Set, Bag, List, Array.
- 💡 **Persistence:** *Naming = give it a nameplate; Reachability = "friends of VIPs get in".*
