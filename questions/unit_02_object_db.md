## Explain the object database concepts. What are type constructors? | 10 | 2081:1
Keywords: object identity (OID); state and behaviour; encapsulation; inheritance; polymorphism; complex objects; persistence; atom, struct, set, bag, list, array

**Introduction.** Relational databases store flat tables and handle **complex data** (CAD, GIS, multimedia) poorly. An **object database** stores data as **objects** combining **state and behaviour**, and integrates with object-oriented languages.

```mermaid
flowchart TD
  O["Object"] --> I["OID"]
  O --> S["State"]
  O --> B["Methods"]
  S --> T["Type constructors"]
```

**Main concepts**

1. **Object identity:** a system-generated, unique, immutable OID, independent of attribute values.
2. **Object structure:** state made of attributes and references, built using constructors.
3. **Encapsulation:** data is accessed only through the object's operations (interface).
4. **Class and instance:** a class defines type and methods; the **extent** is the set of its instances.
5. **Inheritance:** a subclass reuses the superclass's structure and behaviour.
6. **Polymorphism:** one operation name, different behaviour by class (`area()` of Circle and Rectangle), with late binding.
7. **Complex objects:** objects nested inside objects, plus large unstructured objects (BLOB).
8. **Persistence:** transient objects die with the program; persistent objects are stored, by **naming** or **reachability**.

**Type constructors** are operators that **build complex types from simpler ones**, and can be nested.

| Constructor | Property | Example |
|---|---|---|
| Atom | Single basic value | `25` |
| Struct (tuple) | Named components | `Address(city, street)` |
| Set | Unordered, no duplicates | `{SQL, Java}` |
| Bag | Unordered, duplicates | `{5, 5, 7}` |
| List | Ordered | `(a, b, a)` |
| Array | Ordered, indexed | `marks[5]` |

```text
define type Employee:
  tuple( name: tuple(fname: string; lname: string);
         skills: set(string);
         projects: list(Project) );
```

**Conclusion.** Type constructors give object databases their ability to model complex real-world data directly.

## What are the concepts and features of object-oriented databases? What is the object-relational model? | 10 | 2079:2
Keywords: OID; encapsulation; inheritance; polymorphism; complex objects; persistence; ORDB; UDT; REF; collections; SQL:1999

**Object-oriented database (OODB):** data stored as objects, managed by an **OODBMS** closely integrated with an OO language.

**Concepts and features**

| Feature | Meaning |
|---|---|
| Object identity | Permanent unique OID |
| Complex objects | Built with tuple, set, list, bag, array |
| Encapsulation | Operations hide the internal structure |
| Classes and extents | Templates and their instance sets |
| Inheritance | Reuse through class hierarchies |
| Polymorphism | Overriding and late binding |
| Persistence | Naming and reachability |
| Versioning | Multiple versions of objects |

```eer
canvas 560 230
rect P 280 40 Person / name, age()
rect S 150 180 Student / major, gpa()
rect T 410 180 Teacher / salary, rank()
line S P
line T P
text 280 115 inherits
```

**Object-relational model:** a **hybrid** that keeps tables and SQL but **adds object features** (SQL:1999 onward):

- user-defined structured types with methods,
- typed tables and **REF** references,
- **ARRAY** and **MULTISET** collections,
- type and table inheritance with `UNDER`,
- large objects (BLOB, CLOB).

```sql
CREATE TYPE PersonType AS (name VARCHAR(30), city VARCHAR(20)) NOT FINAL;
CREATE TABLE person OF PersonType (REF IS pid SYSTEM GENERATED);
```

**Examples:** OODB: ObjectStore, db4o, Versant. ORDB: PostgreSQL, Oracle, DB2.

## Compare object-oriented databases with object-relational databases. What object database features are included in SQL? | 10 | 2080:2
Keywords: OQL vs SQL; OID vs primary key; UDT; typed table; REF; UNDER; ARRAY; MULTISET; methods; LOB

**Comparison**

| Basis | OODB | ORDB |
|---|---|---|
| Model | Pure object-oriented | Relational, extended |
| Storage | Objects | Tables |
| Query | OQL (ODMG) | SQL:1999 and later |
| Identity | OID | Primary key and REF |
| Relationships | References with inverses | Foreign keys and REF |
| Language fit | Seamless | Some impedance mismatch |
| Inheritance | Full | `UNDER` (single) |
| Strength | Navigation of complex data | Ad hoc queries, maturity |
| Examples | ObjectStore, Versant | PostgreSQL, Oracle |

```mermaid
flowchart LR
  R["Relational model"] -->|add object features| OR["ORDB"]
  OOP["OO programming"] -->|add persistence| OO["OODB"]
```

**Object features included in SQL**

1. **User-defined types** (`CREATE TYPE`).
2. **Typed tables** whose rows have identifiers.
3. **Reference types** (`REF`, dereferenced with `->`).
4. **Row types** (nested records).
5. **Collection types** (`ARRAY`, `MULTISET`).
6. **Inheritance** (`UNDER`).
7. **Methods**, encapsulation and overloading.
8. **Large objects** (`BLOB`, `CLOB`).

