# Model Answers — Unit 4: Distributed DB, NoSQL, Big Data ⭐⭐⭐

---

## A4.1 [10] Define distributed database. What are the benefits over centralized database? Explain availability, reliability and scalability. 
**Asked: 2079 Q3** · also 2080 Q3 (why DDB is important)

### Definition
A **distributed database (DDB)** is a **collection of multiple logically interrelated databases distributed over a computer network**. A **DDBMS** manages the DDB and makes distribution **transparent** to users.

```mermaid
flowchart TB
    subgraph NET["Computer network"]
    S1["Site 1 - DB1"]
    S2["Site 2 - DB2"]
    S3["Site 3 - DB3"]
    end
    S1 <--> S2
    S2 <--> S3
    S1 <--> S3
    U["Users / applications"] --> S1
    U --> S3
```

### Benefits over a centralized database
| Benefit | Explanation |
|---|---|
| **Local autonomy** | Each site manages its own data |
| **Improved performance** | Data kept near users → faster, less network traffic; **parallel processing** |
| **Higher availability** | Replicas keep data accessible even if a site fails |
| **Higher reliability** | No single point of failure; system continues with remaining sites |
| **Easier expansion (scalability)** | Add new sites without redesign |
| **Data sharing with transparency** | Users see one logical DB |
| **Lower communication/ cost** (local access) | |
| **Reflects organization** structure | |

### Availability, Reliability, Scalability
- **Availability:** probability the system is **continuously available** during a time interval. DDB uses **replication** — if one site is down, another copy serves the request → higher availability than a single central server.
- **Reliability:** probability that the system is **up (functioning correctly) at a particular moment**; DDB has **no single point of failure** → failure of one site/link affects only part of the system; **recovery** by replicas/logs.
- **Scalability:** ability to **grow** — **add nodes, data, users** (horizontal expansion) with little disruption and **linear performance gain**.

### Disadvantages (briefly)
Complex design, higher cost, security, harder concurrency control & recovery.

> **Why full marks:** definition + diagram + table of benefits + each of the 3 named features defined separately.

---

## A4.2 [10] List the types of transparency in distributed database. Explain the distributed database architecture. 
**Asked: 2082 Q2** · also 2080 Q3 (why important, what is transparency, types)

### Transparency
**Definition:** hiding the details of the distributed implementation from the user, so the DDB appears as a **single centralized DB**.

**Types**
1. **Distribution (network) transparency** — **location** + **naming** transparency.
2. **Replication transparency** — hides copies.
3. **Fragmentation transparency** — hides that relations are fragmented.
4. **Concurrency transparency** — concurrent transactions don't interfere.
5. **Failure transparency** — continues after site/link failure.
6. **Migration transparency** — data can move without app changes.
7. **Performance transparency** — optimizer chooses best strategy.
8. **Design/execution transparency** — user unaware of design & where it runs.

*(One-line example each; e.g., fragmentation: user writes `SELECT * FROM EMP` though EMP is split.)*

### Distributed database architecture
Give: **Parallel (shared-memory/disk/nothing)** → **Client-server** → **Peer-to-peer (GCS, fragmentation, allocation, local mapping schemas)** → **Federated**. Include the **peer-to-peer schema diagram** and **federated 5-level** diagram from notes §4.6 and the comparison table.

```mermaid
flowchart TD
    EXT["External schemas (user views)"] --> GCS["Global Conceptual Schema"]
    GCS --> FS["Fragmentation schema"]
    FS --> AL["Allocation schema"]
    AL --> L1["Local conceptual schema - Site 1"]
    AL --> L2["Local conceptual schema - Site 2"]
    L1 --> D1[("Local DB 1")]
    L2 --> D2[("Local DB 2")]
```
```mermaid
flowchart LR
    C1["Client 1"] --> AS["Application server"]
    C2["Client 2"] --> AS
    AS --> DB1[("DB server 1")]
    AS --> DB2[("DB server 2")]
```

> **Why full marks:** 8 types each with meaning; architecture described with ≥2 labelled diagrams and a table.

---

