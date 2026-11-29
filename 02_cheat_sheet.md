# 02 — Cheat Sheet (final-hour revision, all ⭐⭐⭐ topics)

## UNIT 3 — Query Processing & Optimization

**Steps of query processing:** Query → **Scanner/Parser/Validator** → **Relational algebra / query tree** → **Optimizer** (heuristic + cost-based) → **Execution plan** → **Code generator** → **Runtime DB processor** → Result.

**Why convert SQL → relational algebra?** SQL is declarative (says *what*), algebra is procedural (says *how*); algebra has **equivalence rules** that let the optimizer rewrite a query into a cheaper one; gives the **query tree** structure; basis for cost estimation.

**Heuristic optimization** = apply **rules of thumb** (no cost numbers) to transform the query tree into a cheaper equivalent. Main idea: *shrink data early* — do **SELECT & PROJECT first, JOIN last**.

**The 6 heuristic steps (learn in order):**
1. **Break up** conjunctive SELECT: σ(c1 AND c2) → σc1(σc2(R))
2. **Push SELECT down** the tree as far as possible
3. **Rearrange leaves**: most restrictive SELECT / smallest relation first; avoid Cartesian product
4. **Combine** Cartesian product + SELECT → **JOIN**
5. **Push PROJECT down** (keep only needed attributes)
6. **Identify subtrees for pipelining**

**Cost-based optimization** = estimate cost of each plan using catalog statistics (r, b, bfr, d, x, selectivity) and choose the **cheapest**. Cost = disk I/O (dominant) + CPU + memory + communication.

**QP vs QO:** QP = whole process of turning a query into results; QO = one step inside QP that chooses the best plan.

---

## UNIT 4 — Distributed DB

**DDB** = collection of logically related databases spread over a **computer network**, managed by a DDBMS that makes distribution **transparent**.
**Advantages:** local autonomy · **availability** · **reliability** · faster local access (performance) · **scalability/easy expansion** · data sharing.
**Disadvantages:** complex, costly, security, concurrency/recovery harder.

**Transparency types:** **Distribution/Network** (location, naming) · **Replication** · **Fragmentation** · **Concurrency** · **Failure** · **Migration** · **Performance** · **Design/Execution**.

**Fragmentation:** **Horizontal** (σ — rows by condition) · **Vertical** (π — columns + PK) · **Mixed/Hybrid**. Rules: **completeness, reconstruction (union / join), disjointness**.
**Replication:** none / **full** / **partial**. **Allocation:** where to put fragments/replicas (centralized, partitioned, partially/fully replicated).

**Architectures:** Parallel (shared-memory / shared-disk / **shared-nothing**) · **Client-server** (2-tier, 3-tier) · **Peer-to-peer** · **Federated / multidatabase** (local, component, export, federated, external schema).

**Types of DDBS:** Homogeneous vs Heterogeneous; Federated (some autonomy) vs Multidatabase (full autonomy).

---

## NoSQL, CAP, Big Data

**NoSQL characteristics:** **Scalability (horizontal, sharding)** · **Availability, replication & eventual consistency** · **Schema-less/flexible** · **Less powerful query language** (no joins/SQL) · **Versioning** · **BASE** instead of ACID.

**CAP theorem:** In a distributed system you can have **only 2 of 3**: **C**onsistency, **A**vailability, **P**artition tolerance. Since partitions are unavoidable → choose **CP** (MongoDB, HBase) or **AP** (Cassandra, DynamoDB); CA = single-node RDBMS.

**BASE:** **B**asically **A**vailable, **S**oft state, **E**ventual consistency.

**4 NoSQL types:** **Document** (MongoDB, CouchDB – JSON) · **Key-value** (Redis, DynamoDB) · **Column-family** (Cassandra, HBase) · **Graph** (Neo4j – nodes, edges).

**Big Data 3 V's:** **Volume, Velocity, Variety** (+ Veracity, Value).
**MapReduce:** `map(k1,v1)→list(k2,v2)` → **shuffle & sort** → `reduce(k2,list(v2))→list(v3)`. Word count: map emits (word,1); reduce sums.
**Hadoop:** **HDFS** (NameNode + DataNodes, block 128 MB, replication 3) + **YARN** + **MapReduce**.

---

## UNIT 5 — Advanced Models

**Active DB:** DB + **ECA rules** (**E**vent–**C**ondition–**A**ction). **Trigger** = rule fired automatically on INSERT/UPDATE/DELETE.
```sql
CREATE TRIGGER salary_check
AFTER UPDATE OF salary ON employee
FOR EACH ROW
WHEN (NEW.salary > 100000)
BEGIN INSERT INTO audit VALUES (:OLD.ssn, :OLD.salary, :NEW.salary, SYSDATE); END;
```
**Uses:** enforce integrity/business rules · auditing/logging · derived-data maintenance · notifications · security · replication.

