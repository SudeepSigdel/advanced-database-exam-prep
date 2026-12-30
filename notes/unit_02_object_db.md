**How this chapter fits together.** It has one main idea: ==store data as objects instead of flat rows==. There are two ways to do it. Part B adds objects to SQL tables, and Part C builds a pure object database. Part A explains the object ideas that both ways need, and Part D designs one.

```mermaid
flowchart TD
  H["Unit 2: storing data as objects"] --> A["PART A: object basics<br/>2.1 concepts, 2.2 type constructors, 2.3 persistence"]
  A -->|"way 1: add objects to SQL"| B["PART B: object-relational<br/>2.4 SQL features, 2.5 OODB vs ORDB"]
  A -->|"way 2: pure object database"| C["PART C: the ODMG standard<br/>2.6 model, 2.7 ODL, 2.8 drawing, 2.9 OQL, 2.10 bindings"]
  C --> D["PART D: design and revise<br/>2.11 EER to ODL, 2.12 which is which"]
```

# Part A | Object basics | What is an object, what is inside it, and how does it stay stored?

## Object database concepts | must | 2081, 2080, 2079

> [!LINK]
> This is the **base of the whole chapter**. Every later topic uses the words defined here: object, OID, class, method.

> [!PLAIN] Store things the way a Java or C++ program sees them: objects with data and actions, not flat rows.

> [!KEY]
> An object database stores ==objects = state (data) + behaviour (methods)==, each with a permanent **identity (OID)**.

> [!WHY]
> Think of a car in a design program: it has an engine, the engine has cylinders, and each has measurements and operations such as "rotate". In a relational database this one car is broken over many tables and rebuilt by joins each time. An **object database** stores the car as the program sees it: one object with parts and methods.
>
> The clash between tables and program objects is called **impedance mismatch**, and avoiding it is the main reason object databases were created.

### Why object databases were needed

CAD, GIS and multimedia have complex, nested data. Flat tables need many joins, and there is an **impedance mismatch** between tables and programming-language objects.

```eer
canvas 640 200
rect P 160 55 Object-oriented programming / objects, classes, inheritance
rect D 160 150 Database features / persistence, queries, transactions
rect O 500 100 Object-oriented database
arrow P O
arrow D O
```

### What one object is made of

```mermaid
flowchart TD
  O["Object"] --> I["OID: identity"]
  O --> S["State: attributes and relationships"]
  O --> B["Behaviour: methods"]
  S --> T["Built with type constructors"]
```

> [!EXAMPLE]
> `Employee` object: OID `#101`; state = (name "Ram", dept → `#7`, skills {"SQL","Java"}); methods `age()`, `give_raise()`.

> [!POINTS]
> - **Object:** a unit with a *state* (its values) and *behaviour* (the operations it can perform).
> - **State of an object:** the values of all its attributes at a given moment, like a snapshot. Changing the state does not change the object's identity.
> - **Complex object:** an object made of other objects, sets or lists.

### Object identity (OID)

| OID | Primary key |
|---|---|
| Given by the **system** | Chosen by the **designer** |
| **Never** changes | Value can be updated |
| Independent of values | Is a value |
| Unique across the database | Unique within one table |

> [!POINTS]
> - **Object identity (OID):** a unique number given by the system, which never changes even if all values change. Two objects with the same values are still two different objects.

### The main concepts in one table

| Concept | Meaning |
|---|---|
| **Object identity (OID)** | System-generated, **unique, immutable**, independent of values |
| **Object structure** | State built from atoms and type constructors |
| **Encapsulation** | Data and operations bundled; access only through the **interface** |
| **Class and instance** | Class is the template; object is an instance |
| **Inheritance** | Subclass reuses attributes and methods |
| **Polymorphism (overloading)** | Same operation name, different behaviour; **late binding** |
| **Complex objects** | Objects made of other objects, or large objects (BLOB) |
| **Persistence** | Objects can outlive the program |
| **Versioning** | Several versions of an object or schema |

> [!REMEMBER]
> **"I-E-I-P-P"**: Identity, Encapsulation, Inheritance, Polymorphism, Persistence are the five words an examiner looks for.

### Class, encapsulation and inheritance

> [!POINTS]
> - **Class and instance:** a class is the design; an instance is one object made from it.
> - **Encapsulation:** data is hidden inside the object and reached only through its operations. The inside can be changed without breaking programs that use it.
> - **Inheritance:** a new class takes over the attributes and methods of an existing one, so code is reused.

### Polymorphism, overriding and late binding

> [!POINTS]
> - **Polymorphism:** the same operation name works differently for different classes. *Example:* area() for a circle and for a square.
> - **Overriding:** a subclass gives its own version of a method it inherited.
> - **Late binding:** the system chooses the correct version while the program is running, by looking at the object's class.

### Persistence, versions and other database features

| Persistent object | Transient object |
|---|---|
| Lives after the program ends | Lives only while the program runs |
| Its state is stored in the database | Its state is only in memory |
| Example: an Employee record | Example: a temporary total |

