**Unit map:** why objects → object concepts → persistence → objects inside SQL → the ODMG standard (model, ODL, OQL, bindings) → design.

```mermaid
flowchart LR
  A["Object concepts"] --> B["SQL with objects (ORDB)"]
  A --> C["ODMG standard (OODB)"]
  C --> M["Object model"]
  C --> D["ODL"]
  C --> Q["OQL"]
  C --> L["Language bindings"]
```

## Object database concepts | must | 2081, 2080, 2079

> [!PLAIN] Store things the way a Java or C++ program sees them: objects with data and actions, not flat rows.

> [!KEY]
> An object database stores ==objects = state (data) + behaviour (methods)==, each with a permanent **identity (OID)**.

**Why:** CAD, GIS and multimedia have complex, nested data. Flat tables need many joins, and there is an **impedance mismatch** between tables and programming-language objects.

```mermaid
flowchart TD
  O["Object"] --> I["OID: identity"]
  O --> S["State: attributes and relationships"]
  O --> B["Behaviour: methods"]
  S --> T["Built with type constructors"]
```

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

> [!EXAMPLE]
> `Employee` object: OID `#101`; state = (name "Ram", dept → `#7`, skills {"SQL","Java"}); methods `age()`, `give_raise()`.

| OID | Primary key |
|---|---|
| Given by the **system** | Chosen by the **designer** |
| **Never** changes | Value can be updated |
| Independent of values | Is a value |
| Unique across the database | Unique within one table |

| Advantages | Disadvantages |
|---|---|
| Handles complex data | Weak standard, ODMG faded |
| No impedance mismatch | Harder ad hoc queries and optimization |
| Reuse through inheritance | Steeper learning curve |
| Fast navigation by OID | Less mature tools |

> [!REMEMBER]
> **"I-E-I-P-P"**: Identity, Encapsulation, Inheritance, Polymorphism, Persistence are the five words an examiner looks for.

## Type constructors | must | 2081

> [!PLAIN] Building blocks for making big data shapes out of small values: records, sets, lists.

> [!KEY]
> Type constructors are ==operators that build complex types from simpler ones==, and they can be **nested** to any depth.

| Constructor | Ordered? | Duplicates? | Example |
|---|---|---|---|
| **Atom** | single value | – | `25`, `"Ram"` |
| **Struct (tuple)** | named fields | – | `Name(first, last)` |
| **Set** | No | **No** | `{"SQL","Java"}` |
| **Bag (multiset)** | No | **Yes** | `{5,5,7}` |
| **List** | **Yes** | Yes | `("a","b","a")` |
| **Array** | **Yes, indexed** | Yes | `marks[5]` |
| **Dictionary** | key → value | keys unique | `("KTM", 44600)` |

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

> [!EXAMPLE]
> In the textbook (Elmasri and Navathe) an object is a triple **(i, c, v)**: OID, constructor, value.
> `o1 = (i1, atom, 'Research')`, `o2 = (i2, set, {i5, i7})`, `o3 = (i3, tuple, <Dname: i1, Employees: i2>)`

> [!REMEMBER]
> **A-S-S-B-L-A**: Atom, Struct, Set, Bag, List, Array.

## Persistence: naming and reachability | imp | 2082

> [!PLAIN] How an object survives after the program ends: give it a name, or link it to something that has one.

> [!KEY]
> A **transient** object dies with the program; a **persistent** one is stored. An object becomes persistent ==by naming or by reachability==.

```mermaid
flowchart LR
  N["Named root: Research_Dept"] --> E1["e1: persistent"]
  N --> E2["e2: persistent"]
  E1 --> A["Address: persistent"]
  X["x: nobody refers to it"]:::t
  classDef t stroke-dasharray:5 5
```

| | Naming | Reachability |
|---|---|---|
| Rule | Give the object a **unique name** | Persistent if **reachable from a persistent object** |
| Who decides | Programmer, explicitly | Automatic, through references |
| Used for | A few **entry points** | All the other objects |

```cpp
Department *d = new Department;        // transient
database.bind(d, "Research_Dept");     // persistent by naming
d->has_emps.add(e1);                   // e1 persistent by reachability
```

> [!REMEMBER]
> Naming = a **nameplate** on the door. Reachability = **friends of a member get in**.

## Object features in SQL (object-relational) | must | 2080, 2079

> [!PLAIN] Keep SQL and tables, and let columns and rows behave a bit like objects.

> [!KEY]
> Instead of replacing SQL, ==SQL:1999 and later add object features to relational tables== → **ORDBMS**.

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

```sql
CREATE TYPE AddressType AS (street VARCHAR(30), city VARCHAR(20));

CREATE TYPE PersonType AS (name VARCHAR(30), address AddressType) NOT FINAL;
CREATE TYPE StudentType UNDER PersonType AS (major VARCHAR(20), marks INTEGER ARRAY[5]);

CREATE TABLE person  OF PersonType (REF IS pid SYSTEM GENERATED);
CREATE TABLE student OF StudentType UNDER person;

SELECT p.name, p.address.city FROM person p WHERE p.address.city = 'Pokhara';
```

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

## OODB vs ORDB | must | 2080

> [!PLAIN] A new object-only database against an old table database that learned object tricks.

