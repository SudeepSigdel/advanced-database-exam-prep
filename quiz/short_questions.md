# Rapid-Fire Short Questions (click to reveal)

Try to answer aloud or in writing **before** opening.

## Unit 1 — EER, Relational, Files

<details><summary>1. Define specialization and generalization in one line each.</summary>

**Specialization** = top-down: split a superclass into subclasses by distinguishing features. **Generalization** = bottom-up: merge classes with common features into a superclass.
</details>

<details><summary>2. Name the two main constraints on specialization/generalization.</summary>

**Disjointness (disjoint d / overlapping o)** and **Completeness (total — double line / partial — single line)**.
</details>

<details><summary>3. What is a union type (category)? Give an example.</summary>

Subclass whose members come from the **union of different superclasses**; OWNER ⊂ PERSON ∪ COMPANY ∪ BANK (a member is in only one superclass).
</details>

<details><summary>4. What is aggregation?</summary>

Treating a **relationship + its entities as a single higher-level entity** so it can participate in another relationship ("part-of").
</details>

<details><summary>5. Which EER→relational option for overlapping, partial specialization?</summary>

**8A** (superclass + subclass tables) or **8D** (single table with Boolean flags). Not 8B.
</details>

<details><summary>6. Where does the FK go in a 1:N relationship?</summary>

On the **N side**.
</details>

<details><summary>7. How do you map a multivalued attribute?</summary>

A **new relation** (attribute + FK to owner); PK = (FK, attribute).
</details>

<details><summary>8. What is hashing and its main limitation?</summary>

Computing a record's address with h(K) (e.g., K mod M) → ~1 access for equality search. **Limitation:** collisions; unsuitable for range queries.
</details>

<details><summary>9. Name 3 collision resolution techniques.</summary>

**Open addressing (linear probing), chaining, multiple hashing.**
</details>

<details><summary>10. Dense vs sparse index?</summary>

Dense: entry for **every record**; sparse: entry for **only some (one per block)**. Primary index is sparse.
</details>

<details><summary>11. What is a multilevel index and its search cost?</summary>

Index built on the first-level index (repeat until 1 block). Cost = **t + 1** block accesses (t = levels).
</details>

<details><summary>12. B-tree vs B+-tree?</summary>

B+-tree stores data pointers **only in leaves**, leaves are **linked** (range queries), higher fan-out.
</details>

<details><summary>13. Primary file organization — name the types.</summary>

**Heap, sorted (sequential), hashed** (also clustered).
</details>

<details><summary>14. Compute: r = 30,000, B = 1024, R = 100. bfr and blocks?</summary>

bfr = ⌊1024/100⌋ = **10**; b = 30,000/10 = **3000**.
</details>

## Unit 2 — Object DB

<details><summary>15. What is an OID?</summary>

System-generated **unique, immutable** object identifier, independent of attribute values.
</details>

<details><summary>16. List the type constructors.</summary>

**Atom, struct (tuple), set, bag, list, array.**
</details>

<details><summary>17. Set vs bag vs list?</summary>

Set: unordered, no duplicates; Bag: unordered, duplicates; List: ordered, duplicates.
</details>

<details><summary>18. What does ODMG consist of?</summary>

**Object model, ODL, OQL, language bindings (C++, Java, Smalltalk).**
</details>

<details><summary>19. Object vs literal in ODMG?</summary>

Object has **OID**, mutable; literal has **no OID**, immutable.
</details>

<details><summary>20. What is the extent of a class?</summary>

The **set of all current instances** of that class.
</details>

<details><summary>21. What are the two ways of making an object persistent in ODMG?</summary>

**Naming** (give a unique persistent name = entry point) and **reachability** (reachable from a persistent object).
</details>

<details><summary>22. Write an OQL query: names of employees in "Research".</summary>

`SELECT e.name FROM e IN all_employees WHERE e.works_for.dname = "Research";`
</details>

<details><summary>23. Name 4 object features added to SQL (SQL:1999).</summary>

**UDTs, REF types, collection types (ARRAY/MULTISET), inheritance (UNDER), methods, LOBs.**
</details>

<details><summary>24. OODB vs ORDB in one line?</summary>

OODB = pure object model (OQL/ODL, OIDs); ORDB = relational model extended with objects (SQL).
</details>

## Unit 3 — Query Processing

<details><summary>25. List query processing steps.</summary>

Scan/parse/validate → translate to relational algebra (query tree) → optimize → code generation → runtime execution.
</details>

<details><summary>26. Why convert SQL to relational algebra?</summary>

Algebra is procedural, has equivalence rules, maps to algorithms, gives a tree for optimization & cost estimation.
</details>

<details><summary>27. What is heuristic optimization?</summary>

Rule-based transformation of the query tree to a cheaper equivalent **without cost estimates**: select/project early, join late.
</details>

<details><summary>28. List the 6 heuristic steps.</summary>

1 Break up selects · 2 Push selects down · 3 Rearrange leaves (most restrictive first) · 4 × + σ → ⋈ · 5 Push projects down · 6 Identify pipelining subtrees.
</details>

<details><summary>29. What is a query tree?</summary>

Tree with **relations as leaves** and **algebra operations as internal nodes**; root gives the result; executed bottom-up.
</details>

<details><summary>30. Define cost-based optimization & its cost components.</summary>

Choose cheapest plan using catalog statistics. Components: **disk access, storage, computation, memory, communication**.
</details>