> [!POINTS]
> - **Persistence:** the object stays stored after the program ends.
> - **Versioning:** several versions of the same object are kept, which is useful when designs change.
> - **Extensibility:** new data types, with their operations, can be added to the system.
> - **Long-duration transactions:** design work may last hours or days, and object databases provide support for it, such as by versions.

*How* an object becomes persistent is a topic of its own: **2.3**.

### OODBMS and RDBMS compared

| Basis | OODBMS | RDBMS |
|---|---|---|
| Data is stored as | Objects | Tables |
| Kind of data | Complex, nested, multimedia | Mainly simple values |
| Methods | Stored with the data in the class | Kept in programs or stored procedures |
| Identity | OID | Primary key |
| Relationships | References | Foreign keys and joins |
| Query language | OQL | SQL |

### Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Handles complex data | Weak standard, ODMG faded |
| No impedance mismatch | Harder ad hoc queries and optimization |
| Reuse through inheritance | Steeper learning curve |
| Fast navigation by OID | Less mature tools |

> [!POINTS]
> - **No universally agreed model:** products differ, though ODMG tried to give a standard.
> - **Difficult for ordinary users:** one must understand classes and references.
> - **Less mature security and tools:** many products offered weaker access control than relational systems.
> - **Complex implementation:** storing nested objects and their methods makes the DBMS itself complicated.

## Type constructors | must | 2081

> [!LINK]
> 2.1 said an object has a **state**. Type constructors are how that state is built.

> [!PLAIN] Building blocks for making big data shapes out of small values: records, sets, lists.

> [!KEY]
> Type constructors are ==operators that build complex types from simpler ones==, and they can be **nested** to any depth.

> [!WHY]
> Children build any model from a few kinds of block. Type constructors are those blocks for data. You start with simple values (atoms) and combine them: a **struct** groups different fields, a **set** gathers similar items, a **list** keeps them in order. Because one may go inside another, a whole employee with address, skills and projects can be described as a single type.

### The seven constructors

| Constructor | Ordered? | Duplicates? | Example |
|---|---|---|---|
| **Atom** | single value | – | `25`, `"Ram"` |
| **Struct (tuple)** | named fields | – | `Name(first, last)` |
| **Set** | No | **No** | `{"SQL","Java"}` |
| **Bag (multiset)** | No | **Yes** | `{5,5,7}` |
| **List** | **Yes** | Yes | `("a","b","a")` |
| **Array** | **Yes, indexed** | Yes | `marks[5]` |
| **Dictionary** | key → value | keys unique | `("KTM", 44600)` |

> [!REMEMBER]
> **A-S-S-B-L-A**: Atom, Struct, Set, Bag, List, Array.

### Atom and struct

> [!POINTS]
> - **Atom:** one basic value that is not divided, such as an integer or a string.
> - **Struct (tuple):** a fixed group of named fields that may have different types. *Example:* Address(city, street).

### Collections: set, bag, list, array, dictionary

> [!POINTS]
> - **Set:** unordered items with no repetition. *Use:* a person's skills.
> - **Bag (multiset):** unordered, but repetition is allowed. *Use:* the marks of a class, where two students may score the same.
> - **List:** ordered items, repetition allowed, any length. *Use:* the steps of a recipe.
> - **Array:** ordered items reached by position number, usually with a fixed maximum size. *Use:* marks in five subjects.
> - **Dictionary:** pairs of key and value, in which each key occurs once. *Use:* city → postal code.

### Nesting: building a complex type

> [!POINTS]
> - **Nesting:** using one constructor inside another, such as a set of structs. This is how complex objects are described.

```mermaid
flowchart TD
  E["Employee: tuple"] --> N["Fname: atom"]
  E --> A["Address: tuple"]
  E --> S["Skills: set of string"]
  E --> P["Projects: list of Project"]
  A --> C["city: atom"]
  A --> St["street: atom"]
```

```text
define type Employee:
  tuple( Fname: string;
         Address: tuple(city: string; street: string);
         Skills: set(string);
         Projects: list(Project) );
```

### The (i, c, v) notation from the textbook

> [!EXAMPLE]
> In the textbook (Elmasri and Navathe) an object is a triple **(i, c, v)**: OID, constructor, value.
> `o1 = (i1, atom, 'Research')`, `o2 = (i2, set, {i5, i7})`, `o3 = (i3, tuple, <Dname: i1, Employees: i2>)`

## Persistence: naming and reachability | imp | 2082

> [!LINK]
> 2.1 listed **persistence** as a feature of objects. This topic explains the two ways to get it.

> [!PLAIN] How an object survives after the program ends: give it a name, or link it to something that has one.

> [!KEY]
> A **transient** object dies with the program; a **persistent** one is stored. An object becomes persistent ==by naming or by reachability==.

> [!WHY]
> An object made in a program normally lives in memory and disappears when the program ends. A database must keep some objects, but keeping every temporary one would fill it with rubbish. So a rule is needed for **which objects to keep**. Naming says: keep those I have named. Reachability says: keep everything that a kept object points to. Together, a few names are enough to save a whole network of objects.

