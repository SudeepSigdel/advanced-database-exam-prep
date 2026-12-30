## Distributed database: concept and advantages
def :: ==multiple, logically interrelated databases over a computer network==; DDBMS = software; makes distribution transparent
Reliability :: running at a given moment; no single point of failure
Availability :: usable during an interval; copies elsewhere
Scalability :: horizontal = more nodes; vertical = bigger node
Partition tolerance :: works when the network splits
Two mechanisms :: distribution (fragments); replication (copies)
Two-phase commit :: prepare; commit or abort
fig :: subgraph C["Centralized"]
pros :: reliability; availability; performance (data near user, parallel); scalability; local autonomy; data sharing; fits the organization
cons :: complexity; cost; security; hard concurrency and recovery; two-phase commit; lack of standards; lack of experience

fig :: S1["Site 1 Kathmandu"]
ex :: Bank with sites in Kathmandu, Pokhara, Biratnagar. Each keeps its own customers. One site fails, others continue.
mem :: RAPSL | Ram Always Plays Songs Loudly | Reliability, Availability, Performance, Scalability, Local autonomy
mem :: CCSSE | Costly Complex Systems Scare Everyone | Cost, Complexity, Security, Standards lacking, Experience lacking

## Types of distributed database systems
def :: classified by ==homogeneity, autonomy, distribution==
Homogeneous :: same DBMS everywhere; easy; global schema
Autonomous homogeneous :: independent; exchange messages
Non-autonomous homogeneous :: central master DBMS
Heterogeneous :: different DBMSs; translation; middleware
Federated :: shared global view; high autonomy
Multidatabase :: no global schema; full autonomy
Kinds of autonomy :: design; communication; execution
Why heterogeneity is hard :: data model; query language; constraints; semantics
fig :: Homogeneous: same DBMS everywhere
| | Homogeneous | Federated | Multidatabase |
| Software | Same | May differ | May differ |
| Global schema | Yes | Shared part | None |
| Autonomy | Low | High | Full |

ex :: Homogeneous: Oracle at every branch. Heterogeneous: Oracle + MySQL after two companies merge.
mem :: HAD | - | Homogeneity, Autonomy, Distribution
tip :: **Homo** = same. **Hetero** = different. **Feder**ated = like federal states: own rules, shared part.

## Transparency
def :: ==hiding how data is distributed==; users see one database
Location :: where data is
Naming :: one name everywhere
Replication :: copies exist
Fragmentation :: table is split
Design :: how it was designed
Execution :: where the query runs
Concurrency :: other users
Failure :: site or link failed
Migration :: data moved
Performance :: how it was optimized
Network transparency :: location + naming
fig :: U["User: SELECT * FROM EMP"]
pros :: simple programs; data can move freely
cons :: complex DBMS; hides slow remote access

ex :: SELECT * FROM EMP works the same with fragments at sites A and B and a copy at site C.
mem :: LNRFDECFMP | Little Nepali Rhinos Find Delicious Eggs; Cows Find More Pasture | Location, Naming, Replication, Fragmentation, Design, Execution, Concurrency, Failure, Migration, Performance

## Data fragmentation
def :: ==splitting a relation into pieces stored where they are used==
Why :: locality; smaller scans; less traffic; parallelism; security
Horizontal :: rows; σ; rebuild ∪
Derived horizontal :: follows the parent's split; orders with customer
Vertical :: columns; π; primary key in each; rebuild ⋈
Mixed (hybrid) :: rows + columns
Completeness :: every item in some fragment
Reconstruction :: original can be rebuilt
Disjointness :: no overlap (except the key)
fig :: Horizontal: some rows
| Basis | Horizontal | Vertical |
| Splits | Rows | Columns |
| Operator | σ | π |
| Rebuild | UNION | JOIN |
| Has | All columns, some rows | Some columns + PK |
| Use when | Sites need different rows | Applications need different columns |
```
Horizontal: EMP5 = σ Dno=5 (EMP)      EMP4 = σ Dno=4 (EMP)       EMP = EMP5 ∪ EMP4
Vertical:   V1 = π Ssn, Name (EMP)    V2 = π Ssn, Salary, Dno    EMP = V1 ⋈ V2
```
pros :: data near users; small scans; parallel queries; security
cons :: slow if many fragments needed; complex; rebuild cost

fig :: H["Horizontal: σ rows"]
ex :: EMPLOYEE(Ssn, Name, Salary, Dno)
| Original rows | EMP5 (Site A) | EMP4 (Site B) |
| 1 Ram 30000 5 | ✓ |  |
| 2 Sita 40000 4 |  | ✓ |
| 3 Hari 25000 5 | ✓ |  |
| 4 Gita 50000 4 |  | ✓ |
mem :: CRD | Cut, Rebuild, Distinct | Completeness, Reconstruction, Disjointness
tip :: **H-U, V-J**: Horizontal → Union, Vertical → Join.