<details><summary>31. Compute nested-loop join cost: b_R=2000, b_S=10, nB=3 (S outer).</summary>

10 + ⌈10/1⌉×2000 = **20,010** (R outer = 22,000).
</details>

<details><summary>32. Difference between query processing and query optimization?</summary>

Processing = whole pipeline; optimization = one step choosing the cheapest plan.
</details>

<details><summary>33. Pipelining vs materialization?</summary>

Pipelining passes tuples directly to next operator; materialization stores intermediate results on disk.
</details>

## Unit 4 — Distributed, NoSQL, Big Data

<details><summary>34. Define a distributed database.</summary>

Collection of **logically related databases spread over a computer network**, managed by a DDBMS giving transparency.
</details>

<details><summary>35. List advantages of DDB.</summary>

Local autonomy, availability, reliability, performance, scalability/expansion, data sharing.
</details>

<details><summary>36. List types of transparency.</summary>

Distribution (location+naming), replication, fragmentation, concurrency, failure, migration, performance, design/execution.
</details>

<details><summary>37. Horizontal vs vertical fragmentation?</summary>

Horizontal = rows by σ, rebuilt by UNION; vertical = columns by π (with PK), rebuilt by JOIN.
</details>

<details><summary>38. Rules for correct fragmentation?</summary>

**Completeness, reconstruction, disjointness.**
</details>

<details><summary>39. Types of replication?</summary>

**No replication, full replication, partial replication.**
</details>

<details><summary>40. Name DDB architectures.</summary>

Parallel (shared-memory/disk/nothing), **client–server**, **peer-to-peer**, **federated/multidatabase**.
</details>

<details><summary>41. Homogeneous vs heterogeneous DDBS?</summary>

Same DBMS at all sites vs different DBMSs/data models.
</details>

<details><summary>42. State the CAP theorem.</summary>

A distributed system can guarantee **at most two** of **Consistency, Availability, Partition tolerance**.
</details>

<details><summary>43. CP vs AP examples?</summary>

CP: MongoDB, HBase, Redis. AP: Cassandra, DynamoDB, CouchDB. CA: single-node RDBMS.
</details>

<details><summary>44. Characteristics of NoSQL?</summary>

Horizontal scalability (sharding), availability/replication/eventual consistency, schema-less, limited query language, versioning, BASE.
</details>

<details><summary>45. Four NoSQL categories with examples?</summary>

Document (MongoDB), key-value (Redis/DynamoDB), column (Cassandra/HBase), graph (Neo4j).
</details>

<details><summary>46. ACID vs BASE?</summary>

ACID = Atomicity, Consistency, Isolation, Durability (strong); BASE = Basically Available, Soft state, Eventual consistency.
</details>

<details><summary>47. What are the 3 V's of Big Data?</summary>

**Volume, Velocity, Variety.**
</details>

<details><summary>48. What are map and reduce functions?</summary>

map(k1,v1) → list(k2,v2); reduce(k2, list(v2)) → list(v3). Framework does shuffle & sort in between.
</details>

<details><summary>49. Word count result for "a b a c b a"?</summary>

**a 3, b 2, c 1.**
</details>

<details><summary>50. Components of Hadoop?</summary>

**HDFS, YARN, MapReduce, Hadoop Common**; ecosystem: Hive, Pig, HBase, Sqoop, Spark.
</details>

<details><summary>51. NameNode vs DataNode?</summary>

NameNode = master, stores metadata; DataNodes = store blocks (128 MB, replicated ×3).
</details>

## Unit 5 — Advanced Models

<details><summary>52. Define active database and ECA.</summary>

DBMS with rules that fire automatically on events: **Event → Condition → Action**.
</details>

<details><summary>53. What is a trigger? Give uses.</summary>

Stored rule fired automatically by an event. Uses: integrity/business rules, auditing, derived data, notifications, security, replication.
</details>

<details><summary>54. Write the skeleton of CREATE TRIGGER.</summary>

`CREATE TRIGGER t {BEFORE|AFTER} {INSERT|UPDATE|DELETE} ON tbl FOR EACH ROW WHEN (cond) BEGIN ... END;`
</details>

<details><summary>55. Valid time vs transaction time?</summary>

Valid = when true in the real world (user-supplied); transaction = when stored in DB (system-supplied). Both = bitemporal.
</details>

<details><summary>56. How do spatial DBs differ from regular DBs?</summary>

Geometric types, spatial operators (topological/directional/metric), spatial indexes (R-tree), map output, GIS applications.
</details>

<details><summary>57. Types of spatial analysis?</summary>

Measurements, spatial analysis/statistics, flow analysis, location analysis, terrain analysis, search.
</details>

<details><summary>58. What is an R-tree?</summary>

Spatial index grouping nearby objects into nested **minimum bounding rectangles (MBRs)**.
</details>

<details><summary>59. Define multimedia DB.</summary>

Stores text, images, audio, video, graphics; supports content-based retrieval, similarity search, synchronization.
</details>

<details><summary>60. Facts vs rules in a deductive DB?</summary>

Facts = stored data (EDB); rules = inference definitions (IDB), e.g., `ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).`
</details>

<details><summary>61. Define precision and recall.</summary>

Precision = relevant retrieved / retrieved; Recall = relevant retrieved / all relevant.
</details>

<details><summary>62. What is an inverted index?</summary>

Maps each **term → list of documents** containing it.
</details>

<details><summary>63. What is PageRank?</summary>

Link-analysis ranking: a page is important if important pages link to it.
</details>
