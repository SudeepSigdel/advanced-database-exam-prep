## Object database concepts
def :: object database stores ==objects = state (data) + behaviour (methods)==, each with an OID
Why needed :: complex nested data; CAD, GIS, multimedia; many joins; impedance mismatch
Object :: OID; state; behaviour
OID :: system-generated; unique; immutable; independent of values
Encapsulation :: data + operations together; hidden inside; interface
Class, instance :: template; one object
Inheritance :: reuse attributes and methods
Polymorphism :: same name, different behaviour; overloading; overriding; late binding
Complex object :: objects inside objects; BLOB
Persistence :: outlives the program
Versioning :: many versions of an object
Extensibility :: new types with operations
fig :: O["Object"] --> I["OID
| OID | Primary key |
| Given by system | Chosen by designer |
| Never changes | Can be updated |
| Independent of values | Is a value |
| Unique in the database | Unique in a table |
| Basis | OODBMS | RDBMS |
| Stores | Objects | Tables |
| Data | Complex, nested | Simple values |
| Methods | In the class | In programs |
| Identity | OID | Primary key |
| Links | References | Foreign keys, joins |
| Language | OQL | SQL |
| Persistent object | Transient object |
| Outlives the program | Dies with the program |
| In the database | In memory |
pros :: complex data; no impedance mismatch; reuse; fast navigation by OID; versions; long transactions
cons :: weak standard; hard ad hoc queries; steep learning; less mature tools; weaker security; complex to build

fig :: rect P 160 55 Object-oriented
ex :: Employee object: OID #101, state (name "Ram", dept → #7, skills {"SQL", "Java"}), methods age(), give_raise().
mem :: IEIPP | I Eat Icecream, Pizza, Pasta | Identity, Encapsulation, Inheritance, Polymorphism, Persistence

## Type constructors
def :: ==operators that build complex types from simpler ones==; can be nested
| Constructor | Ordered? | Duplicates? | Example |
| Atom | – | – | 25, "Ram" |
| Struct (tuple) | Named fields | – | Name(first, last) |
| Set | No | No | {"SQL", "Java"} |
| Bag | No | Yes | {5, 5, 7} |
| List | Yes | Yes | ("a", "b", "a") |
| Array | Yes, by index | Yes | marks[5] |
| Dictionary | Key → value | Keys unique | ("KTM", 44600) |
Object triple :: (i, c, v) = OID, constructor, value
fig :: E["Employee: tuple"]
```
define type Employee:
  tuple( Fname: string;
         Address: tuple(city: string; street: string);
         Skills: set(string);
         Projects: list(Project) );
```

ex :: o1 = (i1, atom, 'Research'), o2 = (i2, set, {i5, i7}), o3 = (i3, tuple, <Dname: i1, Employees: i2>).
mem :: ASSBLAD | A Smart Student Buys Lots And Donates | Atom, Struct, Set, Bag, List, Array, Dictionary
tip :: **S**et = **s**ingle copies. **B**ag = **b**ring duplicates. **L**ist = in **l**ine. **A**rray = by **a**ddress number.

## Persistence: naming and reachability
def :: transient = dies with the program; persistent = stored; made persistent ==by naming or by reachability==
| | Naming | Reachability |
| Rule | Unique permanent name | Reachable from a persistent object |
| Who decides | Programmer | Automatic, by references |
| Used for | Few entry points | All other objects |
Entry point (root) :: named object; program starts here
Why both :: cannot name thousands; name one collection, reach the rest
Not reachable :: garbage collection
fig :: Named root: Research_Dept
```
Department *d = new Department;       // transient
database.bind(d, "Research_Dept");    // naming
d->has_emps.add(e1);                  // reachability
```

ex :: Name one object, Research_Dept. Employees e1 and e2 in it, and their addresses, become persistent by reachability.
tip :: Naming = **nameplate on the door**. Reachability = **friends of a member get in**.

## Object features in SQL (object-relational)
def :: ==SQL:1999 adds object features to tables== → ORDBMS; PostgreSQL, Oracle
User-defined type :: CREATE TYPE; structured; reusable
Typed table :: CREATE TABLE … OF type; rows = objects
Reference :: REF; -> ; like an OID; no join
Row type :: ROW(...); nested record
Collections :: ARRAY; MULTISET
Inheritance :: UNDER; types and tables
Methods :: METHOD; encapsulation; overloading
Large objects :: BLOB (images); CLOB (text)
Path expression :: p.address.city
fig :: A["Tuple or struct constructor"]
```
CREATE TYPE AddressType AS (street VARCHAR(30), city VARCHAR(20));
CREATE TYPE PersonType AS (name VARCHAR(30), address AddressType) NOT FINAL;
CREATE TYPE StudentType UNDER PersonType AS (major VARCHAR(20));
CREATE TABLE person OF PersonType (REF IS pid SYSTEM GENERATED);
```

fig :: PersonType <|-- StudentType
ex :: SELECT p.name, p.address.city FROM person p WHERE p.address.city = 'Pokhara'
mem :: TICRML | Take Indian Curry, Rice, Momo, Lassi | Types (UDT), Inheritance, Collections, References, Methods, Large objects

## OODB vs ORDB
def :: OODB = ==stores objects directly==; ORDB = ==relational + object features==
| Basis | OODB | ORDB |
| Foundation | Object model | Relational, extended |
| Stores | Objects | Tables, complex columns |
| Language | OQL | Extended SQL |
| Identity | OID | Primary key + REF |
| Links | References, inverses | Foreign keys + REF |
| Mismatch | Almost none | Some |
| Inheritance | Full | UNDER |
| Standard | ODMG | SQL |
| Strength | Fast navigation | Ad hoc queries, optimizer |
| Maturity | Less | More |
| Use | CAD, simulation | Business systems |
| Examples | ObjectStore, db4o, Versant | PostgreSQL, Oracle, DB2 |
Not ORM :: ORM = mapping tool (Hibernate); model = ORDBMS
fig :: add persistence and queries

ex :: OODB: a CAD car object holding an engine object. ORDB: a customer table with an address type and a photo BLOB.
tip :: OODB = **revolution** (new start). ORDB = **evolution** (old tables learn new tricks).

## ODMG object model
def :: ODMG = Object Data Management Group; ==standard: object model + ODL + OQL + bindings==
Object :: OID; mutable state; name; lifetime; structure
Literal :: value only; no OID; immutable; atomic, structured, collection
Attribute :: stored property
Relationship :: binary; inverse; kept consistent
Operation :: signature; raises exceptions
Extent :: all instances of a class
Key :: unique in the extent
Factory object :: creates objects; new()
Collections :: set; bag; list; array; dictionary
fig :: G["ODMG 3.0"]
| Object | Literal |
| Has OID | No identifier |
| Can change | Never changes |
| Employee | 5, a date |
| | Interface | Class |
| Describes | Behaviour only | State + behaviour |
| Creates objects | No | Yes |
| Inherited with | : (many) | extends (one) |
pros :: fast navigation; fits the language; extensible; varied data; portable
cons :: weak vendor support; standard faded; harder than SQL

fig :: C["class Employee"] -->
ex :: Object: Employee with an OID. Literal: 5, a date. Relationship: works_for, inverse has_emps. Extent: all_employees. Key: ssn.
mem :: BOOM | - | Bindings, ODL, OQL, Model
mem :: OAKER | - | Operation, Attribute, Key, Extent, Relationship

## Object Definition Language (ODL)
def :: ==language-independent way to define an object schema==; object version of DDL
Class :: name + properties
Extent :: set of all objects
Key :: unique attribute
Attribute :: simple; struct; enum; collection
Relationship :: inverse in both classes; set<> = many side
Operation :: name; parameters; return type; raises; no code
Inheritance :: extends (class); : (interface)
General form :: `attribute <type> <name>;`; `relationship <type> <name> inverse <Class>::<name>;`
fig :: Manager "1" --> "*" Employee
```
class Manager ( extent managers  key id )
{
    attribute long id;
    attribute string name;
    relationship set<Employee> employees  inverse Employee::manager;
};
class Employee ( extent staff  key id )
{
    attribute long id;
    attribute date start_date;
    relationship Manager manager  inverse Manager::employees;
    short age();
};
```

ex :: One manager has many employees: set<Employee> in Manager, single Manager in Employee, each the inverse of the other.
mem :: EK ARO | - | Extent, Key, Attribute, Relationship, Operation
tip :: That is also the **writing order**: brackets first (EK), then inside the braces (ARO).

## Graphical notation for ODL schemas
def :: ==ODL schema as a drawing==: boxes, lines, arrows
Class :: rectangle; name, attributes, operations
Interface :: rectangle marked «interface»
1:1 :: → at both ends (single arrowhead)
1:N :: single at the one side; double at the many side
M:N :: double at both ends
Relationship names :: both names; works_for / has_emps
Class inheritance :: thick arrow to the superclass; extends
Interface inheritance :: dashed arrow; :
Legend :: always add one
fig :: Person <|.. Employee

ex :: Employee ↠ works_for / has_emps → Department (N:1). Manager → Employee (extends). Employee ⇢ Person (interface).
mem :: BLAL | Boys Like Apples Lots | Boxes, Lines, Arrows, Legend
tip :: **One head = one, two heads = many.**

## Object Query Language (OQL)
def :: SQL-like ==select-from-where over objects==; dot paths instead of joins; declarative
Entry point :: extent or named object
Iterator variable :: e IN all_employees
Path expression :: e.works_for.dname; no dot through a collection
Struct :: nested result
Named query :: DEFINE … AS; like a view
Methods :: e.age()
Aggregates :: COUNT; AVG; SUM; MIN; MAX
Quantifiers :: FOR ALL; EXISTS
Result type :: bag; DISTINCT → set; ORDER BY → list
fig :: Entry point: cs_department
```
SELECT e.name FROM e IN all_employees
WHERE  e.works_for.dname = "Research";

SELECT struct(dept: d.dname, staff: (SELECT e.name FROM e IN d.has_emps))
FROM   d IN all_departments;

DEFINE research_staff AS
  SELECT e FROM e IN all_employees WHERE e.works_for.dname = "Research";
```
| OQL | SQL |
| Objects, collections | Tables, rows |
| Dot paths | Joins |
| Calls methods | Limited functions |
| Returns objects or literals | Returns tables |

ex :: cs_department.chair.rank ✓. cs_department.has_faculty.rank ✗ (collection). Correct: SELECT f.rank FROM f IN cs_department.has_faculty
mem :: PEN AIMS | - | Path expression, Entry point, Named query, Aggregates, Iterator, Methods, Struct

## Language binding in ODMG
def :: ==rules mapping ODMG concepts to C++, Java, Smalltalk==; no impedance mismatch
ODL binding :: schema → classes
OML :: create; read; change; delete objects
OQL binding :: queries from the program
C++ :: d_Object; d_Ref<T>; d_Set<T>; d_Transaction; class library
Java :: normal classes; persistence by reachability; open, bind, lookup
Smalltalk :: own collection classes; reachability
fig :: ODL["ODL schema"]
pros :: one type system; no copying; no mismatch
cons :: bindings differ; some ODMG ideas missing in a language

ex :: C++: class Employee : d_Object, d_Ref<Employee> e = new(db) Employee, d_Transaction t, t.begin(), t.commit().
mem :: CJS | Coffee, Juice, Soda | C++, Java, Smalltalk
tip :: Three parts = **define** (ODL), **modify** (OML), **query** (OQL).

## Object database conceptual design
def :: like EER design, but ==operations are in the schema== and relationships are references with inverses
| Point | Relational | Object |
| Relationship | Foreign key | Reference + inverse |
| M:N | Extra table | set on both sides |
| Inheritance | Not built in | extends |
| Multivalued | Extra table | set, bag, list |
| Operations | Not in schema | In the class |
| EER | ODL |
| Entity type | class |
| Composite | struct |
| Multivalued | set, bag, list |
| Relationship | relationship … inverse |
| Relationship with attributes | Separate class |
| Subclass | extends |
| Weak entity | set<struct> in owner |
| Union type | Interface |
| n-ary | Class with references |
Design stages :: requirements; modelling + normalization; verification; distributed design
fig :: 1 Identify classes

fig :: A["1. Data analysis
ex :: EER: EMPLOYEE works for DEPARTMENT (N:1), phones multivalued. ODL: class Employee with set<string> phones, relationship Department works_for, inverse Department::has_emps.
mem :: CARIOE | Cats And Rats In One Enclosure | Classes, Attributes, Relationships, Inheritance, Operations, Extents and keys
tip :: Design stages: **R**e**M**o**V**e**D** = Requirements, Modelling, Verification, Distributed design.