```sql
CREATE TYPE PersonType AS (name VARCHAR(30), dob DATE) NOT FINAL;
CREATE TYPE StudentType UNDER PersonType AS (major VARCHAR(20), phones VARCHAR(15) ARRAY[3]);
CREATE TABLE student OF StudentType;
SELECT s.name, s.phones[1] FROM student s WHERE s.major = 'CSIT';
```

**Conclusion.** OODB suits complex engineering data; ORDB suits business systems that need some complexity while keeping SQL.

## Explain the ODMG object model. | 5 | 2081:6
Keywords: Object Data Management Group; objects vs literals; atomic, structured, collection; attributes, relationships, operations; interface, class; extent; key

**ODMG** is the **standard** for object databases. Its **object model** is the basis of ODL and OQL and gives portability.

```mermaid
flowchart TD
  G["ODMG standard"] --> OM["Object model"]
  G --> D["ODL"]
  G --> Q["OQL"]
  G --> L["C++, Java, Smalltalk bindings"]
```

| Concept | Meaning |
|---|---|
| **Object** | Has an OID; state can change |
| **Literal** | Value only, no OID, immutable |
| **Types** | Atomic, structured (`date`, `struct`), collection (`set`, `bag`, `list`, `array`, `dictionary`) |
| **Properties** | Attributes and binary relationships with **inverses** |
| **Operations** | Method signatures with exceptions |
| **Interface** | Behaviour only, not instantiable |
| **Class** | State and behaviour, instantiable, `extends` |
| **Extent and key** | All instances; unique attribute |
| **Factory, database, transaction** | Create, name, look up and control objects |

**Example**

```cpp
class Student ( extent students key roll )
{ attribute long roll;  attribute string name;
  relationship Department majors_in inverse Department::has_students;
  float gpa(); };
```

## What is the ODMG object model? What is the object definition language? | 5 | 2080:6
Keywords: ODMG standard; object and literal; ODL; schema definition; language independent; extent; key; relationship inverse; extends

**ODMG object model:** the standard data model for object databases. It defines **objects** (with OID) and **literals** (without), their **types**, **properties** (attributes, relationships), **operations**, **interfaces and classes**, **extents** and **keys**.

**ODL (Object Definition Language):** a **language-independent specification language** that defines the **schema** (classes and interfaces) according to the model. It does not manipulate data.

```cpp
class Department ( extent all_departments key dname )
{ attribute string dname;
  relationship set<Employee> has_emps inverse Employee::works_for; };

class Employee ( extent all_employees key ssn )
{ attribute string ssn;
  attribute string name;
  relationship Department works_for inverse Department::has_emps;
  short age(); };

class Manager extends Employee ( extent all_managers )
{ attribute float bonus; };
```

```mermaid
classDiagram
  class Employee {
    ssn
    name
    age()
  }
  class Department {
    dname
  }
  Employee <|-- Manager : extends
  Employee "many" -- "1" Department : works_for
```

**ODL maps to** C++, Java or Smalltalk classes.

## What is the ODMG object model? What is Object Query Language (OQL)? | 5 | 2079:6
Keywords: ODMG standard; OQL; select-from-where; entry point; iterator variable; path expression; struct; collection result

**ODMG object model:** the standard model (objects with OID, literals, attributes, relationships, operations, classes, extents) on which **ODL, OQL and language bindings** are built.

**OQL:** the **declarative query language** of ODMG, with SQL-like **select-from-where** syntax that works on objects and collections.

```mermaid
flowchart LR
  E["Entry point: all_employees"] --> V["iterator e"] --> P["path e.works_for.dname"] --> R["result bag"]
```

**Features:** entry points (extents, named objects), iterator variables, **path expressions**, `struct` results, aggregates, quantifiers, method calls, named queries with `DEFINE`.

```sql
SELECT e.name FROM e IN all_employees
WHERE  e.works_for.dname = "Research";

SELECT struct(dept: d.dname, n: COUNT(d.has_emps))
FROM   d IN all_departments;
```

**Difference from SQL:** relationships are followed by paths, so no explicit join is written.

## Describe the graphical notations for representing ODL schemas. | 5 | 2082:10
Keywords: class box; interface; relationship line; single-headed and double-headed arrow; 1:1, 1:N, M:N; inheritance with extends and colon; legend

An ODL schema can be drawn so that classes and their links are visible at a glance.

| Construct | Notation |
|---|---|
| **Class** | Rectangle with solid border, name inside |
| **Interface** | Rectangle marked «interface» |
| **Relationship** | Line joining two classes, labelled with the relationship and inverse names |
| **Single-valued end (1)** | Single arrowhead → |
| **Multi-valued end (many)** | Double arrowhead ↠ |
| **1:1** | ←→ |
| **1:N** | ← ↠ |
| **M:N** | ↞ ↠ |
| **Class inheritance (`extends`)** | Heavy or double arrow to the superclass |
| **Interface inheritance (`:`)** | Plain or dashed arrow to the interface |

