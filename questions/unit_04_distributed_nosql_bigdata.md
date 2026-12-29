## List the types of transparency in distributed databases. Explain the distributed database architecture. | 10 | 2082:2
Keywords: location; naming; replication; fragmentation; design; execution; parallel (shared-nothing); client-server; peer-to-peer; global conceptual schema; federated

**Transparency** means hiding the details of distribution so users see one database.

| Type | Hides |
|---|---|
| **Location** | Where the data is stored; the query is the same from any site |
| **Naming** | Site names; one name works everywhere |
| **Replication** | That several copies exist; the system updates them all |
| **Fragmentation** | That a table is split into rows or columns |
| **Design** | How the data was fragmented and allocated |
| **Execution** | At which site the query runs |
| **Concurrency** | That other transactions run at the same time |
| **Failure** | That a site or link has failed |

**Example:** `SELECT * FROM EMP;` works although EMP is split across Kathmandu and Pokhara.

**Architectures**

*1. Parallel (tightly coupled):* processors are together in one place. In **shared memory** they share memory and disk; in **shared disk** only the disk; in **shared nothing** each has its own memory and disk, which scales best.

*2. Client-server (three-tier):* the **presentation** tier shows the interface, the **application** tier holds the business logic, and the **database** tier runs queries and transactions.

```mermaid
flowchart LR
  C["Client: UI"] <--> A["Application server"] <--> D[("Database servers")]
```

*3. Peer-to-peer (pure distributed):* all sites are equal. The **external schema** is a user's view; the **global conceptual schema (GCS)** describes the whole database logically; the **local conceptual schema (LCS)** describes the data at one site; the **local internal schema (LIS)** describes how it is stored there.

```mermaid
flowchart TD
  X["External schemas"] --> G["Global conceptual schema"]
  G --> F["Fragmentation and allocation schema"]
  F --> L1["Local conceptual schema 1"] --> I1["Local internal schema 1"]
  F --> L2["Local conceptual schema 2"] --> I2["Local internal schema 2"]
```