### Transient and persistent objects

> [!POINTS]
> - **Transient object:** exists only while the program runs.
> - **Persistent object:** stored in the database, and available to later programs.

### Way 1: naming

> [!POINTS]
> - **Naming:** giving an object a unique permanent name by which any program can find it.
> - **Entry point (root):** a named object from which a program starts to explore the database.

### Way 2: reachability

> [!POINTS]
> - **Reachability:** object B is reachable from A if following references from A leads to B. Whatever is reachable from a persistent object becomes persistent.
> - **When it is no longer reachable:** nothing persistent points to it, so it can be removed (*garbage collection*).

```mermaid
flowchart LR
  N["Named root: Research_Dept"] --> E1["e1: persistent"]
  N --> E2["e2: persistent"]
  E1 --> A["Address: persistent"]
  X["x: nobody refers to it"]:::t
  classDef t stroke-dasharray:5 5
```

### Naming and reachability compared

| | Naming | Reachability |
|---|---|---|
| Rule | Give the object a **unique name** | Persistent if **reachable from a persistent object** |
| Who decides | Programmer, explicitly | Automatic, through references |
| Used for | A few **entry points** | All the other objects |

> [!REMEMBER]
> Naming = a **nameplate** on the door. Reachability = **friends of a member get in**.

> [!POINTS]
> - **Why both are needed:** naming thousands of objects is not practical, so we name one collection, such as Research_Dept, and its members are saved by reachability.

### Both ways in code

```cpp
Department *d = new Department;        // transient
database.bind(d, "Research_Dept");     // persistent by naming
d->has_emps.add(e1);                   // e1 persistent by reachability
```

# Part B | Objects inside SQL | How can ordinary tables be given object features, and is that better than a pure object database?

## Object features in SQL (object-relational) | must | 2080, 2079

> [!LINK]
> Part A gave the object ideas. Here the **same ideas are added to SQL tables**, which gives an object-relational database (ORDB).

> [!PLAIN] Keep SQL and tables, and let columns and rows behave a bit like objects.

> [!KEY]
> Instead of replacing SQL, ==SQL:1999 and later add object features to relational tables== → **ORDBMS**.

> [!WHY]
> Companies had large relational databases and would not throw them away for a new kind of system. The practical answer was to **teach SQL some object ideas**. Tables stay, SQL stays, but a column may now contain a whole address, an array or an image, and one type can inherit from another. The result is the object-relational DBMS, such as PostgreSQL or Oracle.

### Which object idea becomes which SQL feature

```mermaid
flowchart LR
  A["Tuple or struct constructor"] --> A1["ROW type"]
  B["Set, list, bag"] --> B1["ARRAY, MULTISET"]
  C["Object identifier"] --> C1["REF type"]
  D["Encapsulation"] --> D1["User-defined type with METHOD"]
  E["Inheritance"] --> E1["UNDER"]
```

### All the features in one table

| Feature | SQL keyword | Purpose |
|---|---|---|
| **User-defined types** | `CREATE TYPE` | Structured types with attributes and methods |
| **Typed tables** | `CREATE TABLE … OF type` | Rows behave like objects |
| **Reference types** | `REF`, `->` | Point to a row (like an OID) |
| **Row type** | `ROW(...)` | Nested record in a column |
| **Collections** | `ARRAY`, `MULTISET` | Nested relations |
| **Inheritance** | `UNDER` | For types and tables |
| **Methods** | `METHOD` | Encapsulation and overloading |
| **Large objects** | `BLOB`, `CLOB` | Images, video, long text |
| **Path expressions** | `p.address.city` | Navigate inside objects |

### User-defined types, typed tables and REF

> [!POINTS]
> - **User-defined type (UDT):** a new type that you create, so one column can hold a structured value such as an address. It can be reused in many tables.
> - **Typed table:** a table whose rows are all objects of one type.
> - **Reference type (REF):** a column that points to a row in a typed table. You follow it with `->` instead of writing a join.

### Collections and large objects

> [!POINTS]
> - **Collections:** ARRAY holds an ordered list and MULTISET an unordered one, so many values can be in one column.
> - **Large objects:** BLOB for binary data such as images; CLOB for long text.

### Inheritance and methods

> [!POINTS]
> - **Type inheritance (UNDER):** a subtype gets the attributes and methods of its supertype.
> - **Table inheritance:** a row in the subtable (student) also appears when the supertable (person) is queried.
> - **Methods:** functions attached to a type, which give *encapsulation*. Different types may define the same method differently (*overloading*).

```mermaid
classDiagram
  class PersonType {
    name
    address
  }
  class StudentType {
    major
    marks
  }
  PersonType <|-- StudentType : UNDER
```

### Full SQL example

