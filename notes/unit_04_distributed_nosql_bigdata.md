**Unit map:** three parts. **A** distributed databases → **B** NoSQL and CAP → **C** Big Data, MapReduce, Hadoop. This is the biggest unit (12 hours).

```mermaid
flowchart LR
  A["A. Distributed DB"] --> B["B. NoSQL"] --> C["C. Big Data"]
```

## Distributed database: concept and advantages | must | 2080, 2079

> [!PLAIN] One database, physically spread over computers in different places.

> [!KEY]
> A DDB is ==a collection of multiple, logically interrelated databases spread over a computer network==. A **DDBMS** manages it and makes the distribution **transparent**.

```mermaid
flowchart TD
  U1["User"] --> S1["Site 1 Kathmandu"]
  U2["User"] --> S3["Site 3 Biratnagar"]
  S1 <--> N(("Network"))
  S2["Site 2 Pokhara"] <--> N
  S3 <--> N
```

| Advantage | In one line |
|---|---|
| **Availability** | Data stays usable if one site fails |
| **Reliability** | No single point of failure |
| **Scalability / easy expansion** | Add sites without redesign |
| **Performance** | Data near users; queries run in parallel |
| **Local autonomy** | Each site controls its own data |
| **Data sharing** | One logical database for everyone |

| Term | Meaning |
|---|---|
| **Reliability** | Probability the system is **running at a given moment** |
| **Availability** | Probability it is **continuously usable during an interval** |
| **Scalability** | Ability to grow: **horizontal** (more nodes) or **vertical** (bigger node) |
| **Partition tolerance** | Keeps working when the network splits |

**Disadvantages:** complex design, higher cost, more security risk, harder concurrency control, recovery and commit (two-phase commit), expensive distributed queries.

> [!REMEMBER]
> Benefits = **"RAPS-L"**: Reliability, Availability, Performance, Scalability, Local autonomy.

## Types of distributed database systems | basic

> [!PLAIN] Are all the sites the same software, and how independent is each one?

> [!KEY]
> Classified by ==homogeneity, autonomy and distribution==.

```mermaid
flowchart TD
  D["Distributed DB systems"] --> Ho["Homogeneous: same DBMS everywhere"]
  D --> He["Heterogeneous: different DBMSs"]
  He --> F["Federated: has a global or shared schema"]
  He --> M["Multidatabase: no global schema"]
```

| | Homogeneous | Federated | Multidatabase |
|---|---|---|---|
| Software | Same | May differ | May differ |
| Global schema | Yes | Federated (shared part) | None; built when needed |
| Local autonomy | Low | High | Full |
| Difficulty | Easiest | Hard: translation | Hardest for users |

## Transparency | must | 2082, 2080

> [!PLAIN] The user should not notice that the data is spread around.

> [!KEY]
> Transparency means ==hiding how data is distributed==, so users see one ordinary database.

```mermaid
flowchart LR
  U["User: SELECT * FROM EMP"] --> D["DDBMS hides location, copies, fragments"]
  D --> A[("EMP fragment 1, Site A")]
  D --> B[("EMP fragment 2, Site B")]
  D --> C[("Replica, Site C")]
```

| Type | What the user need not know |
|---|---|
| **Location** | Where the data is stored |
| **Naming** | Site-specific names; one name works everywhere |
| **Replication** | That copies exist |
| **Fragmentation** | That the table is split (horizontally or vertically) |
| **Design** | How data was fragmented and allocated |
| **Execution** | At which site the query runs |
| **Concurrency** | That others are running at the same time |
| **Failure** | That a site or link failed |
| **Migration** | That data moved to another site |
| **Performance** | How the query was optimized across sites |

Location and naming together are called **distribution (network) transparency**, also **data organization** transparency.

> [!REMEMBER]
> **"L-N-R-F"** first (Location, Naming, Replication, Fragmentation), then Design, Execution, and the system-level ones.

## Data fragmentation | must | 2081, 2080, 2079

> [!PLAIN] Cut a table into pieces and keep each piece where it is used.

