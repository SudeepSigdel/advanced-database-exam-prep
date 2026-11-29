# Model Answers — Unit 2: Object & Object-Relational Databases ⭐⭐⭐

---

## A2.1 [10] Explain different object database concepts in brief. What are type constructors? 
**Asked: 2081 Q1** · (2079 Q2: concepts & features of OODB + object-relational model)

### Introduction
Relational DBs store flat tables and struggle with **complex data** (CAD, GIS, multimedia). **Object databases** store data as **objects** — combining **data and behaviour** — and integrate with OO programming languages.

### Main concepts
1. **Object identity (OID):** system-generated, **unique, immutable**, independent of values.
2. **Object structure:** object = **(OID, type constructor, state)**; state = attributes + relationships; behaviour = **methods**.
3. **Encapsulation:** data + operations bundled; access through **interface**; internals hidden.
4. **Class and instances:** class is a template; objects are instances; **extent** = set of instances.
5. **Inheritance:** subclasses reuse attributes/methods; supports **specialization**; (multiple inheritance in some).
6. **Polymorphism & operator overloading:** same operation name, different behaviour; **late binding**.
7. **Complex objects:** nested objects built by **type constructors**.
8. **Persistence:** transient vs **persistent** objects (by naming / reachability).
9. **Versioning, schema evolution.**

```mermaid
flowchart TD
    O["Object"] --> I["OID"]
    O --> S["State: attributes + relationships"]
    O --> B["Behaviour: methods"]
    S --> T["Type constructors: atom, struct, set, bag, list, array"]
```
**Example:** `Employee` object: OID #101, state (name, dob, dept → ref, skills: set), methods `age()`, `give_raise()`.

### Type constructors
**Type constructors** are operators for **building complex types from simpler ones**, applied recursively:
| Constructor | Meaning | Example |
|---|---|---|
| **Atom** | basic value | integer, string |
| **Struct (tuple)** | named components | Address(city, street) |
| **Set** | unordered, no duplicates | {SQL, Java} |
| **Bag** | unordered, duplicates | {5,5,7} |
| **List** | ordered, duplicates | (a,b,a) |
| **Array** | indexed | float[10] |

Object triple **(i, c, v)** e.g. `(i3, set, {i1,i2})`.

> *Full marks:* concepts (≥8) + diagram + constructor table + examples.

---

## A2.2 [10] Compare OODB with ORDB. What object database features have been included in SQL? 
**Asked: 2080 Q2** (+ 2079 Q2 object-relational model)

**OODB vs ORDB:** use the **12-row table** from notes §2.5 (model, storage, query language OQL vs SQL, identity OID vs PK/REF, relationships, language integration, inheritance, standard, performance, maturity, examples, usage).

**Object features in SQL (SQL:1999/2003):**
1. **User-defined types (UDT)** — `CREATE TYPE`, structured types with methods.
2. **Typed tables / row types** with OIDs.
3. **REF types** (object references, dereference `->`).
4. **Collection types:** ARRAY, MULTISET (nested relations).
5. **Inheritance:** `UNDER` for types and tables.
6. **Methods, encapsulation, polymorphism/overloading.**
7. **LOBs:** BLOB/CLOB.
8. **Path expressions** (dot notation).

```sql
CREATE TYPE PersonType AS (name VARCHAR(30), dob DATE) NOT FINAL;
CREATE TYPE StudentType UNDER PersonType AS (major VARCHAR(20));
CREATE TABLE student OF StudentType;
SELECT s.name FROM student s WHERE s.major = 'CSIT';
```

**Object-relational model (2079):** relational model + object features (UDTs, nested collections, inheritance, REF, methods) while retaining SQL.

---

## A2.3 [5] Explain the ODMG object model. What is object definition language? 
**Asked: 2081 Q6, 2080 Q6, 2079 Q6**

**ODMG:** standard by **Object Data Management Group** for portable object databases: **Object Model + ODL + OQL + language bindings (C++, Java, Smalltalk)**.

**Object model features:** 
- **Object** (has OID, mutable) vs **literal** (no OID, immutable).
- **Types:** atomic, **collection (set, bag, list, array, dictionary)**, structured (date, time, struct).
- **Properties:** **attributes**, **relationships** (binary, with inverses), **operations**.
- **Interface** (abstract behaviour) vs **class** (state+behaviour, instantiable); **extends** for inheritance.
- **Extent** (set of instances) and **key**.
- **Object lifetime** (transient/persistent), **factory**, **database**, **transactions**.

```mermaid
flowchart TD
    ODMG["ODMG standard"] --> OM["Object model"]
    ODMG --> ODL["ODL"]
    ODMG --> OQL["OQL"]
    ODMG --> LB["Language bindings"]
```
**ODL:** language-independent **schema definition language** for classes/interfaces conforming to ODMG model.
```
class Employee ( extent all_employees key ssn ) {
   attribute string name;  attribute string ssn;
   relationship Department works_for inverse Department::has_emps;
   short age(); };
class Department ( extent all_departments key dname ) {
   attribute string dname;
   relationship set<Employee> has_emps inverse Employee::works_for; };
```
**OQL (2079 part):** SQL-like query language for ODMG: `SELECT e.name FROM e IN all_employees WHERE e.works_for.dname = "Research";` (path expressions, struct, aggregates, `define`).

---

## A2.4 [5] Describe the different graphical notations for representing ODL schemas. 
**Asked: 2082 Q10**
*(Interpretation: notation of E&N "Object database conceptual design" diagrams.)*
- **Class/interface:** **rectangle** (with name; attributes/operations listed).
- **Relationship:** **line** between classes labelled with relationship name and its **inverse**.
- **Cardinality:** **single arrow = single-valued (1)**; **double arrow = collection-valued (many)** → 1:1, 1:N, M:N.
- **Inheritance (extends):** **triangle ▷** pointing to superclass.
- **Interface:** `«interface»` stereotype; **attributes** inside box; **operations** with ().

```mermaid
classDiagram
    class Employee { name  ssn  age() }
    class Department { dname  dnumber }
    class Manager { bonus }
    Employee <|-- Manager
    Employee "many" --> "1" Department : works_for
    Department "1" --> "many" Employee : has_emps
```

---

## A2.5 [5] How do you specify object persistence via naming and reachability? 
**Asked: 2082 Q12**

**Persistent object** — stored permanently in the database; **transient** — only in program memory.
1. **Naming:** give the object a **unique persistent name** (entry point/root): `database.bind(d, "Research_Dept")`; it can be **looked up by name** later (used for extents, root objects).
2. **Reachability:** an object is persistent if **reachable via references from a persistent (named) object**. Adding an object to a persistent collection (`Research_Dept.has_emps.add(e1)`) makes it persistent automatically. Unreachable objects are transient/garbage.

```mermaid
flowchart LR
    N["Named root (Research_Dept)"] --> E1["Employee e1 - persistent"]
    N --> E2["Employee e2 - persistent"]
    E1 --> A["Address - persistent"]
```
| Naming | Reachability |
|---|---|
| Explicit name | Implicit via references |
| Few entry points | Most objects |

---

## A2.6 [5] *(PREDICTED)* OQL with examples 
Answer = notes §2.7: definition, features (path expressions, struct, aggregates, define), 3–4 queries with outputs, **OQL vs SQL** line.

## A2.7 [5] *(PREDICTED)* Language binding in ODMG; object DB conceptual design 
Answer = notes §2.8 (C++/Java/Smalltalk, ODL/OML/OQL) and §2.9 (EER→ODL mapping rules, relational vs ODB design table).