```sql
CREATE TYPE AddressType AS (street VARCHAR(30), city VARCHAR(20));

CREATE TYPE PersonType AS (name VARCHAR(30), address AddressType) NOT FINAL;
CREATE TYPE StudentType UNDER PersonType AS (major VARCHAR(20), marks INTEGER ARRAY[5]);

CREATE TABLE person  OF PersonType (REF IS pid SYSTEM GENERATED);
CREATE TABLE student OF StudentType UNDER person;

SELECT p.name, p.address.city FROM person p WHERE p.address.city = 'Pokhara';
```

## OODB vs ORDB | must | 2080

> [!LINK]
> An **ORDB** is what 2.4 described. An **OODB** stores objects directly, as in Part A, and its standard is Part C. This topic compares the two.

> [!PLAIN] A new object-only database against an old table database that learned object tricks.

> [!KEY]
> **OODB** starts from objects (a new model). **ORDB** starts from tables and adds objects (an extension).

> [!WHY]
> Both want to store complex objects, but they start from opposite ends. OODB asks: "How can we make a programming language's objects permanent?" ORDB asks: "How can we make tables accept objects?" An OODB suits design software that moves from object to object. An ORDB suits a business that needs SQL and reports, with some complex data.

### Definitions

> [!POINTS]
> - **OODB, definition:** a database that directly stores and manages objects, closely joined to an object-oriented language.
> - **ORDB, definition:** a relational database extended with object features such as user-defined types, inheritance and collections.
> - **Object-relational model, definition:** a data model that combines relational tables with object ideas such as user-defined types, inheritance, collections and methods.

### How each one was born

```mermaid
flowchart LR
  R["Relational DB: tables + SQL"] -->|"add objects"| ORDB["ORDB: tables with object features"]
  P["OO programming: classes + methods"] -->|"add persistence and queries"| OODB["OODB: stored objects"]
  ORDB --- X["Goal of both: store complex data"]
  OODB --- X
```

> [!REMEMBER]
> OODB = **revolution**. ORDB = **evolution**.

### Comparison table

| Basis | OODB | ORDB |
|---|---|---|
| Foundation | Object-oriented model | Relational model, extended |
| Data is stored as | **Objects** | **Tables** with complex columns |
| Query language | **OQL** | **Extended SQL** |
| Identity | OID for every object | Primary key, plus REF |
| Relationships | References with inverses | Foreign keys, plus REF |
| Programming language fit | Seamless | Some mismatch remains |
| Inheritance | Full | Types and tables (`UNDER`) |
| Standard | ODMG | SQL standard |
| Strength | Fast navigation of complex data | Ad hoc queries, mature optimizer |
| Examples | ObjectStore, db4o, Versant | PostgreSQL, Oracle, DB2 |

### The differences explained

> [!POINTS]
> - **Data access:** an OODB *navigates* from object to object by references, which is very fast; an ORDB mainly uses set-based SQL queries.
> - **Impedance mismatch:** almost none in an OODB. In an ORDB some conversion between rows and objects remains.
> - **Maturity:** ORDBs inherit years of work on optimization, security and recovery. OODB products were less mature.
> - **Market:** ORDB became common because old applications and SQL skills could still be used; OODB remained in special fields.

### Which one to choose

> [!POINTS]
> - **When to choose:** OODB for CAD, simulation and similar work; ORDB for business systems with some complex data.

### ORDBMS is not ORM

> [!POINTS]
> - **Do not confuse with ORM:** in programming, ORM means *object-relational mapping*, a tool such as Hibernate that copies objects into ordinary tables. For the data model write **ORDBMS**.

# Part C | The ODMG standard | How does a pure object database define, draw, query and program its objects?

## ODMG object model | must | 2081, 2080, 2079

> [!LINK]
> Part C is one standard, **ODMG**, with four pieces. This topic is the first piece, the **model**. ODL (2.7), OQL (2.9) and bindings (2.10) all use its terms.

> [!PLAIN] The agreed rulebook for what an object database contains, so products behave alike.

> [!KEY]
> ODMG (Object Data Management Group) is the ==standard for object databases: object model + ODL + OQL + language bindings==.

> [!WHY]
> Early object databases were all different, so a program written for one did not work with another. Relational systems had SQL as a common standard, and object systems needed the same. A group of vendors, **ODMG**, therefore agreed on the meaning of "object", "class" and "relationship", and on languages to define and query them. The object model is the base; ODL, OQL and the bindings all use its terms.

### The four parts of the ODMG standard

```mermaid
flowchart TD
  G["ODMG 3.0"] --> OM["Object model"]
  G --> D["ODL: define schema"]
  G --> Q["OQL: query"]
  G --> L["Bindings: C++, Java, Smalltalk"]
```

### Object and literal

| Object | Literal |
|---|---|
| Has an **OID** | **No** identifier |
| **Mutable** state | **Immutable** value |
| Example: an Employee | Example: the number 5, a date |

> [!POINTS]
> - **Object:** has an identity and a state that can change. It is described by its identifier, name, lifetime, structure and how it was created.
> - **Literal:** only a value, with no identity. It never changes; you replace it with another value.
> - **Lifetime:** says whether an object is transient or persistent.
> - **Atomic, structured and collection:** the three kinds of literal: a single value, a group of fields, and a group of items.