## A4.3 [10] Explain different distributed database architectures. What is data fragmentation? 
**Asked: 2081 Q3**
### Introduction
A DDB spreads data over several sites on a network; its **architecture** describes how the software components, data and processing are organised across those sites.

### 1. Parallel DB architectures (tightly coupled, one location, for speed)
- **Shared-memory:** all CPUs share one memory and disks (fast communication, limited scalability).
- **Shared-disk:** each CPU has private memory, disks are shared (fault-tolerant, disk contention).
- **Shared-nothing:** each node has own CPU+memory+disk, talks over network (**most scalable**; basis of distributed/NoSQL systems).

### 2. Client–server architecture
Work is split: **client** = user interface + application logic; **server** = data storage, query processing, transactions.
- **2-tier:** client ⇄ DB server. **3-tier:** client ⇄ application/web server ⇄ DB server (better security, scalability).
```mermaid
flowchart LR
    C1["Client 1"] --> AS["Application server"]
    C2["Client 2"] --> AS
    AS --> D1[("DB server 1")]
    AS --> D2[("DB server 2")]
```

### 3. Peer-to-peer (general DDB) architecture
All sites are equal (each is client and server). Schemas: **External schemas → Global conceptual schema (GCS) → Fragmentation schema → Allocation schema → Local conceptual/internal schemas at each site.**
```mermaid
flowchart TD
    EXT["External schemas"] --> GCS["Global conceptual schema"]
    GCS --> FS["Fragmentation schema"]
    FS --> AL["Allocation schema"]
    AL --> L1["Local schema Site 1"]
    AL --> L2["Local schema Site 2"]
```

### 4. Federated (multidatabase) architecture
Autonomous, possibly heterogeneous DBs combined through a **five-level schema architecture:** Local schema → Component schema → Export schema → Federated schema → External schema.
```mermaid
flowchart BT
    A["Local schema A"] --> CA["Component schema A"] --> EA["Export schema A"] --> F["Federated schema"]
    B["Local schema B"] --> CB["Component schema B"] --> EB["Export schema B"] --> F
    F --> X["External schemas"]
```

| Architecture | Key idea | Autonomy |
|---|---|---|
| Client-server | specialised clients and servers | Low |
| Peer-to-peer | equal sites + global conceptual schema | Medium |
| Federated | independent DBs + export/federated schema | High |

### Data fragmentation
**Fragmentation** = dividing a relation into smaller units (**fragments**) stored at different sites, for locality, performance and parallelism.
- **Horizontal** (subset of rows, σ, rebuilt by **UNION**), e.g. `σ Dno=5 (EMPLOYEE)`.
- **Vertical** (subset of columns incl. PK, π, rebuilt by **JOIN**), e.g. `π Ssn,Name (EMPLOYEE)`.
- **Mixed** = both.
- Correct fragmentation = **complete, reconstructable, disjoint**.

> **Why this scores full marks:** all architecture kinds with 4 diagrams + table, then fragmentation with types and rules.

---

## A4.4 [5] Discuss the replication and allocation techniques for distributed database design. 
**Asked: 2082 Q4**

**Replication** = storing copies of data (relations/fragments) at multiple sites.
- **No replication** — each fragment at only one site: easy updates, **poor availability**.
- **Full replication** — whole DB at **every** site: **max availability & fast reads**, **slow/complex updates**, high storage.
- **Partial replication** — some fragments replicated, others not: **compromise**.
**Replication schema** = description of which fragments are replicated where.

**Allocation** = assigning **each fragment/replica to a site**. Techniques:
1. **Centralized** — whole DB at one site.
2. **Partitioned (fragmented)** — fragments at different sites, no replicas.
3. **Partial replication** — some replicated.
4. **Full replication** — everything everywhere.

**Design decisions depend on:** read vs update frequency, availability needs, site storage, network cost, locality of access. **Read-heavy → replicate more; update-heavy → replicate less.**

| Technique | Availability | Update cost | Storage |
|---|---|---|---|
| No replication | Low | Low | Low |
| Partial | Medium | Medium | Medium |
| Full | High | High | High |

---

## A4.5 [5] Define fragmentation. Explain horizontal fragmentation with an example. / Why fragmentation is carried out? Difference between horizontal and vertical. 
**Asked: 2080 Q9, 2079 Q9** (also 2081 Q3 part)