> [!KEY]
> Fragmentation ==splits a relation into pieces stored where they are used==: **horizontal** (rows), **vertical** (columns), **mixed** (both).

**Why:** locality, smaller scans, less network traffic, parallelism, security.

```mermaid
flowchart TD
  F["Fragmentation"] --> H["Horizontal: σ rows"]
  F --> V["Vertical: π columns"]
  F --> M["Mixed: both"]
  H --> D["Derived horizontal: follow the parent's split"]
```

**Original EMPLOYEE**

| Ssn | Name | Salary | Dno |
|---|---|---|---|
| 1 | Ram | 30000 | 5 |
| 2 | Sita | 40000 | 4 |
| 3 | Hari | 25000 | 5 |
| 4 | Gita | 50000 | 4 |

**Horizontal:** `EMP5 = σ Dno=5`, `EMP4 = σ Dno=4`. Rebuild: **EMP5 ∪ EMP4**.

| EMP5 (Site A) | EMP4 (Site B) |
|---|---|
| (1, Ram, 30000, 5), (3, Hari, 25000, 5) | (2, Sita, 40000, 4), (4, Gita, 50000, 4) |

**Vertical:** `V1 = π Ssn, Name`, `V2 = π Ssn, Salary, Dno`. Rebuild: **V1 ⋈ V2** on Ssn.

| V1 (personal) | V2 (payroll) |
|---|---|
| Ssn, Name | **Ssn**, Salary, Dno |

| Basis | Horizontal | Vertical |
|---|---|---|
| Splits | Rows | Columns |
| Operator | σ selection | π projection |
| Rebuild with | **UNION** | **JOIN** |
| Each fragment has | All columns, some rows | Some columns **+ primary key** |
| Use when | Sites use different groups of rows | Applications use different columns |

| Correctness rule | Meaning |
|---|---|
| **Completeness** | Every data item is in some fragment |
| **Reconstruction** | The original can be rebuilt exactly |
| **Disjointness** | No overlap (except the key in vertical) |

> [!TRAP]
> Leaving the **primary key** out of a vertical fragment. Then the table cannot be rebuilt.

## Replication and allocation | must | 2082

> [!PLAIN] Replication: how many copies. Allocation: where each piece or copy goes.

> [!KEY]
> **Replication** = keeping copies. **Allocation** = ==deciding which site stores which fragment or copy==.

| | No replication | Partial | Full |
|---|---|---|---|
| Copies | One per fragment | Some fragments copied | Whole DB at every site |
| Availability | Low | Medium | **Highest** |
| Read speed | Low for remote | Good | **Best** |
| Update cost | **Lowest** | Medium | Highest |
| Storage | Lowest | Medium | Highest |

```mermaid
flowchart LR
  subgraph Full["Full replication"]
    A1["Site 1: A B C"]
    A2["Site 2: A B C"]
  end
  subgraph Part["Partial"]
    B1["Site 1: A B"]
    B2["Site 2: B C"]
  end
  subgraph None["No replication"]
    C1["Site 1: A"]
    C2["Site 2: B C"]
  end
```

| Allocation decision depends on | Example question |
|---|---|
| Who uses the data, and where | Which site asks most? |
| Read vs update frequency | Mostly reads → replicate |
| Availability needs | Must it survive a site failure? |
| Storage and network cost | Is the link slow or expensive? |

The **replication schema** describes which fragments are copied; the **allocation schema** says where each one is.

> [!REMEMBER]
> **Read-heavy → replicate more. Update-heavy → replicate less.**

## Distributed database architectures | must | 2082, 2081

> [!PLAIN] The wiring plan: who holds the data, who does the work, who talks to whom.

> [!KEY]
> Four views to know: ==parallel, client-server, peer-to-peer (pure distributed) and federated==.

### 1. Parallel architectures (one location, built for speed)

```mermaid
flowchart LR
  subgraph SM["Shared memory"]
    P1["CPU"] --- M["Memory + disk"]
    P2["CPU"] --- M
  end
  subgraph SD["Shared disk"]
    A1["CPU + memory"] --- K["Disks"]
    A2["CPU + memory"] --- K
  end
  subgraph SN["Shared nothing"]
    B1["CPU + memory + disk"] --- B2["CPU + memory + disk"]
  end
```