### All elements of the model in one table

| Element of the model | Meaning |
|---|---|
| **Literal kinds** | Atomic (`long`, `boolean`, `string`, `enum`), structured (`date`, `time`, `struct`), collection |
| **Collections** | `set`, `bag`, `list`, `array`, `dictionary` |
| **Attribute** | A stored property |
| **Relationship** | Binary link with an **inverse** that the system keeps consistent |
| **Operation** | Method signature, may `raise` exceptions |
| **Extent** | Named set of **all instances** of a class |
| **Key** | Attribute(s) unique within the extent |
| **Factory and database objects** | `new()`, `bind()`, `lookup()`, transactions |

### Attribute, relationship and inverse

> [!POINTS]
> - **Attribute and relationship:** an attribute describes the object itself; a relationship links it with other objects.
> - **Inverse:** the other side of a relationship. If an employee is added to a department, the system updates both sides.

### Interface and class

| | Interface | Class |
|---|---|---|
| Describes | **Behaviour** only (abstract) | **State and behaviour** |
| Can create objects? | **No** | **Yes** |
| Inherited with | `:` (many allowed) | `extends` (one only) |

```mermaid
flowchart BT
  C["class Employee"] -->|": behaviour only"| I["interface Object"]
  M["class Manager"] -->|"extends: state and behaviour"| C
```

> [!POINTS]
> - **Interface:** describes only operations, and no object can be made from it directly.
> - **Class:** describes state and operations, and objects can be made from it.

### Extent, key and factory object

> [!POINTS]
> - **Extent:** the collection of all present objects of a class, like a table's rows. Queries usually start here.
> - **Key:** one or more properties whose values are unique within the extent.
> - **Factory object:** an object used to create other objects.

### Advantages of the ODMG model

> [!POINTS]
> - **Speed of navigation:** a related object is reached directly by its identifier.
> - **Fits the programming language:** the same classes are used in the program and the database, so there is no impedance mismatch.
> - **Extensible:** any structure can be defined as a new type.
> - **Handles varied data:** pictures, sound and other non-text data can be objects.
> - **Portability:** a program following the standard can, in principle, move between products.

## Object Definition Language (ODL) | must | 2080

> [!LINK]
> 2.6 explained class, attribute, relationship, extent and key. **ODL is how you write them down.**

> [!PLAIN] How you write down the classes: the object version of CREATE TABLE.

> [!KEY]
> ODL is a ==language-independent way to define an object schema==: classes, attributes, relationships and operations. It is the object-world version of SQL's DDL.

> [!WHY]
> Before storing objects you must describe their classes, as you use CREATE TABLE before inserting rows. ODL does this. It belongs to no single programming language, so one ODL design can be used from C++, Java or Smalltalk. ODL only **describes**: it says which operations exist, but their code is written in the programming language.

### What ODL is

> [!POINTS]
> - **ODL, definition:** the language of the ODMG standard for specifying object types, meaning their attributes, relationships and operations.

General form: `attribute <type> <name>;` and `relationship <type> <name> inverse <Class>::<name>;`

### The keywords

| Keyword | Meaning |
|---|---|
| `extent` | Name of the set of all instances |
| `key` | Unique attribute |
| `attribute` | Stored property |
| `relationship … inverse` | Two-way link, kept consistent automatically |
| `set<>`, `list<>` | The "many" side |
| `extends` | Class inheritance |

### Declaring a class: extent and key

> [!POINTS]
> - **Class declaration:** gives the class name and its properties, like a table definition with behaviour added.
> - **Extent:** names the set of all objects of the class, which queries then use.
> - **Key:** says which attribute must be unique.

### Declaring what is inside: attribute, relationship, operation

> [!POINTS]
> - **Attribute:** a stored value. It can be simple, a struct, an enum (a fixed list of choices) or a collection.
> - **Relationship with inverse:** a two-way link declared in both classes. Using `set<>` shows the "many" side.
> - **Operation signature:** the name, parameters, return type and possible errors (`raises`) of a method, without its code.
> - **extends:** makes one class a subclass of another, inheriting state and behaviour.

### Full example: Department, Employee, Manager

```cpp
class Department
( extent all_departments  key dname )
{
    attribute string dname;
    relationship set<Employee> has_emps  inverse Employee::works_for;
};

class Employee
( extent all_employees  key ssn )
{
    attribute string ssn;
    attribute struct Name {string fname, string lname} name;
    attribute enum Gender {M, F} sex;
    attribute date birth_date;
    relationship Department works_for  inverse Department::has_emps;
    short age();
    void  give_raise(in float pct) raises (invalid_pct);
};

class Manager extends Employee ( extent all_managers )
{
    attribute float bonus;
};
```

### From diagram to ODL

One manager supervises many employees, and each employee has one manager.

```mermaid
classDiagram
  class Manager {
    id
    name
    phone
  }
  class Employee {
    id
    name
    start_date
  }
  Manager "1" --> "*" Employee : employees
  Employee "*" --> "1" Manager : manager
```