## Replication and allocation
def :: replication = ==keeping copies==; allocation = ==which site stores which fragment or copy==
Full :: whole database everywhere; best reads; costly updates
Partial :: some fragments copied; most common
None :: one copy each; cheap updates; low availability
Synchronous update :: all copies before commit; equal; slow
Asynchronous update :: one first, others later; fast; may differ
Schemas :: replication schema (what is copied); allocation schema (where)
Allocation depends on :: who uses it; read or update frequency; availability; storage and network cost
fig :: area 10 15 155 180 Centralized
| Strategy | Reliability | Storage | Update cost |
| Centralized | Lowest | Lowest | Low |
| Fragmented | Low | Lowest | Low |
| Complete replication | Highest | Highest | Highest |
| Selective replication | High where needed | Medium | Medium |
pros :: reliability; availability; quick response; less traffic; simple reads
cons :: more storage; update propagation; inconsistency; placement problem

fig :: subgraph Full[
ex :: Product list (mostly read) → copy at every branch. Account balance (often updated) → few copies, at the home branch.
mem :: CFCS | Cats Find Cozy Sofas | Centralized, Fragmented, Complete, Selective
tip :: **Read more → copy more. Update more → copy less.**

## Distributed database architectures
def :: four: ==parallel, client-server, peer-to-peer, federated==
Three dimensions :: distribution; autonomy; heterogeneity
1. Parallel :: one location; speed; shared memory, shared disk, shared nothing
fig :: subgraph SM["Shared memory"]
| | Shared memory | Shared disk | Shared nothing |
| Shares | Memory + disk | Disk | Network only |
| Scalability | Low | Medium | High |
2. Client-server :: presentation; application (business logic); database (SQL); HTTP; ODBC / JDBC
fig :: C["Presentation: browser"]
3. Peer-to-peer :: equal sites; one global conceptual schema; fragmentation + allocation schema; local schemas
fig :: X["External schemas (user views)"]
4. Federated :: independent databases; share a part; local → component → export → federated → external
fig :: L1["Local schema A"]
| Architecture | Key idea | Autonomy |
| Client-server | Specialized roles | Low |
| Peer-to-peer | Equal sites | Medium |
| Federated | Independent, share part | High |

ex :: Client-server: browser → web server → MySQL. Shared nothing: Hadoop cluster. Federated: hospitals sharing only patient summaries.
mem :: PCPF | Please Come, Play Football | Parallel, Client-server, Peer-to-peer, Federated
mem :: LCEFE | Lazy Cats Eat Fish Everyday | Local, Component, Export, Federated, External
mem :: DAH | - | Distribution, Autonomy, Heterogeneity

## NoSQL: introduction and features
def :: Not Only SQL; ==non-relational, distributed, horizontally scalable, flexible schema==
Why needed :: huge, fast, varied web data; RDBMS costly to scale out; availability; quick change
Horizontal scalability :: add cheap nodes
Sharding :: data split by key
Replication :: master-slave; master-master
Eventual consistency :: copies agree later
High-performance access :: hashing; range partitioning
Schema-less :: JSON; self-describing
Simple API :: CRUD; few joins
Versioning :: timestamps
BASE :: Basically Available; Soft state; Eventual consistency
ACID :: Atomicity; Consistency; Isolation; Durability
fig :: Which shard? hash of the key
| Basis | RDBMS | NoSQL |
| Schema | Fixed | Flexible |
| Scaling | Vertical | Horizontal |
| Guarantee | ACID | BASE |
| Joins | Yes | Usually no |
| Language | SQL | System specific |
| Data | Structured | Any structure |
| Examples | MySQL, Oracle | MongoDB, Redis |
pros :: scalable; available; flexible schema; fast; big and varied data; cheap hardware
cons :: weak transactions; no common language; few joins; more work for programmer; less mature

fig :: Vertical scaling: one bigger server
ex :: A social site: posts in MongoDB as JSON, sharded by user id, 3 copies. A "like" may appear 2 seconds late (eventual consistency).
mem :: HSREHSSV | He Saw Rita Eating Hot Samosas So Violently | Horizontal scaling, Sharding, Replication, Eventual consistency, High performance, Schema-less, Simple API, Versioning

## CAP theorem
def :: distributed system ==cannot guarantee C, A and P together==; at most two; Eric Brewer
Consistency :: same latest data on every node
Availability :: every request gets a response
Partition tolerance :: works when the network splits
CP :: refuses; gives up availability; bank balance; MongoDB, HBase
AP :: answers, maybe old; gives up strong consistency; cart, feeds; Cassandra, DynamoDB
CA :: no partition; single-site RDBMS
Key sentence :: partitions cannot be avoided → real choice is C or A
Note :: CAP consistency (replicas) ≠ ACID consistency (rules)
fig :: rect C 310 40 Consistency
fig :: W["Write x=2"]

ex :: x = 1 on both nodes, link breaks, x = 2 written on node 1. Read at node 2: returns 1 (AP) or refuses (CP).
tip :: **C**P = **C**orrect or closed. **A**P = **A**lways answers. Picture two shops with a **cut phone line**.

## Four categories of NoSQL systems
def :: ==document, key-value, column-based, graph==
| Type | Data model | Access | Use | Examples |
| Document | JSON documents, collections | Id or any field | Catalogs, profiles | MongoDB, CouchDB |
| Key-value | key → opaque value | get, put, delete | Cache, sessions, carts | Redis, DynamoDB, Riak |
| Column | Row key → column families, versions | Row key | Logs, time series | Bigtable, HBase, Cassandra |
| Graph | Nodes, edges, properties | Traversal, Cypher | Social network, fraud | Neo4j, Neptune |
fig :: area 10 15 155 165 Document
| Type | Pros | Cons |
| Document | Flexible, nested, rich queries | Weak joins, repeated data |
| Key-value | Fastest, simplest | No search inside the value |
| Column | Huge writes, compression | Limited queries |
| Graph | Fast relationships | Hard to shard |

fig :: R((Ram))
```
Document:   { "_id": "E1", "name": "Ram", "skills": ["SQL", "C"] }
Key-value:  E1 → "…opaque value…"
Column:     E1 → info:{name=Ram, city=KTM}  job:{title=DBA}
Graph:      (Ram)-[FRIEND]->(Sita)
```
ex :: The same employee, stored in four ways (above).
mem :: DKCG | Didi Keeps Chewing Gum | Document, Key-value, Column, Graph
tip :: File, locker, cupboard with sections, friend network.

## Big Data
def :: data ==too large, fast or varied for traditional tools==
Volume :: how much; terabytes to zettabytes
Velocity :: how fast; streams, sensors
Variety :: structured (tables); semi-structured (JSON, XML); unstructured (video)
Veracity :: trustworthiness
Value :: useful insight
Sources :: social media; IoT; web logs; mobile; science
Tools :: Hadoop; MapReduce; Spark; NoSQL; Hive
Applications :: recommendations; fraud detection; health; traffic; marketing
fig :: Volume: how much
pros :: better decisions; better processes; anomalies found; competitive advantage
cons :: storage; processing time; data quality; privacy; lack of skilled people

ex :: Volume: years of transaction logs. Velocity: card payments checked in seconds. Variety: tables, JSON, video. Veracity: noisy sensors. Value: better recommendations.
tip :: 3 V's = **how much, how fast, how mixed**. Two extra = **how true, how useful**.

## MapReduce
def :: model for ==parallel processing on a cluster==; Google, 2004; map → shuffle → reduce
Map :: (k1, v1) → list(k2, v2); you write it
Shuffle and sort :: group by key; framework
Reduce :: (k2, list(v2)) → list(k3, v3); you write it
Combiner :: adds up locally; less traffic
Partitioner :: chooses the reducer
Fault tolerance :: failed task runs again
Data locality :: code moves to data
fig :: I["Input splits"]
| Stage | Word count: deer bear river / car car river / deer car bear |
| Map | (deer,1) (bear,1) (river,1) (car,1) … |
| Shuffle | bear [1,1] · car [1,1,1] · deer [1,1] · river [1,1] |
| Reduce | bear 2 · car 3 · deer 2 · river 2 |
pros :: scales to thousands of nodes; fault tolerant; data locality; simple code
cons :: batch only; much disk I/O; poor for iterative jobs; not real time

```
map(doc, text):        for each word w: emit(w, 1)
reduce(word, counts):  emit(word, sum(counts))
```
ex :: Votes of a country: each centre counts (map), group by candidate (shuffle), total per candidate (reduce).
mem :: IMSRO | I Make Sweet Rasgulla Often | Input split, Map, Shuffle, Reduce, Output

## Hadoop
def :: open-source framework; ==HDFS (storage) + YARN (resources) + MapReduce (processing)==; commodity machines
HDFS :: 128 MB blocks; 3 copies; write once, read many
NameNode :: master; metadata; block locations
DataNode :: worker; stores blocks; heartbeat
Secondary NameNode :: checkpoints; not a standby
YARN :: ResourceManager; NodeManager
Common :: shared libraries
Ecosystem :: Hive (SQL); Pig (scripts); HBase (NoSQL); Sqoop (RDBMS transfer); ZooKeeper (coordination); Spark (in-memory)
fig :: NameNode: metadata
fig :: HDFS: stores blocks on many machines
pros :: low cost; scalable; fault tolerant; any data type
cons :: many small files; slow answers; frequent updates; batch

ex :: 300 MB file → blocks of 128 + 128 + 44 MB, 3 copies each = 9 stored blocks on different DataNodes.
mem :: HYM | - | HDFS, YARN, MapReduce
tip :: **Store, Manage, Compute.** **Name**Node knows the **names**; **Data**Node holds the **data**.
