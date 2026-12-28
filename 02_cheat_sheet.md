# Last-day revision sheet

Read this after you have studied the units. Each row is one thing you should be able to say without looking.

## Unit 3: Query processing

| Item | Say this |
|---|---|
| Steps | Scan → parse → validate → algebra tree → optimize → code → run |
| Why algebra | Procedural, has equivalence rules, forms a tree |
| Heuristics | ==Break σ, push σ, reorder leaves, × + σ = ⋈, push π, pipeline== |
| Cost-based | Catalog statistics → estimate → cheapest |
| Cost parts | Disk (main), storage, CPU, memory, communication |
| Nested loop | b_outer + ⌈b_outer/(n_B−2)⌉ × b_inner |
| Plans | Join order, access path, join method, pipelined or materialized |

## Unit 4: Distributed, NoSQL, Big Data

| Item | Say this |
|---|---|
| DDB | Logically interrelated databases over a network |
| Benefits | Reliability, availability, performance, scalability, autonomy |
| Transparency | ==Location, naming, replication, fragmentation, design, execution== |
| Fragmentation | Horizontal σ/∪; vertical π/⋈ with key; mixed |
| Rules | Complete, reconstructable, disjoint |
| Replication | None, partial, full |
| Architectures | Parallel, client-server, peer-to-peer, federated |
| NoSQL | Horizontal scaling, sharding, replication, schema-less, BASE |
| Types | Document, key-value, column, graph |
| CAP | ==Only two of C, A, P==; partitions force C or A |
| 3 V's | Volume, velocity, variety |
| MapReduce | map → shuffle and sort → reduce |
| Hadoop | HDFS (NameNode, DataNodes), YARN, MapReduce |

## Unit 5: Advanced models

| Item | Say this |
|---|---|
| Trigger | ==Event, condition, action==; fires automatically |
| Temporal | Valid time (reality), transaction time (database), bitemporal |
| Spatial | Point, line, polygon; topological, directional, metric; R-tree |
| Multimedia | Content-based retrieval, features, compression |
| Deductive | Facts + rules + inference; Datalog; recursion |
| IR | Inverted index, TF-IDF, precision, recall |

## Unit 1: EER and relational

| Item | Say this |
|---|---|
| EER adds | Sub/superclass, inheritance, spec/gen, constraints, union, aggregation |
| Spec vs gen | Split top-down; merge bottom-up |
| Constraints | ==d or o== and ==total (double) or partial== |
| Aggregation | A relationship treated as an entity |
| Mapping | 8A all · 8B total · 8C type column (disjoint) · 8D flags (overlap) |
| Hashing | h(K) gives the bucket; about 1 access; poor for ranges |
| Index | Primary (sparse), clustering, secondary (dense); multilevel = t + 1 |

## Unit 2: Object databases

| Item | Say this |
|---|---|
| Concepts | OID, encapsulation, inheritance, polymorphism, persistence |
| Constructors | Atom, struct, set, bag, list, array |
| Persistence | Naming (entry point) and reachability |
| SQL objects | UDT, typed table, REF, UNDER, ARRAY, MULTISET |
| ODMG | ==Object model, ODL, OQL, bindings== |
| ODL words | extent, key, relationship inverse, extends |
| OQL | select-from-where with path expressions |

## Answer shape for the exam

```mermaid
flowchart LR
  A["1 Definition"] --> B["2 Diagram"] --> C["3 Points or table"] --> D["4 Example"] --> E["5 One-line conclusion"]
```