```cpp
class Manager  ( extent managers  key id )
{
    attribute long   id;
    attribute string name;
    attribute string phone;
    relationship set<Employee> employees  inverse Employee::manager;
};
class Employee ( extent staff  key id )
{
    attribute long   id;
    attribute string name;
    attribute date   start_date;
    relationship Manager manager  inverse Manager::employees;
};
```

> [!FIX]
> The handwritten example declares Manager and Employee as `interface`. In ODMG 3.0 an interface describes behaviour only and cannot have objects, so use **`class`**. The inverse names must also match exactly: `Employee::manager` and `Manager::employees`.

## Graphical notation for ODL schemas | imp | 2082

> [!LINK]
> 2.7 wrote the schema as text. This is the **same schema as a drawing**.

> [!PLAIN] How you draw those classes and the links between them.

> [!KEY]
> Draw **classes as boxes**, **relationships as lines** with arrowheads for cardinality, and a **different arrow for inheritance**.

> [!WHY]
> ODL text is exact but slow to read. A diagram shows at a glance which classes exist, how they are linked and which inherits from which. It does for object schemas what the ER diagram does for tables. When drawing one, do three things in order: draw the **boxes**, join them with **relationship lines**, then add the **inheritance arrows**.

### All the symbols

| What | How it is usually drawn | ODL form |
|---|---|---|
| Class | Rectangle with solid border | `class` |
| Interface | Rectangle marked «interface» | `interface` |
| Relationship, one side | **Single** arrowhead → | `relationship Department` |
| Relationship, many side | **Double** arrowhead ↠ | `relationship set<Employee>` |
| 1:1, 1:N, M:N | → ← , → ↠ , ↞ ↠ at the two ends | the pair of types |
| Class inheritance | Thick or double arrow to the superclass | `extends` |
| Interface inheritance | Dashed or plain arrow to the interface | `:` |

### Drawing classes and interfaces

> [!POINTS]
> - **Class box:** a rectangle with the class name, and if wanted its attributes and operations.
> - **Interface box:** drawn differently or marked «interface», because no objects are created from it.

### Drawing relationships

> [!POINTS]
> - **1:1 relationship:** a single arrowhead at both ends; each object is linked to one other.
> - **1:N relationship:** a single arrowhead at the "one" side and a double at the "many" side.
> - **M:N relationship:** double arrowheads at both ends.
> - **Relationship names:** write both names, such as works_for and has_emps, since each is the inverse of the other.

### Drawing inheritance

> [!POINTS]
> - **Inheritance arrow:** goes from the subclass to its superclass. Class inheritance (`extends`) and interface inheritance (`:`) use different arrows.

### Complete example

```mermaid
classDiagram
  class Person {
    <<interface>>
    age()
  }
  class Employee {
    ssn
    name
    give_raise()
  }
  class Department {
    dname
  }
  class Manager {
    bonus
  }
  Person <|.. Employee
  Employee <|-- Manager : extends
  Employee "N" -- "1" Department : works_for / has_emps
```

> [!EXAM]
> Line styles differ between textbooks and slides. Draw the figure, then ==add a small legend== saying what each symbol means. The legend is what protects your marks.

> [!POINTS]
> - **Legend:** a small key that explains the symbols, so the examiner cannot misread your notation.

## Object Query Language (OQL) | must | 2079

> [!LINK]
> ODL (2.7) defined the classes. **OQL asks questions about the objects** stored in them.

> [!PLAIN] How you ask questions: SQL-like, but you follow links with dots instead of joining.

> [!KEY]
> OQL is SQL-like **select-from-where** over objects. It ==follows relationships with dot paths instead of joins==.

> [!WHY]
> In SQL, "employees whose department is Research" needs a join, because the tables are linked only by matching numbers. In an object database the employee already **holds a link** to the department, so you follow it: `e.works_for.dname`. Read the dot as "go to". Apart from this, OQL looks almost the same as SQL.

### What OQL is

> [!POINTS]
> - **OQL, definition:** the declarative query language of the ODMG standard, similar to SQL but working on objects.
> - **Use inside programs:** OQL can be called from C++, Java or Smalltalk, and it returns objects of that language.

| OQL | SQL |
|---|---|
| Objects and collections | Tables and rows |
| Paths navigate relationships | Joins combine tables |
| Can call methods | Limited functions |
| Returns objects or literals | Returns tables |

### The features in one table

| Feature | Meaning |
|---|---|
| **Entry point** | A query starts from an extent or named object |
| **Iterator variable** | `e IN all_employees` |
| **Path expression** | `e.works_for.dname` |
| **Result types** | `bag` by default; `set` with `DISTINCT`; `list` with `ORDER BY` |
| **Methods in queries** | `e.age()` |
| **Quantifiers** | `FOR ALL`, `EXISTS` |

### Where a query starts: entry point and iterator

