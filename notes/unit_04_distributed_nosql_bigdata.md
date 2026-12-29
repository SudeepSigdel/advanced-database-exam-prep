**Unit map:** three parts. **A** distributed databases → **B** NoSQL and CAP → **C** Big Data, MapReduce, Hadoop. This is the biggest unit (12 hours).

```mermaid
flowchart LR
  A["A. Distributed DB"] --> B["B. NoSQL"] --> C["C. Big Data"]
```

## Distributed database: concept and advantages | must | 2080, 2079

> [!PLAIN] One database, physically spread over computers in different places.

> [!KEY]
> A DDB is ==a collection of multiple, logically interrelated databases spread over a computer network==. A **DDBMS** manages it and makes the distribution **transparent**.

> [!WHY]
> A bank with branches in Kathmandu, Pokhara and Biratnagar could keep all its data in Kathmandu. Then every withdrawal in Biratnagar must cross the network, and if Kathmandu fails, all branches stop. If instead each branch keeps its own customers' data, and the three computers cooperate, local work is quick and one failure does not stop everybody. Yet a manager can still ask one question about all branches as if it were one database.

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

**Centralized and distributed compared**

```mermaid
flowchart LR
  subgraph C["Centralized"]
    U1["User"] --> D[("One database")]
    U2["User"] --> D
  end
  subgraph T["Distributed"]
    V1["User"] --> E1[("Site 1")]
    V2["User"] --> E2[("Site 2")]
    E1 <-->|"network"| E2
  end
```

| Two mechanisms | What it does | Gives |
|---|---|---|
| **Data distribution** | Divides the data among sites (horizontal or vertical partitions) | Performance, scalability |
| **Data replication** | Keeps copies at several sites | Availability, fault tolerance |

> [!POINTS]
> - **Distributed database (DDB):** several logically related databases placed at different sites of a network. "Logically related" matters: unconnected files on many computers are not a DDB.
> - **Distributed DBMS:** the software that manages them and makes them appear as one database.
>
> **Advantages:**
> - **Reliability and availability:** if one site fails, others continue, and copies of its data may be elsewhere.
> - **Better performance:** data is near its users (*data localization*), and parts of a query can run on several sites together.
> - **Easier expansion:** a new branch is added as a new site.
> - **Local autonomy:** each site can control its own data and rules.
> - **Flexible development:** applications can be built and used at any location.
>
> **Disadvantages:**
> - **Complexity:** the system must track where data is and keep copies equal.
> - **Two-phase commit:** a transaction over several sites must commit everywhere or nowhere. First all sites are asked whether they are ready (*prepare*), then all are told to commit or abort.
> - **Security:** more sites and network links must be protected.
> - **Cost:** more equipment, software and skilled staff.
> - **Fits the organization (advantage):** a company with branches is already distributed, so its data can be too.
> - **Modular growth (advantage):** a new site is added without disturbing the others.
> - **Lack of standards (disadvantage):** there are no complete common tools for converting a centralized database into a distributed one.
> - **Lack of experience (disadvantage):** fewer people know how to design and run such systems.

## Types of distributed database systems | basic

> [!PLAIN] Are all the sites the same software, and how independent is each one?

> [!KEY]
> Classified by ==homogeneity, autonomy and distribution==.

> [!WHY]
> Some distributed systems are planned from the beginning, with the same software everywhere. Others appear by accident: two companies merge, one with Oracle and one with MySQL, and now both must be queried together. The types describe this range, from "all the same and centrally controlled" to "all different and independent".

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

> [!POINTS]
> - **Homogeneous system:** all sites use the same DBMS software. Easy to manage, and it looks like one system.
> - **Heterogeneous system:** sites use different DBMSs, or even different data models. Queries and data must be translated between them.
> - **Autonomy:** how independently a site can work. *Design autonomy* is choosing its own data model; *communication autonomy* is deciding what to share; *execution autonomy* is running local operations without interference.
> - **Federated database:** independent databases that agree on a global view of the part they share. Local users continue as before.
> - **Multidatabase system:** has no permanent global schema; the application builds a combined view when needed.
> - **Why heterogeneity is difficult:** systems differ in data model, query language, constraints and **semantics**. *Example:* "salary" may be monthly in one and yearly in another.
> - **Autonomous homogeneous system:** all sites use the same DBMS, but each works independently, and they exchange updates by messages.
> - **Non-autonomous homogeneous system:** a central (master) DBMS coordinates access and updates at all sites.
> - **Middleware:** software between different DBMSs that translates queries and data. Heterogeneous systems need it.
> - **Un-federated system:** the databases are reached only through one central coordinating module, so they are not independent.