*4. Federated:* independent databases share a part of their data through five schema levels: **local** (own schema) → **component** (translated to a common model) → **export** (the shared part) → **federated** (all exports combined) → **external** (a user group's view).

| Architecture | Autonomy |
|---|---|
| Client-server | Low |
| Peer-to-peer | Medium |
| Federated | High |

**Conclusion.** Transparency is what the user sees (one database), and the architecture is how the sites are arranged to make it possible.

## Explain the different distributed database architectures. What is data fragmentation? | 10 | 2081:3
Keywords: shared memory, shared disk, shared nothing; three-tier; peer-to-peer; federated; horizontal; vertical; mixed; reconstruction

**Architectures** describe how software, data and processing are organized over sites.

**1. Parallel:** processors at one place. *Shared memory* (fast, poor scaling), *shared disk*, *shared nothing* (each node has CPU, memory, disk; scales best).

**2. Client-server:** client handles interface and logic, server handles data. Two-tier or three-tier.

**3. Peer-to-peer:** every site can store data and answer requests. External schemas are views over a **global conceptual schema**, which describes the whole database. Fragmentation and allocation schemas say how it is divided and where, and local schemas describe each site.

**4. Federated:** existing autonomous, possibly different databases share part of their data through local, component, export, federated and external schemas. (A *multidatabase* system is similar but has no permanent global schema.)

```mermaid
flowchart BT
  L1["Local A"] --> C1["Component"] --> E1["Export"] --> F["Federated schema"]
  L2["Local B"] --> C2["Component"] --> E2["Export"] --> F
  F --> X["External schemas"]
```

```mermaid
flowchart LR
  C["Clients"] --> S["Application server"] --> D1[("DB site 1")]
  S --> D2[("DB site 2")]
```

**Data fragmentation** divides a relation into smaller units (**fragments**) stored at different sites.

| Type | Operator | Rebuild | Example |
|---|---|---|---|
| Horizontal | σ | ∪ | `σ Dno=5 (EMPLOYEE)` |
| Vertical | π (with key) | ⋈ | `π Ssn, Name (EMPLOYEE)` |
| Mixed | σ and π | both | `π Ssn, Name (σ Dno=5 (EMPLOYEE))` |

**Example.** With branches in two cities, customers are divided by city (horizontal), so each branch works mainly with its own fragment.

**Correctness rules**

- **Completeness:** every data item is in some fragment.
- **Reconstruction:** the original table can be rebuilt.
- **Disjointness:** no item is repeated, except the primary key in vertical fragments.

## Why is a distributed database important? What is transparency? Explain the types. | 10 | 2080:3
Keywords: geographically spread; availability; reliability; performance; expansion; local autonomy; location; replication; fragmentation

**Importance**

1. **Fits the organization:** a company with branches in several cities is already distributed, so its data can be too.
2. **Availability and reliability:** if one site fails, the others continue, and copies of its data may be elsewhere.
3. **Performance:** data is near its users, and parts of a query can run in parallel.
4. **Easy (modular) expansion:** a new site is added without disturbing the others.
5. **Local autonomy with sharing:** each site controls its own data, yet all can use one logical database.

```mermaid
flowchart TD
  K["Kathmandu branch"] <--> N(("Network"))
  P["Pokhara branch"] <--> N
  B["Biratnagar branch"] <--> N
```

**Transparency:** hiding implementation details of distribution from users and applications.

| Type | Meaning and example |
|---|---|
| **Location** | Query does not name the site |
| **Naming** | An object keeps one name everywhere |
| **Replication** | Update one logical copy; system updates all |
| **Fragmentation** | Query the whole table, not its pieces |
| **Design** | Fragment and allocation design is invisible |
| **Execution** | User need not know where it runs |
| **Concurrency** | Parallel transactions stay consistent |
| **Failure** | Replica takes over if a site fails |

**Example**

```sql
-- with transparency
SELECT * FROM EMPLOYEE WHERE Ssn = 3;
-- without it, the user would have to write something like
SELECT * FROM EMPLOYEE_D5@siteA WHERE Ssn = 3;
```

**Conclusion.** Transparency gives the benefits of distribution with the simplicity of one database, at the cost of a more complex DDBMS.

## Define distributed database. What are its benefits over a centralized database? Explain availability, reliability and scalability. | 10 | 2079:3
Keywords: logically interrelated; computer network; DDBMS; availability over an interval; reliability at a point in time; horizontal and vertical scalability; partition tolerance

**Definition.** A **distributed database** is a collection of **multiple logically interrelated databases distributed over a computer network**, managed by a **DDBMS** that makes distribution transparent.

```mermaid
flowchart TD
  U["Users"] --> S1["Site 1: DB1"]
  S1 <--> S2["Site 2: DB2"]
  S2 <--> S3["Site 3: DB3"]
  S1 <--> S3
```

**Benefits over centralized**

| Aspect | Centralized | Distributed |
|---|---|---|
| Failure | Whole system stops | Others continue |
| Access | All traffic to one place | Mostly local |
| Growth | Replace with bigger machine | Add sites |
| Control | Central | Local autonomy |
| Parallelism | Limited | Sites work in parallel |

**Availability:** probability that the system is **continuously available during a time interval**. Replication raises it. *Example:* if each of two copies is down 1% of the time independently, both are down only 0.01%.

**Reliability:** probability that the system is **running correctly at a given moment**. No single point of failure, plus recovery protocols, raise it.

**Scalability:** ability to **grow** without interrupting service.

- **Horizontal:** add more nodes (typical for DDBs).
- **Vertical:** add capacity to a node.

**Disadvantages**

- **Complexity:** the system must track the location of data and keep copies equal.
- **Cost:** more equipment, software and skilled staff.
- **Security:** more sites and network links must be protected.
- **Harder transactions:** a transaction over several sites needs distributed concurrency control and *two-phase commit* (all sites commit, or none).

## Discuss the replication and allocation techniques for distributed database design. | 5 | 2082:4
Keywords: full replication; partial; no replication; replication schema; allocation; read vs update frequency

**Replication** stores copies of data at several sites. **Allocation** assigns each fragment or copy to a site.

| Technique | Description | Availability | Update cost |
|---|---|---|---|
| **No replication** | Each fragment at one site | Low | Low |
| **Partial** | Selected fragments copied | Medium | Medium |
| **Full** | Whole database everywhere | High | High |

```mermaid
flowchart LR
  F["Fragments A, B, C"] --> S1["Site 1: A, B"]
  F --> S2["Site 2: B, C"]
  F --> S3["Site 3: A, C"]
```

**Advantages of replication:** higher *reliability* (another copy is used after a failure), *quick response* (the nearest copy is read) and *less network traffic*.

**Disadvantages:** more *storage*, and every update must reach all copies, which risks *inconsistency*.

**Placement strategies**

- **Centralized:** the whole database at one site.
- **Fragmented:** separate fragments, each at one site.
- **Complete replication:** a full copy at every site.
- **Selective replication:** a mixture; important or mostly read fragments are copied.

**Allocation depends on:** where queries originate, how often data is read and updated, the availability needed, and storage and network cost.

**Example.** A branch's employees are stored at that branch (allocation). The small, rarely changed DEPARTMENT table is copied to every branch (replication).

**Rule:** read-heavy data → replicate more; update-heavy data → replicate less.

## State the CAP theorem. | 5 | 2082:5
Keywords: Brewer; consistency; availability; partition tolerance; only two of three; CP; AP

**Statement (Brewer):** a distributed data system with replication **cannot guarantee all three** of consistency, availability and partition tolerance **at the same time**; at most two.

- **Consistency:** every node shows the same, latest data.
- **Availability:** every request receives a proper reply, without waiting for ever.
- **Partition tolerance:** the system continues although the network between nodes is broken.

```eer
canvas 620 290
rect C 310 40 Consistency
rect A 90 250 Availability
rect P 530 250 Partition tolerance
line C A
line C P
line A P
text 135 140 CA
text 485 140 CP
text 310 275 AP
```

**Example.** Two replicas lose their link. A node either **refuses** the request (keeps C, loses A: CP, as in HBase) or **answers with old data** (keeps A, loses C: AP, as in Cassandra).

*(The second part of 2082 Q5, cost-based optimization, is in Unit 3.)*

**Conclusion.** Network failures cannot be avoided, so in practice the choice during a partition is between **C and A**.

## What is the CAP theorem? Explain. | 5 | 2081:8
Keywords: consistency; availability; partition tolerance; trade-off; eventual consistency; BASE

**CAP theorem:** of **Consistency, Availability and Partition tolerance**, a distributed system can guarantee only **two** at once.

| Property | Meaning |
|---|---|
| Consistency | A read returns the most recent write |
| Availability | Every request gets a response |
| Partition tolerance | Works although messages between nodes are lost |

```mermaid
flowchart LR
  W["write x=2"] --> N1["N1: x=2"]
  N1 -.-x N2["N2: x=1"]
  R["read x"] --> N2
```

In the picture N2 must either return **1** (available, inconsistent) or return nothing until the link is back (consistent, unavailable).

| Choice | Examples | Suits |
|---|---|---|
| CP | HBase, MongoDB (default settings) | Banking |
| AP | Cassandra, DynamoDB | Social media, carts |
| CA | Single-server RDBMS | No partitions |

Since partitions do happen, designers pick **C or A**. NoSQL systems often choose availability with **eventual consistency (BASE)**.

**What each choice means**

- **CP:** during a partition the system refuses some requests, so nobody reads a wrong value.
- **AP:** it always answers, though the value may be old, and the copies become equal later.
- **CA:** possible only while there is no partition, so in practice a single-site database.

## Explain the features of NoSQL systems. | 5 | 2082:6
Keywords: non-relational; horizontal scalability; sharding; replication; eventual consistency; schema-less; CRUD; versioning

**NoSQL (Not Only SQL)** systems are distributed, non-relational databases for very large and varied data.

**Features**

1. **Horizontal scalability:** capacity grows by adding ordinary machines, even while the system is running.
2. **Sharding:** the data is divided among nodes by key, so the load is shared.
3. **Replication:** copies are kept on several nodes. In *master-slave* one node accepts writes; in *master-master* any copy can.
4. **Eventual consistency (BASE):** copies may differ for a short time but become equal later.
5. **Schema-less data:** records are self-describing (such as JSON) and may have different fields.
6. **High performance:** items are found directly by key, using hashing or range partitioning.
7. **Simple query interfaces:** create, read, update and delete (CRUD), usually without joins.
8. **Versioning:** older values can be kept with timestamps.

```mermaid
flowchart TD
  C["Client"] --> R["Router"]
  R --> S1["Shard 1 + replicas"]
  R --> S2["Shard 2 + replicas"]
  R --> S3["Shard 3 + replicas"]
```

**Example** (MongoDB):

```text
db.users.insertOne({ name: "Ram", skills: ["SQL"] })
db.users.find({ name: "Ram" })
```

**Types:** document, key-value, column-based, graph.

## What are the characteristics of NoSQL systems? | 5 | 2080:10
Keywords: distribution; scalability; availability; replication; sharding; flexible schema; BASE; query API

**Characteristics related to distribution**

| Characteristic | Explanation |
|---|---|
| Scalability | Horizontal: nodes are added while the system runs |
| Availability | Data is replicated, so another copy answers if a node fails; copies become equal *eventually* |
| Replication models | *Master-slave:* writes go to one master. *Master-master:* any copy accepts writes |
| Sharding | Records are spread across nodes by key, so many nodes share the load |
| Fast access | The key gives the location directly, by hash or range partitioning |

**Characteristics related to data and queries**

| Characteristic | Explanation |
|---|---|
| No required schema | Each record describes itself, so fields can differ and change |
| Less powerful query language | Simple CRUD operations; joins are usually done by the application |
| Versioning | Old values are kept with timestamps |

```mermaid
flowchart LR
  A["Big web data"] --> B["Shard"] --> C["Replicate"] --> D["Serve by key"]
```

**Example:** a shopping cart in DynamoDB is stored under the user id, replicated, and read with one `get`.

## Why are NoSQL systems essential? What are their characteristics? | 5 | 2079:10
Keywords: big data; volume, velocity, variety; horizontal scaling; flexible schema; high availability; low latency

**Why essential**

- **Huge volume:** relational systems are expensive to spread over many machines; NoSQL is designed for it.
- **Speed and variety:** web data arrives fast and in many forms, such as text, JSON and images.
- **Availability:** users expect service 24×7 with little delay, which replication provides.
- **Changing structure:** applications change often, and a flexible schema avoids redesigning tables.
- **Relaxed consistency is acceptable:** a "like" that appears two seconds late harms nobody, so strict ACID is not always needed.

**Characteristics**

- **Horizontal scalability and sharding:** data is divided over many added nodes.
- **Replication and eventual consistency:** copies give availability and become equal after a short time.
- **Flexible schema:** records need not have the same fields.
- **Simple APIs and versioning:** access by key, with timestamped values.

| RDBMS | NoSQL |
|---|---|
| Fixed schema | Dynamic schema |
| Vertical scaling | Horizontal scaling |
| ACID | BASE |

```mermaid
flowchart LR
  G["Data growth"] --> V["One server cannot cope"] --> H["Scale out: NoSQL"]
```

**Examples:** Google Bigtable, Amazon DynamoDB, Facebook's Cassandra.

## Why is fragmentation carried out? Differentiate horizontal and vertical fragmentation. | 5 | 2079:9
Keywords: locality; performance; parallelism; σ and π; union and join; primary key

**Why fragment**

- **Locality:** each part is stored near the users who need it.
- **Less traffic and smaller scans:** only the needed part is read and sent.
- **Parallelism:** one query can work on several fragments at once.
- **Security:** private columns, such as salary, can stay at one site.

| Basis | Horizontal | Vertical |
|---|---|---|
| Divides | Rows | Columns |
| Operation | Selection σ | Projection π |
| Rebuild | UNION | JOIN |
| Fragment content | All attributes | Subset + primary key |
| Use | By branch or region | By application need |

```mermaid
flowchart TD
  E["EMPLOYEE(Ssn, Name, Salary, Dno)"] -->|σ Dno=5| H1["Rows of dept 5"]
  E -->|σ Dno=4| H2["Rows of dept 4"]
  E -->|π Ssn, Name| V1["Personal columns"]
  E -->|π Ssn, Salary, Dno| V2["Pay columns"]
```

**Example:** `EMPLOYEE = σ Dno=5 ∪ σ Dno=4` and `EMPLOYEE = V1 ⋈ V2`.

**Important:** each vertical fragment must repeat the **primary key** (here Ssn). Without it the rows could not be joined again.

## Define fragmentation. Explain horizontal fragmentation with an example. | 5 | 2080:9
Keywords: fragment; subset of tuples; selection condition; union; completeness; disjointness

**Fragmentation** is dividing a relation into smaller logical units called **fragments**, which can be stored at different sites.

**Horizontal fragmentation** puts a **subset of the tuples** in each fragment, chosen by a **selection condition**. All fragments have the same attributes.

| Ssn | Name | Dno | Goes to |
|---|---|---|---|
| 1 | Ram | 5 | EMP5 |
| 2 | Sita | 4 | EMP4 |
| 3 | Hari | 5 | EMP5 |

```mermaid
flowchart LR
  E["EMPLOYEE"] -->|σ Dno=5| A[("EMP5 at Site A")]
  E -->|σ Dno=4| B[("EMP4 at Site B")]
```

**Reconstruction:** `EMPLOYEE = EMP5 ∪ EMP4`.

**Conditions**

- **Complete:** every row satisfies the condition of some fragment.
- **Disjoint:** no row satisfies two conditions.
- **Reconstructable:** the union gives back the original table.

**Benefit:** the site of department 5 reads its own employees locally, without using the network.

**Derived horizontal fragmentation:** DEPENDENT is split the same way as its owner EMPLOYEE.

## What is Big Data? What are its 3 V's? | 5 | 2081:9
Keywords: too large for traditional tools; volume; velocity; variety; veracity; value; Hadoop

**Big Data** means datasets whose **size, speed and diversity** exceed what traditional database tools can capture, store, manage and analyze.

```mermaid
flowchart TD
  B["Big Data"] --> A["Volume"]
  B --> C["Velocity"]
  B --> D["Variety"]
```

| V | Meaning | Example |
|---|---|---|
| **Volume** | Huge amount (TB, PB, ZB) | Years of e-commerce logs |
| **Velocity** | Rapid generation and processing | Live sensor streams |
| **Variety** | Structured, semi-structured, unstructured | Tables, JSON, images |

**Additional V's:** **Veracity** is how far the data can be trusted. **Value** is the useful result obtained from it.

**Technologies:** Hadoop (HDFS for storage, MapReduce for processing), Spark for fast in-memory work, and NoSQL databases.

**Benefits:** decisions based on data, better processes, and discovery of unusual events such as fraud.

## Write short notes on: Big Data. | 5 | 2080:12
Keywords: 3 V's; sources; challenges; Hadoop; analytics

*(2080 Q12 has two parts; part b, information retrieval, is in Unit 5.)*

**Big Data:** data too **large, fast and varied** for conventional DBMSs.

- **Volume:** a huge amount, needing storage on many machines.
- **Velocity:** it arrives quickly and must often be used at once.
- **Variety:** tables, JSON, text, images and video together.
- **Sources:** social media, sensors (IoT), transactions and web logs.
- **Challenges:** storage, processing time, wrong or incomplete data, and privacy.
- **Solutions:** distributed storage (HDFS), parallel processing (MapReduce, Spark) and NoSQL.
- **Uses:** recommendations, fraud detection, health care and smart cities.

```mermaid
flowchart LR
  S["Sources"] --> H["Store: HDFS"] --> P["Process: MapReduce"] --> I["Insights"]
```

**Example:** a telecom analyses billions of call records to predict which customers may leave.

## Write short notes on: MapReduce. | 5 | 2081:12
Keywords: programming model; map; shuffle and sort; reduce; key-value pairs; fault tolerance; data locality; word count

*(2081 Q12 has two parts; part b, multimedia database, is in Unit 5.)*

**MapReduce** is a programming model and framework for **parallel processing of very large data on a cluster**.

```mermaid
flowchart LR
  I["Input"] --> M1["Map"]
  I --> M2["Map"]
  M1 --> S["Shuffle and sort"]
  M2 --> S
  S --> R["Reduce"] --> O["Output"]
```

- **Map:** `map(k1, v1) → list(k2, v2)`. Each task reads one split of the input and gives out key-value pairs.
- **Shuffle and sort:** the framework brings all values of one key together.
- **Reduce:** `reduce(k2, list(v2)) → list(k3, v3)`. The values of each key are combined into the result.

The programmer writes only map and reduce; the framework divides the work, runs it in parallel and handles failures.

**Word count** for "deer bear river / car car river / deer car bear":

| Stage | Output |
|---|---|
| Map | (deer,1), (bear,1), (river,1), ... |
| Shuffle | car → [1,1,1] |
| Reduce | bear 2, car 3, deer 2, river 2 |

**Advantages:** scales to thousands of machines; failed tasks are run again (*fault tolerance*); the program runs where the data is (*data locality*).

**Limitations:** only batch processing, and much disk I/O because intermediate results are written to disk.

## Write short notes on: CAP theorem. | 5 | 2079:12
Keywords: consistency; availability; partition tolerance; two of three; CP; AP; eventual consistency

*(2079 Q12 has two parts; part b, deductive database, is in Unit 5.)*

In a distributed system with replicated data, **at most two** of **Consistency**, **Availability** and **Partition tolerance** can be guaranteed (Brewer).

```mermaid
flowchart TD
  CAP --> C["C: same latest data"]
  CAP --> A["A: every request answered"]
  CAP --> P["P: survives network split"]
```

- **CP systems:** refuse some requests during a partition to stay consistent (HBase, MongoDB).
- **AP systems:** always answer, possibly with old data that is corrected later (Cassandra, DynamoDB).
- **CA systems:** possible only without partitions, so a single-site RDBMS.
- **In practice:** partitions are unavoidable, so the real choice is **C or A**.

**Example:** a bank prefers CP; a "like" counter prefers AP.

## Explain the four types of NoSQL systems. | 5 | predicted
Keywords: document; key-value; column family; graph; MongoDB; DynamoDB; HBase; Neo4j

| Type | Data model | Example system | Use |
|---|---|---|---|
| **Document** | JSON documents in collections | MongoDB, CouchDB | Catalogs, profiles |
| **Key-value** | key → opaque value | DynamoDB, Redis | Sessions, caching |
| **Column** | row key, column families, versions | Bigtable, HBase, Cassandra | Logs, analytics |
| **Graph** | nodes and edges | Neo4j | Social networks |

```mermaid
flowchart TD
  N["NoSQL"] --> D["Document"]
  N --> K["Key-value"]
  N --> C["Column"]
  N --> G["Graph"]
```

```json
{ "_id": "E1", "name": "Ram", "projects": [ { "pname": "X" } ] }
```

```text
Key-value : put("session:42", "...")      get("session:42")
Column    : row 'E1', info:name = 'Ram', job:title = 'DBA'
Graph     : MATCH (a {name:'Ram'})-[:FRIEND]->(b) RETURN b.name
```

**Explanation**

- **Document store:** each item is a self-describing document that may contain lists and nested objects, and can be searched by any field.
- **Key-value store:** a value is found only by its unique key, like a numbered locker. It is the simplest and fastest.
- **Column-family store:** related columns are stored together, and rows may have different columns. It suits huge, write-heavy data.
- **Graph store:** nodes are things and edges are relationships. Connections are followed without joins.

## Explain Hadoop and the HDFS architecture. | 5 | predicted
Keywords: open source; commodity hardware; HDFS; NameNode; DataNode; block 128 MB; replication 3; YARN; MapReduce

**Hadoop** is an open-source framework for **distributed storage and processing** of big data on commodity machines.

```mermaid
flowchart TD
  C["Client"] --> NN["NameNode: metadata"]
  C --> D1["DataNode 1"]
  C --> D2["DataNode 2"]
  C --> D3["DataNode 3"]
  D1 -.heartbeat.-> NN
  D2 -.heartbeat.-> NN
  D3 -.heartbeat.-> NN
```

**Core:** HDFS (storage), YARN (resources), MapReduce (processing), Common (libraries).

**Main parts**

- **HDFS:** stores a file as **128 MB blocks**, each kept in **3 copies** on different nodes.
- **NameNode (master):** keeps the metadata: file names and the location of each block. It does not hold the data.
- **DataNode (worker):** stores the blocks and sends a regular *heartbeat*. If it stops, its blocks are copied elsewhere.
- **YARN:** shares CPU and memory among jobs.
- **MapReduce:** processes the data in parallel.

**Example:** a 1 GB file = 8 blocks = 24 stored block copies.

**Why Hadoop:** scalable, cheap, fault tolerant, handles any data format.

## Explain the types of distributed database systems. | 5 | predicted
Keywords: homogeneous; heterogeneous; federated; multidatabase; autonomy; global schema

Classified by **distribution, autonomy and heterogeneity**.

```mermaid
flowchart TD
  D["DDBS"] --> H["Homogeneous"]
  D --> X["Heterogeneous"]
  X --> F["Federated"]
  X --> M["Multidatabase"]
```

| Type | Features | Example |
|---|---|---|
| Homogeneous | Same DBMS at all sites, one global schema | Oracle at every branch |
| Heterogeneous | Different DBMSs or models | MySQL + Oracle + hierarchical |
| Federated | Autonomous sites share a federated schema | Two universities sharing course data |
| Multidatabase | No global schema; built by the query when needed | Ad hoc access to independent systems |

**Explanation**

- **Homogeneous:** easy to manage, because all sites run the same software. It may be *autonomous* (sites work independently and exchange messages) or *non-autonomous* (a central DBMS coordinates).
- **Heterogeneous:** needs **middleware** to translate queries and data between different systems.
- **Federated and multidatabase:** both keep the sites independent; the difference is whether a permanent shared schema exists.

## Explain the data fragmentation techniques with examples. | 5 | predicted
Keywords: horizontal; vertical; hybrid; primary key repeated; union; join; σ and π

**Data fragmentation** divides a relation into smaller parts (**fragments**) that can be stored at different sites.

```eer
canvas 660 150
grid 20 15 180 100 4 4 * 1,2 Horizontal: some rows
grid 240 15 180 100 4 4 1,2 * Vertical: some columns
grid 460 15 180 100 4 4 1,2 1,2 Hybrid: some of both
```

**1. Horizontal:** divides the **rows** by a condition. All fragments have the same columns. Rebuilt with **UNION**.
*Example:* EMPLOYEE with Eid 1 to 100 at Site A, and 101 to 200 at Site B.

**2. Vertical:** divides the **columns**. Each fragment repeats the **primary key**. Rebuilt with **JOIN**.
*Example:* PRODUCT(Pid, Pname, Category, Price, Stock) becomes F1(**Pid**, Pname) and F2(**Pid**, Category, Price, Stock).

**3. Hybrid (mixed):** uses both.
*Example:* SALES is first divided by rows (Sid 1 to 500, 501 to 1000), and each part by columns: (**Sid**, Pid, Cid) and (**Sid**, Date, Qty, Total).

**Correctness:** the fragments must be complete, reconstructable and disjoint (except for the repeated key).

## Explain the three-tier client-server architecture. | 5 | predicted
Keywords: presentation tier; application tier; database tier; HTTP; ODBC, JDBC; business logic

A **three-tier architecture** divides a database application into three layers, each with its own job.

```mermaid
flowchart TD
  C["Client: presentation tier (browser, HTML, JavaScript)"] <-->|"HTTP"| A["Application server: business logic (Java, Python)"]
  A <-->|"ODBC, JDBC, SQL/CLI"| D[("Database server: queries and transactions")]
```

- **Presentation tier (client):** shows the interface, accepts the user's input and displays results.
- **Application tier:** holds the business rules. It checks identity and security, decides which queries are needed and formats the results.
- **Database tier:** runs the queries and updates, manages transactions and returns the data.

**Example.** In online banking the browser shows the form, the application server checks the balance and daily limit, and the database server records the transfer.

**Advantages**

- **Security:** users never reach the database directly.
- **Easy maintenance:** business rules change in one place.
- **Scalability:** more application servers can be added.