| | Shared memory | Shared disk | Shared nothing |
|---|---|---|---|
| Shares | Memory and disk | Disk | Only the network |
| Scalability | Low | Medium | **High** |

### 2. Client-server (three-tier)

```mermaid
flowchart LR
  C["Presentation: browser"] <--> A["Application server: business logic"] <--> D[("Database server: SQL, transactions")]
```

### 3. Peer-to-peer schema architecture

```mermaid
flowchart TD
  X["External schemas (user views)"] --> G["Global conceptual schema"]
  G --> F["Fragmentation and allocation schema"]
  F --> L1["Local conceptual schema, site 1"] --> I1["Local internal schema, site 1"]
  F --> L2["Local conceptual schema, site 2"] --> I2["Local internal schema, site 2"]
```

Components: the **global query compiler** and **optimizer** plan the query; the **global transaction manager** coordinates sites; each site has its own **local** query processor, transaction manager and recovery manager.

### 4. Federated five-level schema architecture

```mermaid
flowchart BT
  L1["Local schema A"] --> C1["Component schema A"] --> E1["Export schema A"] --> F["Federated schema"]
  L2["Local schema B"] --> C2["Component schema B"] --> E2["Export schema B"] --> F
  F --> X["External schemas"]
```

| Schema | Meaning |
|---|---|
| Local | The site's own conceptual schema |
| Component | Local schema translated to a **common data model** |
| Export | The part the site agrees to share |
| Federated | Integration of all export schemas |
| External | A user group's view |

| Architecture | Key idea | Autonomy |
|---|---|---|
| Client-server | Specialized clients and servers | Low |
| Peer-to-peer | Equal sites, one global schema | Medium |
| Federated | Independent databases share part | High |

## NoSQL: introduction and features | must | 2082, 2080, 2079

> [!PLAIN] Databases built to grow by adding ordinary machines, with looser rules than SQL tables.

> [!KEY]
> NoSQL (**Not Only SQL**) systems are ==non-relational, distributed, horizontally scalable, with flexible schemas==.

**Why needed:** huge, fast, varied web data; relational systems are costly to scale out; applications need availability and quick change.

| Characteristic | Meaning |
|---|---|
| **Horizontal scalability** | Add cheap nodes |
| **Sharding** | Data partitioned across nodes |
| **Replication** | Copies for availability (master-slave or master-master) |
| **Eventual consistency** | Copies agree after a short delay |
| **High-performance access** | By key, using hashing or range partitioning |
| **Schema-less** | Self-describing data such as JSON |
| **Simple query APIs** | CRUD (create, read, update, delete); few joins |
| **Versioning** | Timestamped versions |

```mermaid
flowchart LR
  A["Vertical scaling: one bigger server"] --> B["Limit and high cost"]
  C["Horizontal scaling: many servers"] --> D["Shards + replicas"]
```

| Basis | RDBMS | NoSQL |
|---|---|---|
| Schema | Fixed | Flexible |
| Scaling | Mainly vertical | **Horizontal** |
| Guarantees | **ACID** | **BASE** |
| Joins | Yes | Usually no |
| Language | SQL | System specific |
| Best for | Transactions | Big, varied web data |

| ACID | BASE |
|---|---|
| Atomicity | Basically Available |
| Consistency | Soft state |
| Isolation | Eventual consistency |
| Durability | |

> [!TRAP]
> "NoSQL means no SQL." It means **Not Only SQL**.

## CAP theorem | must | 2082, 2081, 2079

> [!PLAIN] When the network breaks between two copies, you must choose: answer with maybe-old data, or do not answer.

> [!KEY]
> A distributed data system ==cannot guarantee Consistency, Availability and Partition tolerance all at once==; at most two (Eric Brewer).

| Letter | Meaning |
|---|---|
| **C** | Every node shows the **same, latest** data |
| **A** | Every request gets a **response** (success or a clear failure, no hanging) |
| **P** | The system **keeps working** when the network is split |