> [!POINTS]
> - **Entry point:** a named persistent object or an extent, where each query must begin.
> - **Iterator variable:** takes each member of a collection in turn, as `e` does in `e IN all_employees`.

### Path expressions: following links with dots

> [!POINTS]
> - **Path expression:** a chain of names joined by dots that moves through relationships. If a step leads to many objects, you need another iterator and cannot simply continue with a dot.

`cs_department.chair.rank` starts at a named object and follows one link after another.

```mermaid
flowchart LR
  N["Entry point: cs_department"] -->|".chair"| P["Faculty object"] -->|".rank"| V["'Professor'"]
  N -->|".has_faculty"| S["set of Faculty: an iterator is needed to go further"]
```

| Query | Result |
|---|---|
| `departments;` | The whole collection: `set<Department>` |
| `cs_department;` | One named Department object |
| `cs_department.chair;` | The Faculty object that is the chair |
| `cs_department.chair.rank;` | A literal: the rank |
| `cs_department.has_faculty;` | `set<Faculty>` |
| `cs_department.has_faculty.rank;` | **Not allowed:** has_faculty is a collection |

```sql
-- the correct way to go through a collection
SELECT f.rank FROM f IN cs_department.has_faculty;

-- departments in the college of Engineering
SELECT d.dname FROM d IN departments WHERE d.college = "Engineering";
```

So the simplest OQL query need not contain SELECT at all: a **name alone** is a complete query.

### Results, named queries and methods

> [!POINTS]
> - **Flexible results:** a query can return a value, an object, a collection or a nested structure built with `struct`.
> - **Named query (DEFINE):** saves a query under a name, like a view.
> - **Method calls:** operations such as `e.age()` can be used in a query.
> - **Aggregates and quantifiers:** COUNT, AVG and others work on collections. FOR ALL is true if every member satisfies the condition; EXISTS if at least one does.

### Example queries

```sql
-- names of employees in Research (path expression)
SELECT e.name.lname
FROM   e IN all_employees
WHERE  e.works_for.dname = "Research";

-- nested result built with struct
SELECT struct(dept: d.dname,
              staff: (SELECT e.name FROM e IN d.has_emps))
FROM   d IN all_departments;

-- named query (like a view)
DEFINE research_staff AS
  SELECT e FROM e IN all_employees WHERE e.works_for.dname = "Research";

-- quantifier and aggregate
SELECT d.dname FROM d IN all_departments
WHERE  FOR ALL e IN d.has_emps : e.age() > 25;

COUNT(research_staff);
```

## Language binding in ODMG | basic

> [!LINK]
> This is the last piece of ODMG. ODL and OQL belong to no programming language, so a **binding connects them to C++, Java or Smalltalk**.

> [!PLAIN] The bridge that lets C++, Java or Smalltalk code use the database directly.

> [!KEY]
> A binding lets a ==C++, Java or Smalltalk program use database objects directly==, without a mismatch between program types and stored types.

> [!WHY]
> With SQL inside Java you work with two worlds: rows from the database and objects in the program, and you copy values between them. A **language binding** removes this work. It states how ODL classes appear in a certain language, so the programmer creates, changes and queries database objects almost like ordinary ones.

### What a binding is

> [!POINTS]
> - **Language binding, definition:** the rules that map ODMG concepts (objects, relationships, collections, queries) to a particular programming language.

```mermaid
flowchart LR
  ODL["ODL schema"] --> P["Preprocessor"] --> H["Host-language classes"]
  App["Application (OML)"] --> H
  H --> L["Compile and link with ODBMS library"] --> DB[("Object database")]
```

### The parts of a binding

| Part | Role | C++ binding example |
|---|---|---|
| **ODL mapping** | Schema becomes classes | `class Employee : d_Object` |
| **OML** | Create and change objects | `new(db) Employee` |
| **OQL** | Run queries from code | `d_OQL_Query` |
| **Collections** | Library types | `d_Set<T>`, `d_List<T>` |
| **References** | Persistent pointers | `d_Ref<T>` |
| **Transactions** | Begin, commit, abort | `d_Transaction` |

> [!POINTS]
> - **ODL binding:** how the schema is written as classes of that language.
> - **OML (object manipulation language):** how objects are created, read, changed and deleted in the program.
> - **OQL binding:** how queries are sent from the program and how results return.

### C++, Java and Smalltalk bindings

| Binding | How it makes objects persistent | Special point |
|---|---|---|
| **C++** | Classes become *persistence-capable* by inheriting from a library class (`d_Object`) | Facilities to create, name, change and delete objects, and for transactions |
| **Java** | By reachability from a named object | Follows normal Java style; the language itself is not changed |
| **Smalltalk** | By reachability | Maps to Smalltalk's own collection classes, and can call OQL |

> [!POINTS]
> - **C++ binding:** adds a class library with the prefix `d_`. `d_Ref<T>` is a pointer to a persistent object.
> - **Java binding:** uses normal Java classes, with persistence by reachability.
> - **Smalltalk binding:** maps to Smalltalk's own classes and dynamic style.

