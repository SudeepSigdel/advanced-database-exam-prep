# Unit 4 — Distributed Databases, NoSQL Systems and Big Data (12 hrs) ⭐⭐⭐

> 🔥 Biggest unit (12 hrs). **Distributed DB asked 4/4 years, NoSQL/CAP 4/4 years.**

---

# PART A — DISTRIBUTED DATABASES

## 4.1 Distributed Database Concepts & Advantages ⭐⭐⭐
**Asked in:** 2080 (Q3), 2079 (Q3), 2082/2081 (Q2/Q3 as part)

**Simple idea:** Instead of one big database on one computer, keep **pieces of data on several computers (sites)** connected by a network, but let users feel like it is **one** database.

**Definitions**
- **Distributed Database (DDB):** a **collection of multiple, logically interrelated databases distributed over a computer network**.
- **Distributed DBMS (DDBMS):** software that **manages the DDB** and makes the distribution **transparent** to users.

```mermaid
flowchart TB
    subgraph Network["Communications network"]
    S1["Site 1<br/>Kathmandu<br/>DB + DBMS"]
    S2["Site 2<br/>Pokhara<br/>DB + DBMS"]
    S3["Site 3<br/>Biratnagar<br/>DB + DBMS"]
    end
    S1 <--> S2
    S2 <--> S3
    S1 <--> S3
    U1["User"] --> S1
    U2["User"] --> S3
```

### Advantages (benefits over centralized DB)
| Advantage | Explanation |
|---|---|
| **Management of distributed data with different levels of transparency** | Users unaware of where data is |
| **Increased reliability** | Probability that system is running (not down). One site fails → others continue |
| **Increased availability** | Probability that the system is **continuously available** during a time period; data replicated, so still accessible |
| **Improved performance** | Data near where used → **local access fast**, less network traffic; load shared |
| **Easier expansion / scalability** | Add new site/computer without disturbing the system |
| **Local autonomy** | Each site controls its own data |
| **Data sharing** | Controlled sharing among sites |

**Reliability vs Availability vs Scalability** (asked 2079)
- **Reliability** — system **keeps running correctly** (fault tolerance) — measured as probability of being *up*.
- **Availability** — system is **accessible when requested** — can be high thanks to replication; fails only if *all* copies are down.
- **Scalability** — ability to **grow** (add nodes/data/users) *without* major redesign: horizontal expansion.

### Disadvantages
Complex design & management · higher **cost** · **security** risks (network) · difficult **concurrency control & recovery** · **distributed query processing** & commit (2PC) overhead · data **integrity** harder.

### Why DDB is important? (2080)
Organizations are **geographically spread**; need local autonomy + global access; need performance, availability & growth.

---

## 4.2 Types of Distributed Database Systems ⭐
- **Homogeneous DDBS:** all sites run the **same DBMS software** (same OS/DBMS) — simpler.
- **Heterogeneous DDBS:** different sites run **different DBMSs / data models** — need translation (gateways/middleware).
- **Federated DB system (FDBS):** each server is an **independent, autonomous** DB, but there is a **limited global view** (federated schema).
- **Multidatabase system (MDBS):** **no global schema**, full local autonomy.

**Degree of homogeneity / autonomy / distribution** are the 3 dimensions (Elmasri).

| Homogeneous | Heterogeneous |
|---|---|
| Same DBMS at all sites | Different DBMSs |
| Easy to design | Complex: translation needed |
| Less local autonomy | High autonomy |

---

## 4.3 Transparency in DDBs ⭐⭐⭐
**Asked in:** 2082 (Q2), 2080 (Q3)

**Definition:** **Transparency** = **hiding the details of the distributed implementation** from the user so the system *appears* like a single centralized database.