## Transparency | must | 2082, 2080

> [!PLAIN] The user should not notice that the data is spread around.

> [!KEY]
> Transparency means ==hiding how data is distributed==, so users see one ordinary database.

> [!WHY]
> When you send money from an app, you do not know which server holds your account, how many copies exist or whether one of them is down. You simply press Send. That is transparency: the distribution is there, but you "see through" it. Without it, each user would need to write site names and combine pieces by hand, and every program would break when data moved.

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

> [!POINTS]
> - **Location transparency:** a query is the same wherever the data is, and wherever the user is.
> - **Naming transparency:** once an object has a name, it can be used without adding a site name.
> - **Replication transparency:** users do not know that copies exist. The system updates them all.
> - **Fragmentation transparency:** users query the whole table, and the system finds and joins the pieces.
> - **Design transparency:** users need not know how the distributed database was designed.
> - **Execution transparency:** users need not know where a transaction runs.
> - **Concurrency transparency:** many users work together and each gets correct results.
> - **Failure transparency:** the system hides and recovers from the failure of a site or link.
> - **Benefit:** simpler programs, and data can be reorganised without changing them.
> - **Cost:** full transparency makes the DBMS more complex, and may hide the fact that a query is slow because its data is far away.

## Data fragmentation | must | 2081, 2080, 2079

> [!PLAIN] Cut a table into pieces and keep each piece where it is used.

> [!KEY]
> Fragmentation ==splits a relation into pieces stored where they are used==: **horizontal** (rows), **vertical** (columns), **mixed** (both).

> [!WHY]
> If Pokhara branch only uses Pokhara customers, sending it the whole customer table is a waste. **Fragmentation** cuts the table so that each site keeps the part it uses. You can cut **across** (some rows: horizontal) or **down** (some columns: vertical). The rule in every case is that you must be able to put the pieces together again and get the original table.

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

**The three kinds as pictures.** The coloured part is one fragment.

```eer
canvas 660 180
grid 20 20 180 110 4 4 * 1,2 Horizontal: some rows
grid 240 20 180 110 4 4 1,2 * Vertical: some columns
grid 460 20 180 110 4 4 1,2 1,2 Hybrid: some of both
text 330 170 Column 1 is the primary key; it is repeated in every vertical fragment
```

**Another example of each**

| Kind | Table | Fragments |
|---|---|---|
| Horizontal | EMPLOYEE(Eid, Name, Dept, Salary) | F1: Eid 1 to 100; F2: Eid 101 to 200 |
| Vertical | PRODUCT(Pid, Pname, Category, Price, Stock) | F1: **Pid**, Pname; F2: **Pid**, Category, Price, Stock |
| Hybrid | SALES(Sid, Pid, Cid, Date, Qty, Total) | First by rows: Sid 1 to 500 and 501 to 1000. Then each by columns: (**Sid**, Pid, Cid) and (**Sid**, Date, Qty, Total) |

> [!FIX]
> In the handwritten vertical and hybrid examples, Fragment 2 has **no primary key** ("Category, Price, Stock" and "Sale Date, Quantity, Total Amount"). Those rows could never be matched with Fragment 1 again. Always repeat the key: **Product ID** and **Sale ID**.

> [!POINTS]
> - **Fragmentation, definition:** dividing a relation into smaller logical units, called fragments, which can be stored at different sites.
> - **Horizontal fragmentation:** each fragment is a group of rows chosen by a condition. *Example:* employees of department 5.
> - **Derived horizontal fragmentation:** a table is divided according to its parent's division, so related rows stay together. *Example:* orders kept at the same site as their customer.
> - **Vertical fragmentation:** each fragment has some columns. The primary key is repeated in all, so the rows can be matched again.
> - **Mixed (hybrid) fragmentation:** both together, such as only the name column of the Pokhara rows.
> - **Fragmentation schema:** the definition of all the fragments, which must cover the whole database.
>
> **Benefits:** data is near its users, scans are smaller, queries run in parallel, and private columns can be kept at one site.
>
> **Drawback:** a query that needs many fragments must collect them from several sites, which is slow.

## Replication and allocation | must | 2082

> [!PLAIN] Replication: how many copies. Allocation: where each piece or copy goes.

