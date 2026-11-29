# Flashcards — Term → Definition

## Unit 1
| Term | Definition |
|---|---|
| **EER model** | ER + subclass/superclass, inheritance, specialization/generalization, constraints, union types, aggregation |
| **Superclass / Subclass** | General entity type / specific, meaningful subgroup (is-a) |
| **Inheritance** | Subclass gets all attributes & relationships of superclass |
| **Specialization** | Top-down definition of subclasses |
| **Generalization** | Bottom-up merging into a superclass |
| **Disjoint (d)** | Entity in at most one subclass |
| **Overlapping (o)** | Entity may be in several subclasses |
| **Total** (double line) | Every superclass entity is in ≥1 subclass |
| **Partial** (single line) | Entity may be in none |
| **Predicate-defined** | Subclass membership by condition on attribute |
| **User-defined** | Membership assigned by user |
| **Shared subclass** | Subclass of several superclasses (multiple inheritance); member in ALL |
| **Union type / category** | Subclass of union of superclasses; member in ONE |
| **Aggregation** | Relationship + entities treated as one higher-level entity (part-of) |
| **Mapping 8A** | Superclass relation + subclass relations (PK shared) — works for all |
| **Mapping 8B** | Subclass relations only (total + disjoint) |
| **Mapping 8C** | Single relation + type attribute (disjoint) |
| **Mapping 8D** | Single relation + Boolean flags (overlapping) |
| **Hashing** | Computing record address from key via h(K) |
| **Collision** | Two keys → same bucket |
| **Extendible hashing** | Dynamic hashing with directory of 2^d pointers; buckets split |
| **Linear hashing** | Dynamic hashing; splits buckets in order, no directory |
| **Index** | Auxiliary (key, pointer) structure for fast access |
| **Primary index** | Sparse index on ordering key field |
| **Clustering index** | Index on ordering non-key field |
| **Secondary index** | Dense index on non-ordering field |
| **Multilevel index** | Index on index; cost t+1 |
| **B+-tree** | Balanced tree, data pointers only at linked leaves |
| **Primary file organization** | How records are physically placed: heap/sorted/hashed |
| **bfr** | Blocking factor = ⌊B/R⌋ |

## Unit 2
| Term | Definition |
|---|---|
| **OID** | Unique, immutable, system-generated object identifier |
| **Encapsulation** | Data + operations bundled; internals hidden |
| **Polymorphism** | Same operation name, different behaviour by type |
| **Type constructor** | Operator to build complex types (atom, struct, set, bag, list, array) |
| **Persistent object** | Stored permanently in DB |
| **Transient object** | Exists only during program execution |
| **Naming** | Persistence by giving a unique name (entry point) |
| **Reachability** | Persistence because reachable from a persistent object |
| **ODMG** | Object Data Management Group — standard object model, ODL, OQL, bindings |
| **ODL** | Object Definition Language for schemas |
| **OQL** | SQL-like Object Query Language with path expressions |
| **Extent** | Set of all current instances of a class |
| **Literal** | Value without OID, immutable |
| **Interface** | Abstract behaviour; not instantiable |
| **UDT** | User-defined type in SQL:1999 |
| **REF** | Reference (OID) to a row |
| **UNDER** | SQL keyword for type/table inheritance |
| **ORDB** | Relational DB extended with object features |
| **OODB** | DB built on pure object model |

## Unit 3
| Term | Definition |
|---|---|
| **Query processing** | Entire activity from SQL to result |
| **Query optimization** | Choosing the most efficient execution plan |
| **Query tree** | Tree: leaves = relations, nodes = algebra operations |
| **Query graph** | Graph of relations (nodes) and conditions (edges); no order |
| **Heuristic optimization** | Rule-based tree transformation (select/project early, join late) |
| **Cost-based optimization** | Choose plan with minimum estimated cost using catalog statistics |
| **Query block** | One SELECT-FROM-WHERE(-GROUP BY-HAVING) unit |
| **Execution plan** | Final chosen sequence of physical operations |
| **Selectivity (sl)** | Fraction of records satisfying a condition |
| **Pipelining** | Passing tuples directly to next operator |
| **Materialization** | Storing intermediate results on disk |
| **Left-deep tree** | Join tree whose right operand is always a base relation |
| **Nested-loop join** | For each outer block, scan inner relation |
| **Sort-merge join** | Sort both on join attribute and merge |
| **Hash join** | Partition by hash of join attribute, then match |