```eer
canvas 620 300
rect C 310 40 Consistency
rect A 90 250 Availability
rect P 530 250 Partition tolerance
line C A
line C P
line A P
text 130 140 CA: single-site RDBMS
text 495 140 CP: MongoDB, HBase
text 310 275 AP: Cassandra, DynamoDB
```

```mermaid
flowchart LR
  W["Write x=2"] --> N1["Node 1: x=2"]
  N1 -.-x N2["Node 2: x=1"]
  R["Read x"] --> N2
  N2 --> Q{"Link is broken"}
  Q -->|"answer anyway"| AP["Stale value: AP"]
  Q -->|"refuse or wait"| CP["No answer: CP"]
```

| Choice | Gives up | Typical use |
|---|---|---|
| **CP** | Availability | Banking, stock levels |
| **AP** | Strong consistency | Social feeds, carts |
| **CA** | Partition tolerance | Not realistic once truly distributed |

> [!EXAM]
> Add one line: ==since network partitions cannot be avoided, the real choice is C or A during a partition==. Also note that CAP's "consistency" means replica consistency, not ACID's C.

## Four categories of NoSQL systems | imp

> [!PLAIN] Four shapes of storage: documents, a big dictionary, column groups, and a network of dots and lines.

> [!KEY]
> ==Document, key-value, column-based, graph==. All four are named in the syllabus.

```mermaid
flowchart TD
  N["NoSQL"] --> D["Document: MongoDB, CouchDB"]
  N --> K["Key-value: DynamoDB, Redis"]
  N --> C["Column: Bigtable, HBase, Cassandra"]
  N --> G["Graph: Neo4j"]
```

| Type | Data model | Access by | Best for |
|---|---|---|---|
| **Document** | Collections of JSON documents | Id or any field | Catalogs, profiles, content |
| **Key-value** | key → opaque value | `get`, `put`, `delete` | Caching, sessions, carts |
| **Column** | Row key → column families → columns, versioned | Row key | Logs, time series, analytics |
| **Graph** | Nodes and edges with properties | Traversal (Cypher) | Social networks, fraud, routes |

```json
{ "_id": "E1", "name": "Ram",
  "projects": [ { "pname": "X", "hours": 10 } ] }
```

```mermaid
flowchart LR
  R((Ram)) -->|FRIEND| S((Sita))
  R -->|WORKS_ON| P((Project X))
  S -->|WORKS_ON| P
```

| Column store row | family `info` | family `job` |
|---|---|---|
| row key `E1` | name=Ram, city=KTM | title=DBA |
| row key `E2` | name=Sita | title=Dev, grade=7 |

## Big Data | must | 2081, 2080

> [!PLAIN] Data so large, fast or mixed that ordinary tools cannot cope.

> [!KEY]
> Data ==too large, fast or varied for traditional tools== to capture, store and analyze. The **3 V's** are Volume, Velocity, Variety.

```mermaid
flowchart TD
  B["Big Data"] --> V1["Volume: how much"]
  B --> V2["Velocity: how fast"]
  B --> V3["Variety: how different"]
  B --> X["Also: Veracity, Value"]
```

| V | Meaning | Example |
|---|---|---|
| **Volume** | Terabytes to zettabytes | Years of transaction logs |
| **Velocity** | Speed of arrival and processing | Sensor and stock streams |
| **Variety** | Structured, semi-structured, unstructured | Tables, JSON, video |
| Veracity | Trustworthiness | Noisy sensor values |
| Value | Useful insight | Better recommendations |

**Sources:** social media, IoT, web logs, mobile, science. **Challenges:** storage, processing time, quality, privacy. **Tools:** Hadoop, MapReduce, Spark, NoSQL, Hive.

## MapReduce | must | 2081

> [!PLAIN] Many workers each count their own part, then the results are added up by group.

> [!KEY]
> A programming model for parallel processing on a cluster: ==map emits key-value pairs, the framework groups them by key, reduce combines each group==.