> [!KEY]
> **Replication** = keeping copies. **Allocation** = ==deciding which site stores which fragment or copy==.

> [!WHY]
> If only one library has a book, everybody must travel there, and if it closes nobody can read. Copies in every town solve both problems, but when a new edition appears, **every copy must be replaced**. Replication is exactly this trade: reading becomes easy and safe, updating becomes costly. Allocation is then the decision about which library gets which book.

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

**Four strategies for placing data**

```eer
canvas 680 230
area 10 15 155 180 Centralized
rect a 88 110 Site 1 / A B C
area 180 15 155 180 Fragmented
rect b 258 75 Site 1 / A
rect c 258 150 Site 2 / B C
area 350 15 155 180 Complete replication
rect d 428 75 Site 1 / A B C
rect e 428 150 Site 2 / A B C
area 520 15 150 180 Selective replication
rect f 595 75 Site 1 / A B
rect g 595 150 Site 2 / B C
text 340 218 A, B and C are fragments of the database
```

| Strategy | Meaning | Reliability | Storage | Update cost |
|---|---|---|---|---|
| **Centralized** | One database at one site; users connect over the network | Lowest | Lowest | Low |
| **Fragmented (partitioned)** | Separate fragments, each at one site | Low for each fragment | Lowest | Low |
| **Complete replication** | A full copy at every site | Highest | Highest | Highest |
| **Selective replication** | A mixture: some fragments copied, some not | High where needed | Medium | Medium |

> [!POINTS]
> - **Replication, definition:** storing copies of the same fragment at more than one site.
> - **Full replication:** the whole database is at every site. Reading is fastest and the system survives most failures, but each update must reach every site.
> - **No replication:** each fragment is at exactly one site. Updating is simple, but if that site fails its data is unavailable.
> - **Partial replication:** some fragments are copied and others not. This is the most common choice.
> - **Synchronous update:** all copies change before the transaction ends. Always equal, but slow.
> - **Asynchronous update:** one copy changes first and the others follow. Fast, but copies may differ for a short time.
> - **Allocation, definition:** assigning each fragment, or each copy, to a site.
> - **Aim of allocation:** the lowest total cost of access and communication, with the needed performance and availability.
> - **How to decide:** put data where it is used most, copy what is mainly read, and keep few copies of what often changes.
> **Purpose of replication:** system availability, better performance and scalability.
>
> **Advantages of replication:**
> - **Reliability:** if one copy is lost, another is used.
> - **Quick response:** each user reads the nearest copy.
> - **Less network traffic:** reads are done locally.
> - **Simpler read transactions:** a query need not collect data from many sites.
>
> **Disadvantages and challenges:**
> - **More storage:** each copy takes space.
> - **Update propagation:** every change must be sent to every copy.
> - **Risk of inconsistency:** copies may differ until the update arrives.
> - **Placement:** deciding where the copies should be is itself a difficult problem.

## Distributed database architectures | must | 2082, 2081

> [!PLAIN] The wiring plan: who holds the data, who does the work, who talks to whom.

> [!KEY]
> Four views to know: ==parallel, client-server, peer-to-peer (pure distributed) and federated==.

> [!WHY]
> An architecture answers three questions: where is the data, who processes the query, and who is in charge? In a **parallel** system the machines sit side by side in one room and work for speed. In **client-server**, one side asks and the other serves. In **peer-to-peer** all sites are equal. In a **federated** system independent databases cooperate but keep their freedom. Draw the figure first, then explain its parts.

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

**Three dimensions used to classify architectures**

| Dimension | Question it answers | Range |
|---|---|---|
| **Distribution** | How is the data spread? | One site → client-server → peer-to-peer |
| **Autonomy** | How independent is each DBMS? | Tightly controlled → independent |
| **Heterogeneity** | How different are the systems? | Identical → different models and languages |

**What the short names mean:** EV or ES = external view (what a user sees); **GCS** = global conceptual schema (the whole logical database); **LCS** = local conceptual schema (logical data at one site); **LIS** = local internal schema (how it is physically stored there).

**Connections in the three-tier figure:** client and application server talk by **HTTP**; application server and database server talk by **ODBC, JDBC or SQL/CLI**.