**Types of transparency**
| Type | Meaning (what is hidden) | Example |
|---|---|---|
| **Distribution / Network transparency** | Hides **network** details: **Location transparency** (user needn't know where data is) and **Naming transparency** (same name used everywhere) | `SELECT * FROM EMP` works wherever EMP is |
| **Replication transparency** | Hides the existence of **multiple copies**; user thinks one copy | Updating EMP updates all replicas automatically |
| **Fragmentation transparency** | Hides that a relation is **split into fragments**; user queries the whole relation | `SELECT * FROM EMP` instead of EMP_F1 ∪ EMP_F2 |
| **Concurrency transparency** | Many transactions run simultaneously **without interfering** | Serializability across sites |
| **Failure transparency** | System continues despite site/link failure | Query is routed to a replica |
| **Migration transparency** | Data can **move** between sites without affecting applications | Move EMP from site 1 to 2 |
| **Performance transparency** | System performs as well as centralized; optimizer picks the best strategy | Distributed query optimizer |
| **Design / Execution transparency** | User unaware of design (fragmentation, allocation) or where the query executes | – |

*Elmasri groups: **Data organization transparency** (location + naming), **Replication transparency**, **Fragmentation transparency** (horizontal & vertical), **Design transparency**, **Execution transparency**.*

> 💡 **TIP:** In the exam, list **at least 6** types in a table with one-line meaning each, then draw a **user → DDBMS → sites** diagram.

---

## 4.4 Data Fragmentation ⭐⭐⭐
**Asked in:** 2081 (Q3), 2080 (Q9), 2079 (Q9)

**Simple idea:** Cut a big table into smaller **pieces (fragments)** and store each piece where it is used most.

**Definition:** **Fragmentation** = dividing a relation (table) into smaller logical units called **fragments**, which may be stored at different sites.

**Why fragmentation?**
- **Locality of access** – usage typically involves only a subset of a relation.
- **Performance** – smaller fragments → faster queries; less data transferred.
- **Parallelism** – subqueries on fragments run in parallel.
- **Security / efficiency** – only needed data stored per site.
- **Reduced storage** at each site.

### Types
```mermaid
flowchart TD
    F["Fragmentation"] --> H["Horizontal<br/>(subset of tuples/rows) - σ"]
    F --> V["Vertical<br/>(subset of attributes/columns) - π"]
    F --> M["Mixed / Hybrid<br/>(both)"]
    H --> DH["Derived horizontal<br/>(based on FK to parent fragment)"]
```

**1. Horizontal fragmentation:** splits **rows** by a **selection condition** (σ). Each fragment has a **subset of tuples**; same attributes.
**Reconstruction:** **UNION** of all fragments.

**Example.** EMPLOYEE(Ssn, Name, Salary, Dno)
| Ssn | Name | Salary | Dno |
|---|---|---|---|
| 1 | Ram | 30000 | 5 |
| 2 | Sita | 40000 | 4 |
| 3 | Hari | 25000 | 5 |
| 4 | Gita | 50000 | 4 |

- **EMP_D5 = σ Dno=5 (EMPLOYEE)** → rows 1, 3 (store at Site A)
- **EMP_D4 = σ Dno=4 (EMPLOYEE)** → rows 2, 4 (store at Site B)
- **EMPLOYEE = EMP_D5 ∪ EMP_D4**

**2. Vertical fragmentation:** splits **columns** by **projection** (π); each fragment must include the **primary key** (or tuple-ID) so the table can be rebuilt.
**Reconstruction:** **JOIN (natural join / outer join)** of fragments on key.
- **EMP_PERSONAL = π Ssn, Name (EMPLOYEE)**
- **EMP_PAY = π Ssn, Salary, Dno (EMPLOYEE)**
- **EMPLOYEE = EMP_PERSONAL ⋈ EMP_PAY** (on Ssn)

**3. Mixed (hybrid):** apply both, e.g., first horizontal by Dno, then vertical on each part.

**4. Derived horizontal fragmentation:** fragment a child table by **the fragmentation of its parent** (e.g., DEPENDENT fragmented the same way as EMPLOYEE via FK Essn).

### Correctness rules of fragmentation
1. **Completeness:** every data item in R is in **at least one** fragment.
2. **Reconstruction (lossless):** R can be rebuilt (union / join).
3. **Disjointness:** fragments don't overlap (horizontal: tuples; vertical: non-key attributes).

### Horizontal vs Vertical (asked 2079)
| Basis | Horizontal | Vertical |
|---|---|---|
| Divides | **Rows (tuples)** | **Columns (attributes)** |
| Operator | **Selection σ** | **Projection π** |
| Fragment contains | Same schema, subset of rows | Subset of attributes + **PK** |
| Rebuild with | **UNION** | **JOIN** |
| Used when | Different sites use different row groups (by region/dept) | Different applications use different attributes |
| Disjoint? | Yes (rows) | Only non-key attributes disjoint |
| Example | Employees by department | Name/address vs salary info |

> ⚠️ **COMMON MISTAKE:** Forgetting the **primary key in vertical fragments** — without it you can't reconstruct.

---

## 4.5 Data Replication & Allocation ⭐⭐⭐
**Asked in:** 2082 (Q4)

**Replication:** storing **copies** of data (relations or fragments) at **multiple sites**.

| Type | Description | Pros | Cons |
|---|---|---|---|
| **No replication (non-redundant)** | Each fragment at exactly one site | Easy updates; least storage | Low availability |
| **Full replication** | **Entire DB** copied at every site | **Highest availability**, fast reads, | Slow updates, high storage, sync overhead |
| **Partial replication** | **Some** fragments replicated, others not | Balance between both | Needs careful design |

**Advantages:** availability, reliability, faster reads (local), load balance.
**Disadvantages:** **update overhead** (keep copies consistent), more storage, concurrency control complexity.

**Allocation:** deciding **which fragment (or replica) is stored at which site** — decided from **data-access patterns, query frequencies, cost, storage & communication** limits.

**Allocation techniques:**
1. **Centralized** — one site holds the entire DB (not truly distributed).
2. **Partitioned (fragmented)** — DB divided into fragments, **each at one site** (no redundancy).
3. **Partial replication** — some fragments replicated at several sites.
4. **Complete (full) replication** — complete copy at each site.
5. **Hybrid/selective** — mix of the above.

**Design issue:** the **replication/allocation decision** = trade-off: **availability and read speed** vs **update cost and storage**. Information needed: database info (size, selectivity), application info (access frequency, site of request), network info (cost), computer-system info.

> 🔥 **IMPORTANT:** Rule: **read-heavy** → more replicas; **update-heavy** → fewer replicas.

---

## 4.6 Distributed Database Architectures ⭐⭐⭐
**Asked in:** 2082 (Q2), 2081 (Q3)

### (a) Parallel vs Distributed architecture
**Parallel DB** (tightly coupled, one location — for speed): 
- **Shared-memory**: all processors share one memory + disks. 
- **Shared-disk**: processors have private memory but share disks. 
- **Shared-nothing**: each node has its **own CPU, memory, disk**; communicate via network — **most scalable**, used in distributed/NoSQL.

```mermaid
flowchart LR
    subgraph SM["Shared memory"]
    P1["CPU"] --- M["Memory"]
    P2["CPU"] --- M
    M --- D1["Disk"]
    end
    subgraph SD["Shared disk"]
    A1["CPU+Mem"] --- DK["Disks"]
    A2["CPU+Mem"] --- DK
    end
    subgraph SN["Shared nothing"]
    B1["CPU+Mem+Disk"] --- B2["CPU+Mem+Disk"]
    B2 --- B3["CPU+Mem+Disk"]
    end
```

### (b) Client–Server architecture
Functionality split between **servers** (data management, query processing, transactions) and **clients** (UI, application logic).
- **Two-tier:** client (UI + app) ⇄ DB server.
- **Three-tier:** client (UI) ⇄ **application/web server** ⇄ **DB server** — better security/scalability.

```mermaid
flowchart LR
    C1["Client (UI)"] --> AS["Application / Web server"]
    C2["Client (UI)"] --> AS
    AS --> DB[("DB server")]
```

### (c) Peer-to-Peer (P2P) / General DDB architecture
All sites are **equal** (can act as client and server). Each site has: **user processor / local processor**. Uses schemas:
1. **Global conceptual schema (GCS)** – logical view of whole DB (as if not distributed)
2. **Fragmentation schema** – how GCS is divided
3. **Allocation schema** – which fragment at which site
4. **Local mapping schema** – maps fragments to local DB (local conceptual/internal schemas)

```mermaid
flowchart TD
    EXT["External schemas (user views)"] --> GCS["Global Conceptual Schema"]
    GCS --> FS["Fragmentation schema"]
    FS --> AL["Allocation schema"]
    AL --> L1["Local conceptual schema - Site 1"]
    AL --> L2["Local conceptual schema - Site 2"]
    L1 --> I1[("Local internal schema / DB 1")]
    L2 --> I2[("Local internal schema / DB 2")]
```

### (d) Federated database (multidatabase) architecture
Autonomous existing DBs combined with a five-level schema architecture:
**Local schema → Component schema (canonical model) → Export schema (part to share) → Federated schema (integrated view) → External schema (user view).**

```mermaid
flowchart BT
    L1["Local schema (Site A)"] --> C1["Component schema"] --> E1["Export schema"] --> F["Federated schema"]
    L2["Local schema (Site B)"] --> C2["Component schema"] --> E2["Export schema"] --> F
    F --> X1["External schema 1"]
    F --> X2["External schema 2"]
```

| Architecture | Key point | Autonomy |
|---|---|---|
| Client–server | Specialized clients/servers | Low |
| Peer-to-peer | Equal sites, global conceptual schema | Medium |
| Federated / multidatabase | Independent heterogeneous DBs, export schemas | **High** |

---

# PART B — NoSQL SYSTEMS

## 4.7 Introduction to NoSQL & Why Needed ⭐⭐⭐
**Asked in:** 2082 (Q6), 2080 (Q10), 2079 (Q10)

**Simple idea:** Traditional relational DBs struggle with giant, fast-growing, messy data (social media, e-commerce, IoT). **NoSQL ("Not Only SQL")** databases are built for **scale-out, flexibility and speed**.

**Definition:** **NoSQL** systems are **non-relational, distributed, horizontally scalable** databases designed to handle **large volumes of structured, semi-structured and unstructured data** with **flexible schemas** and high availability.

**Why NoSQL is essential (2079):**
- **Big Data**: massive volume, velocity & variety — RDBMS can't scale cheaply.
- **Horizontal scaling** on commodity hardware (RDBMS scale vertically).
- **Flexible/dynamic schema** — apps change quickly.
- **High availability** and fault tolerance through replication.
- **Low latency** for web-scale apps (Google, Amazon, Facebook).
- Match **object / JSON** application data (avoid object-relational impedance mismatch).

### Characteristics of NoSQL (use as "features" answer)
1. **Scalability (horizontal, via sharding)** — add servers; data distributed (**sharding**).
2. **Availability, replication and eventual consistency** — copies on multiple nodes; **BASE** model; updates propagate later.
3. **Replication models** — master–slave and master–master.
4. **Sharding of files / data partitioning** — spread across nodes for load balancing.
5. **High-performance data access** — hashing / range partitioning, **key lookups**.
6. **Not requiring a schema (schema-less / flexible)** — semi-structured; **self-describing** (JSON).
7. **Less powerful query languages** — often only key/id access, **no joins**; limited SQL-like.
8. **Versioning** — keep multiple versions of data (timestamps).
9. **Open source**, runs on **commodity** hardware, **distributed**.

### ACID vs BASE
| ACID (RDBMS) | BASE (NoSQL) |
|---|---|
| **A**tomicity | **B**asically **A**vailable |
| **C**onsistency | **S**oft state |
| **I**solation | **E**ventual consistency |
| **D**urability | |
| Strong consistency; vertical scaling | Availability first; horizontal scaling |

### RDBMS vs NoSQL
| Basis | RDBMS | NoSQL |
|---|---|---|
| Schema | Fixed | Dynamic |
| Scaling | Vertical | **Horizontal** |
| Data | Structured tables | Structured + semi + unstructured |
| Consistency | ACID | BASE (eventual) |
| Joins | Yes | Mostly no |
| Query | SQL | Varies (API, JSON, CQL) |

---

## 4.8 The CAP Theorem ⭐⭐⭐
**Asked in:** 2082 (Q5), 2081 (Q8), 2079 (Q12a)

**Statement (Eric Brewer):** In a **distributed data system**, it is **impossible** to guarantee all three of **Consistency, Availability and Partition tolerance** at the same time; **only two** of the three can be achieved simultaneously.

- **C — Consistency:** every read returns the **most recent write** (all nodes see the same data at the same time).
- **A — Availability:** every request receives a **(non-error) response**, even when some nodes are down.
- **P — Partition tolerance:** system keeps working despite **network partitions** (messages lost/delayed between nodes).

```mermaid
flowchart TD
    C(("C<br/>Consistency"))
    A(("A<br/>Availability"))
    P(("P<br/>Partition tolerance"))
    C --- A
    A --- P
    P --- C
    CA["CA: RDBMS single node (MySQL, PostgreSQL)"] -.-> C
    CP["CP: MongoDB, HBase, Redis"] -.-> P
    AP["AP: Cassandra, DynamoDB, CouchDB"] -.-> A
```
**Draw the triangle:** put C, A, P at corners; **sides** = CA, CP, AP; label examples.

| Combination | Sacrifices | Examples | Behaviour |
|---|---|---|---|
| **CA** | Partition tolerance | Single-node RDBMS (MySQL, PostgreSQL) | Not truly distributed |
| **CP** | Availability | MongoDB, HBase, Redis | On partition, some requests rejected to stay consistent |
| **AP** | Consistency (eventual) | Cassandra, DynamoDB, CouchDB | Always answers, may return stale data |

**Why only two? (simple proof):** Two nodes N1, N2, link breaks (partition). A client writes to N1 → N2 is stale. A read to N2: either **return stale data (lose C)** or **refuse/wait (lose A)**. You can't keep both since P is unavoidable.

> 🔥 **IMPORTANT:** In real distributed systems **P is a must** → real choice is **CP vs AP**.
> ⚠️ **COMMON MISTAKE:** Writing "you can choose any 2 freely" — in reality network partitions happen, so P cannot be dropped.
> 💡 **MNEMONIC:** *"C-A-P: pick Two, partition Pushes you to choose."*

---

## 4.9 Categories of NoSQL Systems ⭐⭐ (never asked yet — but in syllabus)

```mermaid
flowchart TD
    N["NoSQL systems"] --> D["Document-based<br/>MongoDB, CouchDB"]
    N --> K["Key-value stores<br/>Redis, DynamoDB, Riak"]
    N --> C["Column-based / wide-column<br/>Cassandra, HBase, BigTable"]
    N --> G["Graph-based<br/>Neo4j, JanusGraph"]
```

### 1. Document-based
- Stores data as **documents** (JSON/BSON/XML) — **self-describing**, nested, no fixed schema; documents grouped in **collections**; each has a unique **ID**.
- **Example doc:** `{ "_id": "E1", "name": "Ram", "projects": [ {"pname":"X","hrs":10} ] }`
- MongoDB: `db.employee.find({ "name": "Ram" })`
- **Use:** content management, catalogs, user profiles. 

### 2. Key-value stores
- Simplest: **key → value** (value is opaque: string, JSON, blob). Operations: **get(key), put(key,value), delete(key)**. Like a giant **hash table / dictionary**.
- Very fast, highly scalable. **Use:** caching, sessions, shopping carts. (Redis, DynamoDB, Riak.)

### 3. Column-based (wide-column)
- Data stored by **columns grouped into column families**, not by rows; rows may have different columns; good for **aggregate/analytic** queries over huge sets.
- Row key → column families → columns (with timestamps). (Cassandra, HBase.) **Use:** time-series, logs, analytics.

### 4. Graph-based
- Data as **nodes (entities) and edges (relationships)** with properties; efficient **traversals**. Query: Cypher. **Use:** social networks, recommendation, fraud detection, routing. (Neo4j.)

| Type | Data model | Best for | Examples |
|---|---|---|---|
| Document | JSON docs | Semi-structured, varied objects | MongoDB, CouchDB |
| Key-value | key → value | Caching, sessions | Redis, DynamoDB |
| Column | Column families | Huge analytical/time series | Cassandra, HBase |
| Graph | Nodes + edges | Relationship-heavy | Neo4j |

---

# PART C — BIG DATA, MAPREDUCE, HADOOP

## 4.10 Big Data ⭐⭐⭐
**Asked in:** 2081 (Q9), 2080 (Q12a)

**Definition:** **Big Data** refers to datasets so **large, fast-growing and varied** that **traditional DBMS and tools cannot capture, store, manage or analyze** them efficiently.

### The 3 V's (asked 2081)
| V | Meaning | Example |
|---|---|---|
| **Volume** | **Size** of data (TB → PB → ZB) | Facebook generates PBs/day |
| **Velocity** | **Speed** at which data is generated & must be processed (streams, real-time) | Stock ticks, sensor/IoT |
| **Variety** | **Different forms**: structured, semi-structured, unstructured (text, images, video, logs) | Tweets, CCTV video, tables |

Extra V's: **Veracity** (accuracy/trustworthiness), **Value** (usefulness of insights).

**Sources:** social media, sensors/IoT, transactions, logs, mobile, scientific data.
**Challenges:** storage, processing, quality, privacy/security, integration.
**Technologies:** Hadoop, HDFS, MapReduce, Spark, NoSQL (HBase, Cassandra), Hive.
**Applications:** recommendation systems, fraud detection, healthcare, smart cities, targeted ads.

---

## 4.11 MapReduce ⭐⭐⭐
**Asked in:** 2081 (Q12a)

**Simple idea:** "Divide and conquer" for huge data. Split the work into small **map** tasks running in parallel on many machines; then **reduce** tasks combine results.

**Definition:** **MapReduce** is a **programming model and framework** for processing **very large datasets in parallel** on a cluster using two user-defined functions: **map** and **reduce**.

- **map(k1, v1) → list(k2, v2)** — processes input records, emits **intermediate key-value pairs**.
- **Shuffle & sort** (by framework) — groups all values with the **same key**.
- **reduce(k2, list(v2)) → list(k3, v3)** — **aggregates** values per key.

```mermaid
flowchart LR
    I["Input data<br/>(split into blocks)"] --> M1["Map 1"]
    I --> M2["Map 2"]
    I --> M3["Map 3"]
    M1 --> SH["Shuffle and Sort<br/>(group by key)"]
    M2 --> SH
    M3 --> SH
    SH --> R1["Reduce 1"]
    SH --> R2["Reduce 2"]
    R1 --> O["Output (HDFS)"]
    R2 --> O
```

### Worked example — Word Count
Input: 
- Line 1: `deer bear river`
- Line 2: `car car river`
- Line 3: `deer car bear`

**Map output:** (deer,1) (bear,1) (river,1) (car,1) (car,1) (river,1) (deer,1) (car,1) (bear,1)
**Shuffle & sort (group):** bear→[1,1]; car→[1,1,1]; deer→[1,1]; river→[1,1]
**Reduce (sum):** **bear 2, car 3, deer 2, river 2**

**Pseudocode**
```
map(String key, String value):          // key=doc name, value=text
    for each word w in value:
        EmitIntermediate(w, "1")

reduce(String key, Iterator values):    // key=word, values=list of counts
    int result = 0
    for each v in values:
        result += ParseInt(v)
    Emit(key, result)
```
**Features:** parallel, **fault-tolerant** (re-run failed tasks), **data locality** (move code to data), scalable. **Limitations:** batch only, disk I/O heavy, not for iterative/real-time.

---

## 4.12 Hadoop ⭐⭐
**Definition:** **Apache Hadoop** is an **open-source framework** for **distributed storage and processing of Big Data** across clusters of **commodity hardware**.

**Core components**
| Component | Role |
|---|---|
| **HDFS** (Hadoop Distributed File System) | Storage: files split into **blocks (default 128 MB)**, **replicated (default 3×)** across nodes |
| **YARN** | **Resource management** & job scheduling |
| **MapReduce** | **Processing** engine |
| **Hadoop Common** | Shared libraries/utilities |

**HDFS architecture:** **NameNode** (master: **metadata** — file→blocks→nodes; namespace) + many **DataNodes** (slaves: store blocks, send heartbeats). **Secondary NameNode** – checkpoint helper.

```mermaid
flowchart TD
    CL["Client"] -->|metadata ops| NN["NameNode (master)<br/>namespace + block map"]
    CL -->|read/write blocks| DN1["DataNode 1<br/>B1 B3"]
    CL --> DN2["DataNode 2<br/>B1 B2"]
    CL --> DN3["DataNode 3<br/>B2 B3"]
    NN -.heartbeat/block report.- DN1
    NN -.- DN2
    NN -.- DN3
```
**Ecosystem:** **Hive** (SQL-like HiveQL), **Pig** (scripting), **HBase** (NoSQL column store), **Sqoop** (RDBMS import/export), **Flume**, **ZooKeeper**, **Spark**.
**Why Hadoop:** scalable, cost-effective, fault-tolerant (replication), handles all data variety, **write once read many**.

---

## Common mistakes & memory aids (Unit 4)
- ⚠️ Mixing **replication** (copies) with **fragmentation** (pieces).
- ⚠️ Saying NoSQL = "No SQL at all" — it means **Not Only SQL**.
- ⚠️ Forgetting PK in vertical fragments.
- 💡 **Fragmentation test:** **C-R-D** (Completeness, Reconstruction, Disjointness).
- 💡 **Horizontal = H = rows (σ, ∪); Vertical = V = columns (π, ⋈)**.
- 💡 **CAP examples:** *MongoDB = CP, Cassandra = AP, MySQL = CA.*
- 💡 **Big Data 3V:** *Volume, Velocity, Variety — "how much, how fast, how different".*