**Definition:** Fragmentation is **dividing a relation into smaller logical units (fragments)** that can be stored at different sites.
**Why:** locality of access, better performance (smaller data, parallel execution), reduced data transfer, security, storage efficiency.

**Horizontal fragmentation:** subset of **tuples**, defined by **selection σ**; reconstruct by **UNION**.
EMPLOYEE(Ssn, Name, Salary, Dno): 
- **EMP_5 = σ Dno=5 (EMPLOYEE)** → Site A; **EMP_4 = σ Dno=4 (EMPLOYEE)** → Site B; **EMPLOYEE = EMP_5 ∪ EMP_4**.

| Ssn | Name | Dno | → fragment |
|---|---|---|---|
| 1 | Ram | 5 | EMP_5 (Site A) |
| 2 | Sita | 4 | EMP_4 (Site B) |
| 3 | Hari | 5 | EMP_5 |
| 4 | Gita | 4 | EMP_4 |

**Vertical fragmentation:** subset of **attributes** by **projection π** (each includes **PK**); reconstruct by **JOIN**. e.g., π Ssn,Name and π Ssn,Salary,Dno.

| Horizontal | Vertical |
|---|---|
| Rows (σ) | Columns (π) |
| Reconstruct with **UNION** | Reconstruct with **JOIN** |
| Same schema in each fragment | Different attributes + common PK |
| Split by region/department | Split by application needs/security |

**Correctness:** completeness, reconstruction, disjointness. **Mixed** = both.

```mermaid
flowchart LR
    T["EMPLOYEE table"] -->|"horizontal: σ Dno=5 / σ Dno=4"| H1["Fragment rows 1,3"]
    T --> H2["Fragment rows 2,4"]
    T -->|"vertical: π Ssn,Name / π Ssn,Salary,Dno"| V1["Fragment cols Ssn,Name"]
    T --> V2["Fragment cols Ssn,Salary,Dno"]
```

---

## A4.6 [5] State CAP theorem. / What is the CAP theorem? Explain. / Short note: CAP theorem 
**Asked: 2082 Q5, 2081 Q8, 2079 Q12a**

**Statement:** In a **distributed data store**, it is **impossible to simultaneously guarantee all three** — **Consistency, Availability, Partition tolerance**; at most **two** can be satisfied.
- **C** — all nodes see the **same, latest data**; every read returns the most recent write.
- **A** — every request gets a **non-error response** (even if some nodes are down).
- **P** — the system **continues operating** despite **network partitions/message loss**.

```mermaid
flowchart TD
    C(("C Consistency"))
    A(("A Availability"))
    P(("P Partition tolerance"))
    C --- A
    A --- P
    P --- C
```
**Triangle sides:** **CA** (side C–A): RDBMS single-node (MySQL, PostgreSQL) — no partition tolerance. **CP** (C–P): MongoDB, HBase, Redis — sacrifice availability. **AP** (A–P): Cassandra, DynamoDB, CouchDB — sacrifice strong consistency → **eventual consistency (BASE)**.

**Why:** during a partition a node must either **reject/wait (lose A)** or **return possibly stale data (lose C)**.
**Conclusion:** since partitions are unavoidable in networks, designers choose **CP or AP** according to application needs (banking → CP; social feed → AP).

---

## A4.7 [5] Explain the features / characteristics of NoSQL systems. Why is NoSQL essential? 
**Asked: 2082 Q6, 2080 Q10, 2079 Q10**

**NoSQL ("Not Only SQL")**: non-relational, distributed, horizontally scalable DBs for large, varied data.

**Why essential:** Big Data (volume, velocity, variety); **horizontal scaling** on cheap hardware; **flexible schema**; **high availability**; low latency web-scale apps; fits JSON/object data.

**Characteristics:**
1. **Scalability** — horizontal, **sharding**.
2. **Availability, replication, eventual consistency** (BASE).
3. **Schema-less / flexible**, self-describing (JSON).
4. **Less powerful query languages** — often no joins / SQL-like only.
5. **Versioning** — multiple versions with timestamps.
6. **High performance access** via hashing/key lookups.
7. **Distributed, open-source, commodity hardware**.