> [!POINTS]
> - **Shared memory:** all processors use the same memory and disks. Communication is quick, but the shared memory becomes crowded, so few processors can be added.
> - **Shared disk:** each processor has its own memory, but all use the same disks. If one processor fails, another can take over.
> - **Shared nothing:** each node has its own processor, memory and disk, and uses the network to communicate. It grows the furthest, so big-data systems use it.
> - **Difference between parallel and distributed:** parallel nodes are close together, alike and centrally controlled. Distributed sites are far apart, and may differ and be independent.
> - **Client-server (three-tier):** the *presentation* tier shows the interface, the *application* tier holds the business logic, and the *database* tier stores the data.
> - **Peer-to-peer (pure distributed):** each site stores data and also answers requests, under one global conceptual schema.
> - **Global conceptual schema:** one logical description of the whole database, hiding the distribution.
> - **Local schemas:** describe the data kept at one site and how it is stored.
> - **Federated architecture:** each site keeps its own schema and exports only the part it wants to share. The exported parts are joined into a federated schema.

## NoSQL: introduction and features | must | 2082, 2080, 2079

> [!PLAIN] Databases built to grow by adding ordinary machines, with looser rules than SQL tables.

> [!KEY]
> NoSQL (**Not Only SQL**) systems are ==non-relational, distributed, horizontally scalable, with flexible schemas==.

> [!WHY]
> Around the 2000s, sites such as Google and Amazon had more data and users than one database server could manage. Relational databases are excellent for accounts, but they are hard to spread over thousands of machines, because joins and strict transactions need the machines to coordinate constantly. NoSQL systems **give up some of these guarantees** to gain size, speed and flexibility. If a friend's "like" appears two seconds late, nobody is harmed.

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

**How data is scaled and copied**

```mermaid
flowchart TD
  A["Application"] --> R{"Which shard? hash of the key"}
  R --> S1["Shard 1: keys A to H"]
  R --> S2["Shard 2: keys I to Z"]
  S1 --> C1["Replica of shard 1"]
  S2 --> C2["Replica of shard 2"]
```

| More differences | RDBMS | NoSQL |
|---|---|---|
| Data format | Structured, in tables | Structured, semi-structured or unstructured |
| Tools and experience | Mature, many tools | Newer, fewer common tools |
| Examples | Oracle, MySQL, SQL Server, PostgreSQL | MongoDB, Redis, HBase, Neo4j |

> [!FIX]
> "Multiple tables cannot be joined in NoSQL" and "documents cannot be stored in an RDBMS" are too strong today. Write: NoSQL systems **usually avoid** joins, and documents **do not fit naturally** in tables, although many RDBMSs now have a JSON type.

> [!POINTS]
> - **NoSQL, definition:** a family of non-relational databases for large, distributed data with flexible structure.
> - **Horizontal scalability:** capacity grows by adding ordinary machines while the system is running.
> - **Sharding:** the data is divided among nodes by key, so that the load is shared.
> - **Replication:** copies are kept on several nodes. In *master-slave*, writes go to one master and are copied. In *master-master*, any copy can accept writes, so conflicts must be resolved.
> - **Eventual consistency:** copies may differ for a short time, but become equal if no new updates arrive.
> - **Schema-less:** records in one collection can have different fields, so the design can change quickly.
> - **Simple access:** data is mostly read and written by key; joins are done by the application if needed.
> - **BASE:** *Basically Available* (always gives some answer), *Soft state* (data may change while copies synchronise), *Eventually consistent*.
> - **ACID:** *atomicity* (all or nothing), *consistency* (rules are kept), *isolation* (transactions do not disturb each other), *durability* (committed data survives).
> - **Drawbacks:** weaker transactions, no common query language, and more work for the application programmer.

## CAP theorem | must | 2082, 2081, 2079

> [!PLAIN] When the network breaks between two copies, you must choose: answer with maybe-old data, or do not answer.

> [!KEY]
> A distributed data system ==cannot guarantee Consistency, Availability and Partition tolerance all at once==; at most two (Eric Brewer).

> [!WHY]
> Two friends in different cities share one notebook of appointments, and phone each other after every change. One day the phone line is cut, and somebody asks one of them for an appointment. They can **answer** from their own notebook, perhaps with old information (available but not consistent), or **refuse** until the line is repaired (consistent but not available). Nothing lets them do both. That is the CAP theorem, and the cut line is the *partition*.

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

> [!FIX]
> The handwritten notes give Apache Cassandra as a **CP** example. Cassandra is normally classified as **AP** (like DynamoDB and Riak), though its consistency can be tuned. For CP write **MongoDB or HBase**.

