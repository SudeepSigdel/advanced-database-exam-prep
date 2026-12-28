## List the types of transparency in distributed databases. Explain the distributed database architecture. | 10 | 2082:2
Keywords: location; naming; replication; fragmentation; design; execution; parallel (shared-nothing); client-server; peer-to-peer; global conceptual schema; federated

**Transparency** means hiding the details of distribution so users see one database.

| Type | Hides |
|---|---|
| Location | Where data is |
| Naming | Site-dependent names |
| Replication | Multiple copies |
| Fragmentation | Horizontal or vertical splitting |
| Design | How data was fragmented and allocated |
| Execution | Where the query runs |
| Concurrency | Other simultaneous transactions |
| Failure | Site and link failures |

**Example:** `SELECT * FROM EMP;` works although EMP is split across Kathmandu and Pokhara.

**Architectures**

*1. Parallel* (tightly coupled): shared memory, shared disk, **shared nothing** (most scalable).

*2. Client-server (three-tier):*

```mermaid
flowchart LR
  C["Client: UI"] <--> A["Application server"] <--> D[("Database servers")]
```

*3. Peer-to-peer:* all sites are equal, described by these schemas:

```mermaid
flowchart TD
  X["External schemas"] --> G["Global conceptual schema"]
  G --> F["Fragmentation and allocation schema"]
  F --> L1["Local conceptual schema 1"] --> I1["Local internal schema 1"]
  F --> L2["Local conceptual schema 2"] --> I2["Local internal schema 2"]
```

*4. Federated:* autonomous databases joined by five schema levels: local → component → export → federated → external.

| Architecture | Autonomy |
|---|---|
| Client-server | Low |
| Peer-to-peer | Medium |
| Federated | High |

## Explain the different distributed database architectures. What is data fragmentation? | 10 | 2081:3
Keywords: shared memory, shared disk, shared nothing; three-tier; peer-to-peer; federated; horizontal; vertical; mixed; reconstruction

**Architectures** describe how software, data and processing are organized over sites.

**1. Parallel:** processors at one place. *Shared memory* (fast, poor scaling), *shared disk*, *shared nothing* (each node has CPU, memory, disk; scales best).

**2. Client-server:** client handles interface and logic, server handles data. Two-tier or three-tier.

**3. Peer-to-peer:** external schemas over a **global conceptual schema**, then fragmentation and allocation schemas, then local schemas at every site.

**4. Federated (multidatabase):** existing autonomous, possibly different databases, integrated through local, component, export, federated and external schemas.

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

A correct fragmentation is **complete, reconstructable and disjoint**.

## Why is a distributed database important? What is transparency? Explain the types. | 10 | 2080:3
Keywords: geographically spread; availability; reliability; performance; expansion; local autonomy; location; replication; fragmentation

**Importance**

1. Organizations are **geographically spread** (branches in several cities).
2. **Availability and reliability:** failure of one site does not stop all.
3. **Performance:** data is near its users.
4. **Easy expansion:** add sites as needed.
5. **Local autonomy** with global sharing.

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

**Disadvantages:** complexity, cost, security, distributed concurrency control and recovery.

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

**Allocation depends on:** where queries originate, read and update frequency, availability needs, storage and network cost.

**Example.** A branch's employees are stored at that branch (allocation). The small, rarely changed DEPARTMENT table is copied to every branch (replication).

**Rule:** read-heavy data → replicate more; update-heavy data → replicate less.

## State the CAP theorem. | 5 | 2082:5
Keywords: Brewer; consistency; availability; partition tolerance; only two of three; CP; AP

**Statement (Brewer):** a distributed data system with replication **cannot guarantee all three** of consistency, availability and partition tolerance **at the same time**; at most two.

- **C:** every node sees the same, latest data.
- **A:** every request receives a response.
- **P:** the system continues despite network partitions.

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

## Explain the features of NoSQL systems. | 5 | 2082:6
Keywords: non-relational; horizontal scalability; sharding; replication; eventual consistency; schema-less; CRUD; versioning

**NoSQL (Not Only SQL)** systems are distributed, non-relational databases for very large and varied data.

**Features**

1. **Horizontal scalability** by adding nodes.
2. **Sharding** (partitioning) of data.
3. **Replication** for availability (master-slave, master-master).
4. **Eventual consistency** (BASE).
5. **Schema-less**, self-describing data (JSON).
6. **High performance** access by key (hashing or range partitioning).
7. **Simple query interfaces** (CRUD), usually without joins.
8. **Versioning** with timestamps.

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
| Scalability | Horizontal, while running |
| Availability | Replicated copies; eventual consistency |
| Replication models | Master-slave or master-master |
| Sharding | Records spread across nodes |
| Fast access | Hash or range partitioning on keys |

**Characteristics related to data and queries**

| Characteristic | Explanation |
|---|---|
| No required schema | Semi-structured, self-describing |
| Less powerful query language | CRUD API, limited joins |
| Versioning | Old values kept with timestamps |

```mermaid
flowchart LR
  A["Big web data"] --> B["Shard"] --> C["Replicate"] --> D["Serve by key"]
```

**Example:** a shopping cart in DynamoDB is stored under the user id, replicated, and read with one `get`.

## Why are NoSQL systems essential? What are their characteristics? | 5 | 2079:10
Keywords: big data; volume, velocity, variety; horizontal scaling; flexible schema; high availability; low latency

**Why essential**

- Relational systems are expensive to scale to **huge volumes**.
- Data arrives **fast** and in **varied** forms.
- Applications need **24×7 availability** and low latency.
- Schemas change frequently.
- Strict ACID guarantees are not always needed.

**Characteristics:** horizontal scalability, sharding, replication, eventual consistency, flexible schema, simple APIs, versioning.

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

**Why fragment:** applications use only part of a table; storing that part **near its users** reduces traffic, speeds queries, allows parallelism and improves security.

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

**Conditions:** complete (every row fits one condition) and disjoint (no row fits two).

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

Additional: **Veracity** (accuracy) and **Value**.

**Technologies:** Hadoop, HDFS, MapReduce, Spark, NoSQL.
**Applications:** recommendations, fraud detection, healthcare.

## Write short notes on: Big Data. | 5 | 2080:12
Keywords: 3 V's; sources; challenges; Hadoop; analytics

*(2080 Q12 has two parts; part b, information retrieval, is in Unit 5.)*

**Big Data:** data too **large, fast and varied** for conventional DBMSs.

- **3 V's:** Volume, Velocity, Variety.
- **Sources:** social media, IoT, transactions, logs.
- **Challenges:** storage, processing time, data quality, privacy.
- **Solutions:** distributed storage (HDFS), parallel processing (MapReduce, Spark), NoSQL.
- **Uses:** recommendation, fraud detection, smart cities.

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

- **map(k1, v1) → list(k2, v2)**
- **reduce(k2, list(v2)) → list(k3, v3)**

**Word count** for "deer bear river / car car river / deer car bear":

| Stage | Output |
|---|---|
| Map | (deer,1), (bear,1), (river,1), ... |
| Shuffle | car → [1,1,1] |
| Reduce | bear 2, car 3, deer 2, river 2 |

**Advantages:** scalable, fault tolerant (failed tasks are re-run), **data locality**.
**Limitations:** batch processing, heavy disk I/O.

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

- **CP:** reject requests to stay consistent (HBase).
- **AP:** answer with possibly stale data (Cassandra).
- Partitions are unavoidable, so the choice is **C or A**.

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

**HDFS:** files are split into **128 MB blocks**, each **replicated 3 times**. The **NameNode** holds metadata; **DataNodes** hold blocks.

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