## Unit 4
| Term | Definition |
|---|---|
| **DDB** | Logically related databases on a computer network |
| **DDBMS** | Software managing a DDB with transparency |
| **Transparency** | Hiding distribution details from users |
| **Location transparency** | User needn't know where data is |
| **Fragmentation** | Splitting a relation into pieces stored at sites |
| **Horizontal fragmentation** | Subset of rows (σ); rebuild by UNION |
| **Vertical fragmentation** | Subset of columns + PK (π); rebuild by JOIN |
| **Mixed fragmentation** | Horizontal + vertical |
| **Replication** | Storing copies at multiple sites |
| **Allocation** | Assigning fragments/replicas to sites |
| **Homogeneous DDBS** | Same DBMS at all sites |
| **Heterogeneous DDBS** | Different DBMSs |
| **Federated DB** | Autonomous DBs with a federated (global) schema |
| **Multidatabase** | Autonomous DBs, no global schema |
| **Shared-nothing** | Each node own CPU, memory, disk |
| **NoSQL** | Not Only SQL; non-relational, scalable, flexible-schema DBs |
| **Sharding** | Horizontal partitioning of data across nodes |
| **CAP** | Choose ≤2 of Consistency, Availability, Partition tolerance |
| **Consistency** | All nodes see latest data |
| **Availability** | Every request gets a response |
| **Partition tolerance** | Works despite network partition |
| **BASE** | Basically Available, Soft state, Eventual consistency |
| **Eventual consistency** | Replicas converge if no new updates |
| **Document store** | JSON documents (MongoDB) |
| **Key-value store** | key→value (Redis) |
| **Column family store** | Column families (Cassandra, HBase) |
| **Graph DB** | Nodes + edges (Neo4j) |
| **Big Data** | Data too large/fast/varied for traditional tools |
| **3 V's** | Volume, Velocity, Variety |
| **MapReduce** | Parallel programming model: map → shuffle → reduce |
| **Hadoop** | Open-source framework: HDFS + YARN + MapReduce |
| **HDFS** | Distributed file system: 128 MB blocks, replication 3 |
| **NameNode** | Master storing HDFS metadata |
| **DataNode** | Stores HDFS blocks |

## Unit 5
| Term | Definition |
|---|---|
| **Active database** | DBMS with event-driven rules |
| **ECA** | Event–Condition–Action |
| **Trigger** | Stored rule auto-fired by DB event |
| **Row-level trigger** | Fires per affected row (FOR EACH ROW) |
| **OLD / NEW** | Before / after values in trigger |
| **Temporal DB** | Stores time-varying data |
| **Valid time** | When fact is true in reality |
| **Transaction time** | When fact is stored in DB |
| **Bitemporal** | Both valid and transaction time |
| **Spatial DB** | DB for geometric data with spatial operators/indexes |
| **R-tree** | Spatial index of nested MBRs |
| **GIS** | Geographic Information System |
| **Multimedia DB** | Stores text, image, audio, video |
| **Content-based retrieval** | Query by features (colour, shape, pitch) |
| **Deductive DB** | Facts + rules + inference engine |
| **Datalog** | Logic-based database query/rule language |
| **EDB / IDB** | Extensional (facts) / Intensional (rules) database |
| **Information retrieval** | Finding relevant documents for a query |
| **Inverted index** | term → documents list |
| **TF-IDF** | Term weight = tf × log(N/df) |
| **Precision** | Relevant retrieved / retrieved |
| **Recall** | Relevant retrieved / all relevant |
| **PageRank** | Link-based importance ranking |
| **Web crawler** | Program that fetches web pages for indexing |