> [!POINTS]
> - **CAP theorem, definition:** a distributed system with replicated data cannot guarantee consistency, availability and partition tolerance at the same time. Proposed by Eric Brewer.
> - **Consistency:** all nodes give the same, most recent value.
> - **Availability:** every request receives a proper reply and does not wait for ever.
> - **Partition tolerance:** the system continues although messages between nodes are lost.
> - **CP system:** during a partition it refuses some requests to avoid wrong answers. *Example:* a bank balance.
> - **AP system:** during a partition it always answers, though the value may be old, and corrects itself later. *Example:* a shopping cart.
> - **CA system:** possible only if the network never breaks, so in practice a single-site database.
> - **Why P is not optional:** networks do fail, so the real question is whether to give up C or A **while** a partition lasts. When the network is healthy, a system can offer both.

## Four categories of NoSQL systems | imp

> [!PLAIN] Four shapes of storage: documents, a big dictionary, column groups, and a network of dots and lines.

> [!KEY]
> ==Document, key-value, column-based, graph==. All four are named in the syllabus.

> [!WHY]
> NoSQL is not one product. Each category began with a different need: storing web objects that vary in shape (document), finding one item extremely quickly (key-value), handling enormous tables with many columns (column-based), and following connections (graph). In an exam, give for each its data model, how it is accessed, one use and one example.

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

**The same employee in four models**

```eer
canvas 680 200
area 10 15 155 165 Document
text 88 60 { name: Ram,
text 88 82 city: KTM,
text 88 104 skills: [SQL, C] }
area 180 15 155 165 Key-value
text 258 60 E1
text 258 82 points to
text 258 104 one unread value
area 350 15 155 165 Column family
text 428 60 row key E1
text 428 85 info: name, city
text 428 110 job: title, grade
area 520 15 150 165 Graph
oval r 565 70 Ram
oval s 628 145 Sita
line r s
text 570 118 FRIEND
```

| Type | Products and what they are known for |
|---|---|
| **Document** | **MongoDB:** stores BSON (binary JSON). **CouchDB:** JSON over HTTP. **Couchbase:** joins key-value and document ideas |
| **Key-value** | **Redis:** in memory, very fast. **Riak:** high availability. **DynamoDB:** managed service of AWS |
| **Column family** | **Bigtable, HBase, Cassandra:** huge, write-heavy data |
| **Graph** | **Neo4j:** the best known. **Amazon Neptune:** managed by AWS. **JanusGraph:** distributed. **OrientDB:** several models in one |

> [!FIX]
> ClickHouse, Druid and Vertica are **columnar analytics databases**: they store each column together to make reports fast. The syllabus type "column-based NoSQL" means **column-family** stores, so give **HBase, Cassandra or Bigtable** as examples.

> [!POINTS]
> - **Document store:** each item is a self-describing document, usually JSON, that may contain nested lists and objects. Documents in a *collection* may differ. You can search by any field. *Example:* MongoDB, for product catalogues.
> - **Key-value store:** each value is found by its unique key, like a locker number. The system usually does not look inside the value. It is the simplest and fastest. *Examples:* Redis and DynamoDB, for sessions and carts.
> - **Column-based store:** columns are grouped into *column families*, which are stored separately. Each row may have different columns, and a cell can keep several versions with timestamps. *Examples:* HBase and Cassandra, for logs and time series.
> - **Graph store:** data is *nodes* (things), *edges* (relationships) and *properties*. Following connections is fast, because the links are stored directly and need no joins. *Example:* Neo4j, for friend suggestions.
> - **How to choose:** varied documents → document; look-up by key only → key-value; huge write-heavy data → column; relationships matter most → graph.

## Big Data | must | 2081, 2080

> [!PLAIN] Data so large, fast or mixed that ordinary tools cannot cope.

> [!KEY]
> Data ==too large, fast or varied for traditional tools== to capture, store and analyze. The **3 V's** are Volume, Velocity, Variety.

> [!WHY]
> A shop's yearly sales fit into a spreadsheet. The clicks, videos, messages and sensor readings of millions of people do not. They are too **much**, arrive too **fast** and are too **mixed** for one ordinary database server. "Big" is therefore not a fixed number of gigabytes. It means that ordinary tools can no longer do the job in reasonable time.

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

