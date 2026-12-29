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

1. **Object identity:** a unique number (OID) given by the system. It never changes, even if all values change, so two objects with equal values are still different objects.
2. **State and structure:** the state is the set of values of the object's attributes at a given moment. Its structure is built with type constructors.
3. **Encapsulation:** data is hidden inside the object and reached only through its operations. The inside can change without breaking the programs that use it.
4. **Class and instance:** a class is the design (attributes and methods); an instance is one object made from it. The **extent** is the set of all instances.
5. **Inheritance:** a subclass takes over the attributes and methods of its superclass, so code is reused.
6. **Polymorphism:** one operation name works differently for each class, as `area()` does for Circle and Rectangle. With **late binding** the correct version is chosen while the program runs.
7. **Complex objects:** objects made of other objects, sets or lists, and large unstructured objects such as images (BLOB).
8. **Persistence:** *transient* objects end with the program; *persistent* objects stay in the database. An object is made persistent by **naming** it or by **reachability** from a named object.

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
| Object identity | A unique OID given by the system, which never changes |
| Complex objects | Objects containing other objects, built with tuple, set, list, bag, array |
| Encapsulation | Data is reached only through operations, which hide the inside |
| Classes and extents | A class is the design; its extent is the set of all its objects |
| Inheritance | A subclass reuses the attributes and methods of its superclass |
| Polymorphism | A subclass may *override* a method; *late binding* chooses the right one at run time |
| Persistence | Objects outlive the program, by naming or reachability |
| Versioning | Several versions of a design are kept |
| Extensibility | New data types with their operations can be added |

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

- **User-defined types:** a new structured type, such as an address, with its own methods.
- **Typed tables and REF:** rows behave like objects, and REF points to a row like an OID.
- **Collections:** ARRAY and MULTISET put many values in one column.
- **Inheritance:** a type or table is made under another with `UNDER`.
- **Large objects:** BLOB for images and video, CLOB for long text.

```sql
CREATE TYPE PersonType AS (name VARCHAR(30), city VARCHAR(20)) NOT FINAL;
CREATE TABLE person OF PersonType (REF IS pid SYSTEM GENERATED);
```

**Examples:** OODB: ObjectStore, db4o, Versant. ORDB: PostgreSQL, Oracle, DB2.

| Advantages of OODB | Disadvantages of OODB |
|---|---|
| Handles complex data such as images and designs | No universally accepted data model |
| No impedance mismatch with OO languages | Difficult for ordinary users |
| Fast navigation by OID | Less mature tools and security |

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

1. **User-defined types** (`CREATE TYPE`): a new type with several fields that can be reused in many tables.
2. **Typed tables** (`OF type`): each row is an object of that type and can have an identifier.
3. **Reference types** (`REF`): a column points to a row, and `->` follows it without a join.
4. **Row types** (`ROW`): a record nested inside a column (the *tuple* constructor).
5. **Collection types** (`ARRAY`, `MULTISET`): many values in one column.
6. **Inheritance** (`UNDER`): a subtype gets the attributes and methods of its supertype.
7. **Methods:** functions attached to a type, which give *encapsulation*; *overloading* allows the same name for different types.
8. **Large objects** (`BLOB`, `CLOB`): images, sound, video and long text.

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

**Advantages:** programs can move between products that follow the standard; the same classes are used in program and database (no impedance mismatch); and new types can be added.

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

**Elements of ODL**

- **extent:** the name of the set of all objects of the class.
- **key:** an attribute whose value is unique in the extent.
- **attribute:** a stored property, simple or structured.
- **relationship … inverse:** a two-way link; the system keeps both sides consistent.
- **operation:** the signature of a method. Its code is written in the programming language.
- **extends:** inheritance from another class.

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

**Features**

- **Entry point:** every query starts from an extent or a named object.
- **Iterator variable:** takes each object of a collection in turn (`e IN all_employees`).
- **Path expression:** follows links with dots (`e.works_for.dname`).
- **Structured results:** `struct` builds a result with several parts.
- **Method calls, aggregates and quantifiers:** such as `e.age()`, `COUNT` and `FOR ALL`.
- **Named queries:** `DEFINE` saves a query like a view.

The simplest query is only a name: `all_departments;` returns the whole collection.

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

**How to draw:** (1) draw a box for each class, (2) join them with relationship lines and put one or two arrowheads at each end, (3) add the inheritance arrows.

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

**Explanation of the code.** `d` becomes persistent because it is given a name. `e1` has no name, but the named department refers to it, so it is saved too. An object to which nothing persistent refers disappears when the program ends.