```mermaid
flowchart LR
  I["Input splits"] --> M1["Map"]
  I --> M2["Map"]
  M1 --> S["Shuffle and sort by key"]
  M2 --> S
  S --> R1["Reduce"]
  S --> R2["Reduce"]
  R1 --> O["Output"]
  R2 --> O
```

| Phase | Signature | Who writes it |
|---|---|---|
| Map | map(k1, v1) → list(k2, v2) | You |
| Shuffle and sort | group by k2 | Framework |
| Reduce | reduce(k2, list(v2)) → list(k3, v3) | You |

> [!EXAMPLE]
> Word count of three lines: `deer bear river` / `car car river` / `deer car bear`.

| Stage | Result |
|---|---|
| Map | (deer,1) (bear,1) (river,1) (car,1) (car,1) (river,1) (deer,1) (car,1) (bear,1) |
| Shuffle | bear [1,1] · car [1,1,1] · deer [1,1] · river [1,1] |
| Reduce | **bear 2 · car 3 · deer 2 · river 2** |

```text
map(docName, text):
    for each word w in text:  emit(w, 1)

reduce(word, counts):
    emit(word, sum(counts))
```

| Strengths | Limits |
|---|---|
| Scales to thousands of nodes | Batch only, not real time |
| Fault tolerant: failed tasks re-run | Much disk I/O |
| **Data locality**: code moves to data | Poor for iterative jobs |

## Hadoop | imp

> [!PLAIN] The free software that stores huge files across many machines and runs MapReduce on them.

> [!KEY]
> Apache Hadoop is an open-source framework for ==distributed storage (HDFS) and processing (MapReduce)== on commodity machines, with **YARN** managing resources.

```mermaid
flowchart TD
  C["Client"] -->|"where are the blocks?"| NN["NameNode: metadata"]
  C -->|"read and write data"| D1["DataNode 1: B1 B3"]
  C --> D2["DataNode 2: B1 B2"]
  C --> D3["DataNode 3: B2 B3"]
  D1 -.heartbeat.-> NN
  D2 -.heartbeat.-> NN
  D3 -.heartbeat.-> NN
```

| Component | Role |
|---|---|
| **HDFS** | Files split into blocks (128 MB by default), each replicated (3 copies by default) |
| **NameNode** | Master: keeps the namespace and block locations |
| **DataNode** | Stores blocks, sends heartbeats |
| **Secondary NameNode** | Makes checkpoints; **not** a standby |
| **YARN** | ResourceManager and NodeManagers schedule work |
| **MapReduce** | Processing engine |
| **Common** | Shared libraries |

| Ecosystem tool | Use |
|---|---|
| Hive | SQL-like queries |
| Pig | Data-flow scripts |
| HBase | Column-based NoSQL on HDFS |
| Sqoop | Move data to and from RDBMS |
| ZooKeeper | Coordination |
| Spark | Fast in-memory processing |

> [!REMEMBER]
> **Store = HDFS, Manage = YARN, Compute = MapReduce.**

## Which is which | must

> [!PLAIN] The pairs in this unit that are easiest to swap by mistake. Cover the middle columns and test yourself.

| Don't mix up | First one is | Second one is | Quick test |
|---|---|---|---|
| **Fragmentation** / **Replication** | Cut into pieces | Make copies | Pieces or duplicates? |
| **Horizontal** / **Vertical** | Rows, rebuilt by UNION | Columns, rebuilt by JOIN | Cut across or down? |
| **Replication** / **Allocation** | How many copies | Which site gets what | How many or where? |
| **Reliability** / **Availability** | Running right now | Usable over a period | A moment or an interval? |
| **Homogeneous** / **Heterogeneous** | Same DBMS everywhere | Different DBMSs | One product? |
| **ACID** / **BASE** | Correct at once | Correct eventually | Bank or social feed? |
| **CP** / **AP** | Refuses rather than be wrong | Answers even if old | What happens when the link breaks? |
| **NameNode** / **DataNode** | Knows where blocks are | Holds the blocks | Map or storage? |
| **Map** / **Reduce** | Emits key-value pairs | Combines values of one key | Splitting or summing? |