> [!POINTS]
> - **Big data, definition:** data whose size, speed or variety is beyond the ability of ordinary database tools to capture, store, manage and analyse.
> - **Volume:** the amount. It requires storage spread over many machines.
> - **Velocity:** the speed at which data arrives and must be used. *Example:* card payments checked for fraud within seconds.
> - **Variety:** the different forms. *Structured* data fits in tables; *semi-structured* data has tags, like JSON and XML; *unstructured* data has no fixed form, like video and free text.
> - **Veracity:** how far the data can be trusted. Wrong or incomplete data gives wrong conclusions.
> - **Value:** the useful result. Without it, storing the data is only a cost.
> - **Applications:** recommendations, fraud detection, health research, traffic control and marketing.
> - **Challenges:** storage, processing time, cleaning, privacy and a shortage of skilled people.
> - **Benefits:** decisions based on data, better processes, discovery of unusual events (*anomalies*) and an advantage over competitors.
> - **Special tools:** Hadoop for batch work, Spark for fast in-memory work, and NoSQL databases for storage.

## MapReduce | must | 2081

> [!PLAIN] Many workers each count their own part, then the results are added up by group.

> [!KEY]
> A programming model for parallel processing on a cluster: ==map emits key-value pairs, the framework groups them by key, reduce combines each group==.

> [!WHY]
> To count the votes of a whole country, no one person reads every ballot. Each polling centre counts its own (**map**), the counts are sorted by candidate (**shuffle**), and one total is made for each candidate (**reduce**). MapReduce does this with data. You write only the two small functions, and the framework divides the data, starts the tasks, moves the results and repeats whatever fails.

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

> [!POINTS]
> - **MapReduce, definition:** a programming model and its implementation for processing large data sets in parallel on a cluster, published by Google in 2004.
> - **Input split:** the piece of input given to one map task.
> - **Map:** reads its split and gives out intermediate key-value pairs.
> - **Combiner (optional):** adds up pairs on the map machine first, to reduce network traffic.
> - **Partitioner:** decides which reducer receives each key.
> - **Shuffle and sort:** moves pairs to the reducers and groups them by key.
> - **Reduce:** receives one key with the list of its values and produces the result.
> - **Fault tolerance:** a failed task is started again on another node, since the input is still stored there in copies.
> - **Data locality:** the task runs where its data is, because moving code is cheaper than moving data.
> - **Limitation:** intermediate results go to disk, so repeated or interactive work is slow.

## Hadoop | imp

> [!PLAIN] The free software that stores huge files across many machines and runs MapReduce on them.

> [!KEY]
> Apache Hadoop is an open-source framework for ==distributed storage (HDFS) and processing (MapReduce)== on commodity machines, with **YARN** managing resources.

> [!WHY]
> Hadoop is a free implementation of two ideas from Google: a file system that spreads huge files over many cheap machines, and MapReduce to process them there. Cheap machines fail often, so Hadoop **expects** failure: each block has copies, and lost work is repeated. In HDFS the NameNode is like a library catalogue, which knows where each book is; the DataNodes are the shelves that hold the books.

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

**The three layers**

```mermaid
flowchart BT
  H["HDFS: stores blocks on many machines"] --> Y["YARN: shares CPU and memory among jobs"]
  Y --> M["MapReduce, Spark: process the data"]
  M --> T["Hive, Pig: easier languages on top"]
```

> [!TRAP]
> Older notes name only two core components, HDFS and MapReduce. Since **Hadoop 2**, resource management has been separated into **YARN**, so mention all three.

> [!POINTS]
> - **Hadoop, definition:** an open-source framework for storing and processing very large data on clusters of ordinary computers.
> - **HDFS:** the distributed file system. It divides a file into large blocks and stores copies on different nodes. It suits large files that are written once and read many times.
> - **NameNode (master):** keeps the *metadata*: file names, and which blocks are on which nodes. It does not hold the data itself.
> - **DataNode (worker):** stores the actual blocks and sends a regular *heartbeat* to show that it is alive. If it stops, its blocks are copied elsewhere.
> - **Secondary NameNode:** regularly merges the NameNode's log into its saved state. Despite the name, it does not take over on failure.
> - **YARN:** manages the cluster's resources. The **ResourceManager** shares them among applications, and a **NodeManager** controls each machine.
> - **MapReduce:** the processing layer, which runs jobs through YARN.
> - **Advantages:** low cost, easy to extend, fault tolerant, and accepts any kind of data.
> - **Limitations:** poor for many small files, for quick answers and for frequent updates.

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