**Spatial DB:** stores & queries **geometric data** (point, line, polygon) with **spatial operators** (intersects, contains, distance, nearest-neighbour) and **spatial indexes** (**R-tree**, quadtree, grid). Regular DB = alphanumeric data, B-tree/hash indexes, no geometry operators.
**Analysis types:** measurements · spatial analysis/statistics · flow analysis · location analysis · terrain analysis · search.

**Deductive DB:** **facts** (stored) + **rules** (inference) → derive new facts (Prolog/**Datalog**). `ancestor(X,Y) :- parent(X,Y).  ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).`

**Temporal DB:** **valid time** (real world), **transaction time** (DB), **bitemporal** (both).
**Multimedia DB:** image, audio, video, text; **content-based retrieval**; BLOBs; similarity search; QoS/synchronization.
**IR:** unstructured docs; **precision = relevant∩retrieved / retrieved**, **recall = relevant∩retrieved / relevant**; inverted index, TF-IDF.

---

## UNIT 1 — EER & Files

**Specialization** = top-down (split superclass into subclasses). **Generalization** = bottom-up (merge classes into superclass). Subclass **inherits** attributes & relationships.

**Constraints (2 pairs):**
| | Disjointness | Completeness |
|---|---|---|
| Values | **disjoint (d)** / **overlapping (o)** | **total (double line)** / **partial (single line)** |
| Meaning | entity belongs to **at most one** / **may belong to many** subclasses | every superclass entity **must** / **need not** be in some subclass |

**Aggregation** = treat a **relationship (with its entities) as a higher-level entity** to relate it to another entity ("part-of"). Eg. (EMPLOYEE–PROJECT works_on) *monitored by* MANAGER.
**Union type (category)** = subclass whose members come from **union of different superclasses** (OWNER ⊂ PERSON ∪ COMPANY).

**EER → Relational (options):** 8A (superclass + subclass tables, PK shared — **works for all**) · 8B (subclass tables only — total + disjoint) · 8C (single table + type attribute — disjoint) · 8D (single table + boolean flags — overlapping).
**ER → Relational steps:** 1 strong entity · 2 weak entity (PK = owner PK + partial key) · 3 1:1 (FK) · 4 1:N (FK on N side) · 5 M:N (new table) · 6 multivalued attribute (new table) · 7 n-ary (new table).

**Hashing:** `h(K) = K mod M` → direct bucket → **~1 disk access**. Collisions: **open addressing, chaining, multiple hashing**. Dynamic: **extendible, linear hashing**.
**Indexing:** primary (ordered key), clustering (ordered non-key), secondary (non-ordered); **dense vs sparse**; **multilevel** (index on index → B-tree/B+-tree).
**Primary file organization** = how records are physically placed in the file: **heap, sorted (sequential), hashed**.

---

## UNIT 2 — Object DB

**Object DB concepts:** **OID**, **complex objects via type constructors** (atom, struct, set, list, array, bag), **encapsulation**, **inheritance**, **polymorphism / overloading**, **persistence**, **methods**.
**ODMG:** standard (Object model, **ODL**, **OQL**, C++/Java/Smalltalk bindings). Object = (OID, state, behaviour). Literals: atomic, collection (set, bag, list, array, dictionary), structured.
**Persistence:** **by naming** (give named entry point) or **by reachability** (reachable from a named persistent object).

```
class Employee (extent all_emps key ssn) {
  attribute string name;  attribute string ssn;
  relationship Department works_for inverse Department::has_emps;
  float annual_salary(); }
```
```
SELECT e.name FROM e IN all_emps WHERE e.works_for.dname = "Research";   -- OQL
```
**OODB vs ORDB:** OODB = new object model from scratch, OQL/ODL, tight language integration (db4o, ObjectStore). ORDB = **relational + object extensions** (UDTs, ARRAY/MULTISET, REF, inheritance UNDER), SQL-based (Oracle, PostgreSQL).

---

## Diagrams you MUST be able to draw
1. **Query tree** — before and after heuristic optimization (σ pushed down, ⋈ at top, π at top).
2. **Query processing flow** (see above).
3. **Horizontal vs vertical fragmentation** (table split by rows vs columns).
4. **Client-server / peer-to-peer / federated** architectures.
5. **CAP triangle** with CP/AP/CA labels.
6. **EER**: superclass → ○ (d/o) → subclasses; double line for total.
7. **Aggregation** diagram (box around relationship).
8. **MapReduce** data flow (Input → Map → Shuffle → Reduce → Output).
9. **HDFS** (NameNode ↔ DataNodes).
10. **Multilevel index**.