```mermaid
classDiagram
  class Person {
    <<interface>>
    age()
  }
  class Student {
    roll
    gpa()
  }
  class Course {
    code
  }
  class Graduate {
    thesis
  }
  Person <|.. Student : implements
  Student <|-- Graduate : extends
  Student "M" -- "N" Course : takes / taken_by
```

**The same schema in ODL**

```cpp
class Student : Person ( extent students )
{ relationship set<Course> takes inverse Course::taken_by; };
class Course ( extent courses )
{ relationship set<Student> taken_by inverse Student::takes; };
class Graduate extends Student { attribute string thesis; };
```

Both ends are sets, so *takes* is **M:N**. Always add a **legend**, since drawing styles vary between books.

## How do you specify object persistence via naming and reachability? | 5 | 2082:12
Keywords: transient vs persistent; persistent name; entry point; bind; reachability; reference chain

A **transient** object exists only while the program runs. A **persistent** object is stored in the database.

**1. Naming:** give the object a **unique persistent name**. It becomes an **entry point** that programs can look up.

**2. Reachability:** an object is persistent if it can be **reached through references from a persistent object**.

```mermaid
flowchart LR
  N["'Research_Dept' (named)"] --> E1["e1"] --> A["address"]
  N --> E2["e2"]
  X["x (unreferenced, transient)"]
```

```cpp
Department *d = new Department;          // transient
database.bind(d, "Research_Dept");       // persistent by naming
Employee *e1 = new Employee;             // transient
d->has_emps.add(e1);                     // now persistent by reachability
```

| Naming | Reachability |
|---|---|
| Explicit | Automatic |
| Few root objects | Most objects |
| Needed to start navigation | Depends on a named root |

Naming every object would be impractical, so **a few are named and the rest follow by reachability**.

## Explain OQL features with examples. | 5 | predicted
Keywords: select-from-where; path expression; struct; DEFINE; quantifiers; aggregates; ORDER BY returns list

**OQL** queries objects using **select-from-where** and **dot paths**.

```sql
-- path
SELECT e.name FROM e IN all_employees WHERE e.works_for.dname = "HR";
-- struct result
SELECT struct(n: e.name, a: e.age()) FROM e IN all_employees;
-- named query and aggregate
DEFINE hr AS SELECT e FROM e IN all_employees WHERE e.works_for.dname = "HR";
COUNT(hr);
-- quantifier
EXISTS e IN hr : e.age() < 25;
-- ordering gives a list
SELECT e.name FROM e IN all_employees ORDER BY e.name;
```

| Query form | Result type |
|---|---|
| Plain select | bag |
| `DISTINCT` | set |
| `ORDER BY` | list |

```mermaid
flowchart LR
  X["extent"] --> I["iterate"] --> W["filter"] --> S["build result"]
```

## Explain language binding in ODMG and object database conceptual design. | 5 | predicted
Keywords: C++, Java, Smalltalk; ODL, OML, OQL; d_Ref; EER to ODL mapping; inverse relationship; operations

**Language binding** lets programs in an OO language **create, change and query persistent objects directly**.

```mermaid
flowchart LR
  A["ODL schema"] --> B["Preprocessor"] --> C["C++ classes"]
  D["Application code"] --> C
  C --> E["Link with ODBMS"] --> F[("Database")]
```

The **C++ binding** provides `d_Ref<T>` (persistent pointer), `d_Set<T>` and other collections, `d_Transaction`, and `d_OQL_Query`.

```cpp
d_Transaction t;  t.begin();
d_Ref<Employee> e = new(&db, "Employee") Employee("Ram");
t.commit();
```

**Conceptual design** is like EER design but also declares **operations**.

| EER | ODL |
|---|---|
| Entity | class |
| Relationship | relationship with inverse on both sides |
| Multivalued / composite | set, list / struct |
| Subclass | extends |

## Compare object identity with a primary key. What is an object's structure? | 5 | predicted
Keywords: system generated; immutable; value independent; (i, c, v); constructor; value

| Basis | OID | Primary key |
|---|---|---|
| Created by | System | Designer or user |
| Changes? | Never | Can be updated |
| Depends on values? | No | Yes |
| Scope | Whole database | One table |

Two objects with identical values are still **different objects** because their OIDs differ.

**Object structure:** a triple **(i, c, v)**: identifier, type constructor, value.

```text
o1 = (i1, atom,  'Research')
o2 = (i2, set,   {i5, i7})
o3 = (i3, tuple, <Dname: i1, Employees: i2>)
```

```mermaid
flowchart TD
  o3["i3: tuple"] --> o1["i1: atom 'Research'"]
  o3 --> o2["i2: set"]
  o2 --> a["i5"]
  o2 --> b["i7"]
```