Naming every object would be impractical, so **a few are named and the rest follow by reachability**.

## Explain OQL features with examples. | 5 | predicted
Keywords: select-from-where; path expression; struct; DEFINE; quantifiers; aggregates; ORDER BY returns list

**OQL** is the declarative query language of the ODMG standard. It uses the **select-from-where** form of SQL, but works on objects.

- **Path expression:** follows a relationship with a dot, so no join is written. A path cannot continue *through* a collection; use another iterator there.
- **struct:** builds a result with named parts.
- **DEFINE:** gives a query a name, like a view.
- **Quantifiers:** `EXISTS` is true if one member satisfies the condition, `FOR ALL` if every member does.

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

- **C++ binding:** a class becomes able to persist by inheriting from a library class. It provides `d_Ref<T>` (persistent pointer), collections such as `d_Set<T>`, `d_Transaction` and `d_OQL_Query`.
- **Java binding:** follows normal Java style without changing the language; objects persist by reachability.
- **Smalltalk binding:** maps to Smalltalk's own collection classes and can call OQL.

```cpp
d_Transaction t;  t.begin();
d_Ref<Employee> e = new(&db, "Employee") Employee("Ram");
t.commit();
```

**Conceptual design** is the first design stage, independent of software and physical storage. Its steps are: (1) analyse data and requirements, (2) model entities or classes, (3) verify the model against user needs, (4) plan distribution if needed. For objects, **operations** are also declared.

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

**Explanation.** Two objects with identical values are still **different objects**, because their OIDs differ. Likewise, an employee whose every value has changed is still the same object.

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

## Differentiate between OODBMS and RDBMS. | 5 | predicted
Keywords: objects vs tables; OID vs primary key; methods; complex data; OQL vs SQL; impedance mismatch

An **OODBMS** stores data as objects with state and behaviour. An **RDBMS** stores data in tables of rows and columns.

```mermaid
flowchart LR
  subgraph O["OODBMS"]
    A["Employee object: data + methods"] -->|reference| B["Department object"]
  end
  subgraph R["RDBMS"]
    C["EMPLOYEE row: Dno = 5"] -->|"matching value"| D["DEPARTMENT row: Dno = 5"]
  end
```

| Basis | OODBMS | RDBMS |
|---|---|---|
| Storage | Objects | Tables |
| Type of data | Complex, nested, multimedia | Mainly simple values |
| Methods | Stored with the class | Kept mostly in application programs |
| Identity | System-generated OID | Primary key |
| Relationships | References | Foreign keys and joins |
| Query language | OQL | SQL |
| Fit with OO languages | Direct | Impedance mismatch |
| Maturity | Less common, fewer tools | Mature and widely used |

**Example.** A car design with thousands of nested parts suits an OODBMS; a bank's accounts suit an RDBMS.

## Define the state of an object. Distinguish between persistent and transient objects. | 5 | predicted
Keywords: attribute values; snapshot; OID unchanged; database storage; program execution; naming and reachability

**State of an object:** the set of values held by its attributes at a given moment, like a snapshot. *Example:* {name: Ram, salary: 40000}. When the salary changes, the **state** changes but the **identity (OID)** does not.

| Persistent object | Transient object |
|---|---|
| Lives after the program ends | Lives only during the program |
| State is stored in the database | State is only in memory |
| Can be used by other programs | Used only by the program that made it |
| Needs naming or reachability | Is the normal case for a new object |
| Example: an Employee record | Example: a temporary total |

```mermaid
flowchart LR
  N["new Employee: transient"] -->|"named, or reachable from a named object"| P["persistent"]
  N -->|"otherwise"| D["lost when the program ends"]
```

## Differentiate between objects and literals in ODMG. | 5 | predicted
Keywords: OID; mutable; immutable; atomic, structured, collection; lifetime

In the ODMG model every data item is an **object** or a **literal**.

| Basis | Object | Literal |
|---|---|---|
| Identifier | Has an **OID** | Has none |
| Value | Can be changed | Constant |
| Lifetime | Transient or persistent | Exists as part of an object |
| Reference | Other objects can refer to it | Cannot be referred to |
| Kinds | Atomic and collection objects | Atomic, structured, collection |
| Example | An Employee | 25, "Ram", a date |

```mermaid
flowchart LR
  E["Employee object, OID i5"] --> A["name: 'Ram' (literal)"]
  E --> B["birth date (structured literal)"]
  E -->|reference| D["Department object, OID i9"]
```

**Kinds of literal:** *atomic* (one value such as a number), *structured* (fixed fields such as a date) and *collection* (such as a set of numbers).