Java binding uses ordinary Java classes with persistence by reachability, plus `Database.open`, `bind`, `lookup`.

### Benefit and limit

> [!POINTS]
> - **Benefit:** one type system for program and database, so there is no impedance mismatch.
> - **Limit:** some ODMG ideas do not exist in every language, so the bindings are not identical.

# Part D | Design and revise | How do you plan an object database, and which terms are easy to mix up?

## Object database conceptual design | basic

> [!LINK]
> Everything so far comes together here: start from an **EER diagram (Unit 1)** and end with an **ODL schema (2.7)**.

> [!PLAIN] Planning an object database: decide the classes, their links and what they can do.

> [!KEY]
> Like EER design, but **operations (behaviour) are part of the schema**, and relationships are references with inverses rather than foreign keys.

> [!WHY]
> The first half of the design is the same as before: find the entities and draw an EER diagram. The difference appears when you convert it. A relational designer thinks "which foreign keys and extra tables?" An object designer thinks "which references, which collections and **which operations**?" Many extra tables disappear, because an object can hold a set of values or references directly.

### How it differs from relational design

| Point | Relational design | Object design |
|---|---|---|
| Relationships | Foreign keys | Relationship properties with **inverse** |
| M:N | Extra table | `set` on both sides |
| Inheritance | Not built in | `extends` |
| Multivalued attribute | Extra table | `set` / `list` / `bag` |
| Operations | Not in schema | **Declared in the class** |

> [!POINTS]
> - **Relationships by reference:** objects store the OIDs of related objects, usually in both directions, where a table stores a foreign key.
> - **Inheritance built in:** EER subclasses become subclasses directly, with no special mapping option.
> - **Operations designed early:** methods are part of the class, so behaviour must be considered with the data.

### The stages of conceptual design

Conceptual design is the first stage of database design. Its aim is a model that is ==independent of the DBMS software and of physical details==.

```mermaid
flowchart TD
  A["1. Data analysis and requirements"] --> B["2. Modelling and normalization"]
  B --> C["3. Data model verification"]
  C -->|"problems found"| B
  C --> D["4. Distributed design, if needed"]
```

| Step | What is done | Questions or tasks |
|---|---|---|
| **1. Requirements** | Find out what information is needed | *Needs:* what information? *Users:* who? *Sources:* from where? *Constitution:* from which data elements? |
| **2. Modelling** | Turn business rules into entities or classes | Identify entities, relationships, attributes and keys; remove repetition; complete the diagram |
| **3. Verification** | Test the model against real needs | Can it answer all user views? Can it support every insert, update, delete and select? Are security and constraints covered? |
| **4. Distributed design** | Decide whether parts are stored at several sites | Which fragments go where? (Unit 4) |

For an **object** database, step 2 also asks which **operations** each class needs.

### Mapping EER to ODL: the table

| EER construct | ODL mapping |
|---|---|
| Entity type | `class` |
| Composite attribute | `struct` |
| Multivalued attribute | `set`, `bag` or `list` |
| Binary relationship | `relationship … inverse` on both classes |
| Relationship with attributes | Separate class, or `struct` inside the collection |
| Subclass | `extends` |
| Weak entity | Nested `set<struct>` in the owner |
| Union type | Interface implemented by each superclass |

### Mapping EER to ODL: the steps

```mermaid
flowchart LR
  A["1 Identify classes"] --> B["2 Attributes"] --> C["3 Relationships + inverses"] --> D["4 Inheritance"] --> E["5 Operations"] --> F["6 Extents and keys"]
```

> [!POINTS]
> 1. **Create a class for each entity type,** with an extent and key. Multivalued attributes become set, bag or list; composite ones become struct.
> 2. **Add relationships** as references in both classes, declared as inverses. Use a collection on the "many" side.
> 3. **Add operations** to each class from the needs of the application.
> 4. **Declare subclasses** with `extends`.
> 5. **Map weak entities** as ordinary classes, or as a collection of structs inside the owner.
> 6. **Map union types and n-ary relationships** separately; an n-ary relationship becomes a class with a reference to each participant.

## Which is which | must

> [!PLAIN] The pairs in this unit that are easiest to swap by mistake. Cover the middle columns and test yourself.

| Don't mix up | First one is | Second one is | Quick test |
|---|---|---|---|
| **OODB** / **ORDB** | Objects only, OQL | Tables plus object features, SQL | Is it still tables? |
| **Object** / **Literal** | Has an OID, can change | Just a value, never changes | Does it have an identity? |
| **Interface** / **Class** | Behaviour only | Data and behaviour | Can you create one? |
| **ODL** / **OQL** / **OML** | ODL **defines** the schema | OQL **asks**; OML **changes** objects | Define, ask or change? |
| **Set** / **Bag** | No duplicates | Duplicates allowed | Can 5 appear twice? |
| **List** / **Array** | Ordered, grows freely | Ordered, reached by position number | Do you use an index [i]? |
| **Naming** / **Reachability** | You give it a name | A named object points to it | Did you name it yourself? |