| RDBMS | NoSQL |
|---|---|
| Fixed schema | Flexible |
| Vertical scale | Horizontal |
| ACID | BASE |
| Joins | Few/no joins |

> *Full marks tip:* mention **BASE vs ACID** and **4 categories** in one line.

---

## A4.8 [5] Big Data? 3 V's? 
**Asked: 2081 Q9, 2080 Q12a**

**Big Data** = datasets so **large, fast, and varied** that traditional DBMS can't store/process them efficiently.
**3 V's:** **Volume** (TB–PB size), **Velocity** (speed of generation/processing: streams, IoT), **Variety** (structured, semi-, unstructured: text, images, video).
Extra: **Veracity, Value**.
**Technologies:** Hadoop, MapReduce, Spark, NoSQL. **Applications:** recommendations, fraud detection, healthcare, smart cities.
**Challenges:** storage, processing speed, quality, privacy, integration.

---

## A4.9 [5] Short note: MapReduce 
**Asked: 2081 Q12a**

**MapReduce** is a **programming model and framework for parallel processing of huge datasets on a cluster**; user writes **map** and **reduce** functions, framework handles distribution, scheduling, **fault tolerance**.
- **map(k1,v1) → list(k2,v2)**; **shuffle & sort**; **reduce(k2, list(v2)) → list(v3)**.

```mermaid
flowchart LR
    I["Input splits"] --> M1["Map"]
    I --> M2["Map"]
    M1 --> SH["Shuffle and sort"]
    M2 --> SH
    SH --> R1["Reduce"]
    SH --> R2["Reduce"]
    R1 --> O["Output"]
    R2 --> O
```
**Word count:** input "deer bear river / car car river / deer car bear" → map emits (word,1) → shuffle groups → reduce sums → **bear 2, car 3, deer 2, river 2**.
**Advantages:** scalable, fault tolerant, data locality, simple. **Limitations:** batch, disk-heavy, poor for iterative work.

---

## A4.10 [5] *(PREDICTED)* Explain the types (categories) of NoSQL: document, key-value, column, graph. 
```mermaid
flowchart TD
    N["NoSQL"] --> D["Document: MongoDB"]
    N --> K["Key-value: Redis, DynamoDB"]
    N --> C["Column: Cassandra, HBase"]
    N --> G["Graph: Neo4j"]
```
1. **Document-based:** data as self-describing **JSON/BSON documents** in collections, no fixed schema, nested. `{ "_id":"E1", "name":"Ram", "projects":[{"pname":"X","hrs":10}] }`. Query: `db.employee.find({name:"Ram"})`. *Use:* CMS, catalogs, profiles. *Products:* MongoDB, CouchDB.
2. **Key-value:** **key → opaque value**; operations get/put/delete; like a distributed hash table; fastest, simplest. *Use:* caching, sessions, carts. *Products:* Redis, DynamoDB, Riak.
3. **Column-based (wide-column):** data grouped in **column families** by row key; rows can have different columns; efficient for aggregates over huge data. *Use:* analytics, logs, time series. *Products:* Cassandra, HBase, BigTable.
4. **Graph-based:** **nodes (entities) + edges (relationships)** with properties; fast traversals (Cypher). `(Ram)-[:FRIEND]->(Sita)`. *Use:* social networks, recommendation, fraud. *Product:* Neo4j.

| Type | Model | Best for | Example |
|---|---|---|---|
| Document | JSON docs | varied objects | MongoDB |
| Key-value | key→value | cache/session | Redis |
| Column | column families | analytics | Cassandra |
| Graph | nodes+edges | relationships | Neo4j |

> **Why this scores full marks:** all four named in the syllabus, each with model + example + use case.

## A4.11 [5] *(PREDICTED)* Hadoop and HDFS 
Answer = notes §4.12 (components table, HDFS NameNode/DataNode diagram, ecosystem, why Hadoop).

## A4.12 [5] *(PREDICTED)* Types of distributed database systems (homogeneous / heterogeneous / federated) 
Answer = notes §4.2 table.