> [!KEY]
> **OODB** starts from objects (a new model). **ORDB** starts from tables and adds objects (an extension).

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

> [!REMEMBER]
> OODB = **revolution**. ORDB = **evolution**.

## ODMG object model | must | 2081, 2080, 2079

> [!PLAIN] The agreed rulebook for what an object database contains, so products behave alike.

> [!KEY]
> ODMG (Object Data Management Group) is the ==standard for object databases: object model + ODL + OQL + language bindings==.

```mermaid
flowchart TD
  G["ODMG 3.0"] --> OM["Object model"]
  G --> D["ODL: define schema"]
  G --> Q["OQL: query"]
  G --> L["Bindings: C++, Java, Smalltalk"]
```

| Object | Literal |
|---|---|
| Has an **OID** | **No** identifier |
| **Mutable** state | **Immutable** value |
| Example: an Employee | Example: the number 5, a date |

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

## Object Definition Language (ODL) | must | 2080

> [!PLAIN] How you write down the classes: the object version of CREATE TABLE.

> [!KEY]
> ODL is a ==language-independent way to define an object schema==: classes, attributes, relationships and operations. It is the object-world version of SQL's DDL.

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

| Keyword | Meaning |
|---|---|
| `extent` | Name of the set of all instances |
| `key` | Unique attribute |
| `attribute` | Stored property |
| `relationship … inverse` | Two-way link, kept consistent automatically |
| `set<>`, `list<>` | The "many" side |
| `extends` | Class inheritance |

## Graphical notation for ODL schemas | imp | 2082

> [!PLAIN] How you draw those classes and the links between them.

> [!KEY]
> Draw **classes as boxes**, **relationships as lines** with arrowheads for cardinality, and a **different arrow for inheritance**.

| What | How it is usually drawn | ODL form |
|---|---|---|
| Class | Rectangle with solid border | `class` |
| Interface | Rectangle marked «interface» | `interface` |
| Relationship, one side | **Single** arrowhead → | `relationship Department` |
| Relationship, many side | **Double** arrowhead ↠ | `relationship set<Employee>` |
| 1:1, 1:N, M:N | → ← , → ↠ , ↞ ↠ at the two ends | the pair of types |
| Class inheritance | Thick or double arrow to the superclass | `extends` |
| Interface inheritance | Dashed or plain arrow to the interface | `:` |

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

## Object Query Language (OQL) | must | 2079

> [!PLAIN] How you ask questions: SQL-like, but you follow links with dots instead of joining.

> [!KEY]
> OQL is SQL-like **select-from-where** over objects. It ==follows relationships with dot paths instead of joins==.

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

| Feature | Meaning |
|---|---|
| **Entry point** | A query starts from an extent or named object |
| **Iterator variable** | `e IN all_employees` |
| **Path expression** | `e.works_for.dname` |
| **Result types** | `bag` by default; `set` with `DISTINCT`; `list` with `ORDER BY` |
| **Methods in queries** | `e.age()` |
| **Quantifiers** | `FOR ALL`, `EXISTS` |

| OQL | SQL |
|---|---|
| Objects and collections | Tables and rows |
| Paths navigate relationships | Joins combine tables |
| Can call methods | Limited functions |
| Returns objects or literals | Returns tables |

## Language binding in ODMG | basic

> [!PLAIN] The bridge that lets C++, Java or Smalltalk code use the database directly.

> [!KEY]
> A binding lets a ==C++, Java or Smalltalk program use database objects directly==, without a mismatch between program types and stored types.

```mermaid
flowchart LR
  ODL["ODL schema"] --> P["Preprocessor"] --> H["Host-language classes"]
  App["Application (OML)"] --> H
  H --> L["Compile and link with ODBMS library"] --> DB[("Object database")]
```

| Part | Role | C++ binding example |
|---|---|---|
| **ODL mapping** | Schema becomes classes | `class Employee : d_Object` |
| **OML** | Create and change objects | `new(db) Employee` |
| **OQL** | Run queries from code | `d_OQL_Query` |
| **Collections** | Library types | `d_Set<T>`, `d_List<T>` |
| **References** | Persistent pointers | `d_Ref<T>` |
| **Transactions** | Begin, commit, abort | `d_Transaction` |

Java binding uses ordinary Java classes with persistence by reachability, plus `Database.open`, `bind`, `lookup`.

## Object database conceptual design | basic

> [!PLAIN] Planning an object database: decide the classes, their links and what they can do.

> [!KEY]
> Like EER design, but **operations (behaviour) are part of the schema**, and relationships are references with inverses rather than foreign keys.

| Point | Relational design | Object design |
|---|---|---|
| Relationships | Foreign keys | Relationship properties with **inverse** |
| M:N | Extra table | `set` on both sides |
| Inheritance | Not built in | `extends` |
| Multivalued attribute | Extra table | `set` / `list` / `bag` |
| Operations | Not in schema | **Declared in the class** |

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

```mermaid
flowchart LR
  A["1 Identify classes"] --> B["2 Attributes"] --> C["3 Relationships + inverses"] --> D["4 Inheritance"] --> E["5 Operations"] --> F["6 Extents and keys"]
```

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
