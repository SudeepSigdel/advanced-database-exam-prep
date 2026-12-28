**Unit map:** six special kinds of database, each adding one new ability.

| Database | New ability | Key word |
|---|---|---|
| Active | **Reacts** by itself | Trigger, ECA |
| Temporal | Remembers **time** | Valid and transaction time |
| Spatial | Understands **space** | Geometry, R-tree |
| Multimedia | Holds **media** | Content-based retrieval |
| Deductive | **Infers** new facts | Rules, Datalog |
| IR and web | **Searches text** | Inverted index, ranking |

## Active databases and triggers | must | 2082, 2081, 2080, 2079

> [!PLAIN] The database notices something happened and does something by itself.

> [!KEY]
> An active database ==runs rules automatically when events happen==. A rule follows **Event → Condition → Action (ECA)**.

```mermaid
flowchart LR
  E["Event: insert, update, delete"] --> C{"Condition true?"}
  C -->|yes| A["Action"]
  C -->|no| N["Nothing"]
```

```sql
CREATE TRIGGER name
{BEFORE | AFTER | INSTEAD OF} {INSERT | UPDATE [OF column] | DELETE}
ON table
[REFERENCING OLD AS o NEW AS n]
[FOR EACH ROW]            -- row level; leave out for statement level
[WHEN (condition)]
  action;
```

> [!EXAMPLE]
> Keep the department's total salary correct (MySQL).

```sql
CREATE TRIGGER add_salary
AFTER INSERT ON employee
FOR EACH ROW
  UPDATE department
  SET total_sal = total_sal + NEW.salary
  WHERE dno = NEW.dno;
```

| Part | In this example |
|---|---|
| **Event** | A row is inserted into employee |
| **Condition** | None (always) |
| **Action** | Add the new salary to the department total |

| Option | Choices |
|---|---|
| Timing | BEFORE, AFTER, INSTEAD OF (mainly for views) |
| Granularity | **Row level** (once per row) or **statement level** (once per statement) |
| Consideration | Immediate, deferred (at commit), detached (separate transaction) |

| Event | `OLD` available | `NEW` available |
|---|---|---|
| INSERT | No | Yes |
| UPDATE | Yes | Yes |
| DELETE | Yes | No |

| Uses | Problems |
|---|---|
| Enforce business rules | Hard to debug |
| Audit and logging | **Cascading** and recursive firing |
| Maintain derived data | **Termination**: may loop forever |
| Alerts and notifications | **Confluence**: result may depend on firing order |
| Replication, security | Slows updates |

> [!TRAP]
> Forgetting `NEW` and `OLD`, or using `OLD` in an INSERT trigger.

## Temporal databases | imp

> [!PLAIN] Keeps the old values too, with the dates when each was true.

> [!KEY]
> A temporal database stores ==history: when a fact was true, and when the database knew it==.

| Time | Meaning | Set by |
|---|---|---|
| **Valid time** | When the fact is true **in the real world** | User |
| **Transaction time** | When the fact is current **in the database** | System, cannot be edited |
| **Bitemporal** | Both | Both |

```mermaid
flowchart LR
  A["2018-01-01 to 2021-12-31<br/>salary 40000"] -->|"raise: close old row, add new"| B["2022-01-01 to now<br/>salary 50000"]
```

| Name | Salary | Vst | Vet |
|---|---|---|---|
| Ram | 40000 | 2018-01-01 | 2021-12-31 |
| Ram | 50000 | 2022-01-01 | now |

> [!EXAMPLE]
> Salary on 2020-05-01 → **40000**. A raise does **not overwrite**: the old row is closed and a new row is added.

| Relation type | Time attributes |
|---|---|
| Snapshot (ordinary) | None |
| Valid-time | Vst, Vet |
| Transaction-time | Tst, Tet |
| Bitemporal | Vst, Vet, Tst, Tet |

| Term | Meaning |
|---|---|
| Time point / chronon | Smallest unit of time used |
| Period | Interval between two points |
| Time series | Values recorded at regular times |
| Coalescing | Merge rows with the same value and adjacent periods |
| Temporal operators | before, after, during, overlaps, meets |
| Versioning | **Tuple** versioning (relational) or **attribute** versioning (objects) |

**Uses:** HR, banking, medical and insurance records, audit. **Standards:** TSQL2, SQL:2011 temporal tables.

## Spatial databases | must | 2082, 2081, 2079

> [!PLAIN] A database that understands maps: where things are and how near they are.

> [!KEY]
> A spatial database ==stores and queries objects in space== (points, lines, polygons) with spatial operators and indexes.

```mermaid
flowchart TD
  S["Spatial data types"] --> P["Point: hospital, ATM"]
  S --> L["Line: road, river"]
  S --> G["Polygon: district, lake"]
```

| Basis | Regular database | Spatial database |
|---|---|---|
| Data | Numbers, text, dates | **Geometry** and **raster** |
| Operators | =, <, > | **Topological, directional, metric** |
| Index | B+ tree, hash | **R-tree, quadtree, grid** |
| Typical question | Salary above 50,000? | Hospitals within 5 km? |
| Output | Tables | Often **maps** |

| Operator group | Examples |
|---|---|
| Topological | inside, contains, overlaps, touches, disjoint |
| Directional | north of, above, in front of |
| Metric | distance, area, length |

| Spatial query | Question |
|---|---|
| **Range** | What lies inside this area? |
| **Nearest neighbour** | What is the closest one? |
| **Spatial join** | Which roads cross which rivers? |

```sql
SELECT h.name FROM hospital h, district d
WHERE d.name = 'Kaski' AND ST_Within(h.location, d.boundary);
```

| Type of analysis | What it finds |
|---|---|
| Measurement | Distance, area, perimeter |
| Spatial statistics | Patterns, clustering |
| Flow | Shortest path, connectivity |
| Location | Inside or near (buffer) |
| Terrain | Slope, watershed |
| Search | By theme or region |

### R-tree index

Nearby objects are grouped in **minimum bounding rectangles (MBRs)**, arranged in a tree. A search skips every rectangle that does not touch the query area.

```mermaid
flowchart TD
  R["Root"] --> A["MBR A: north"]
  R --> B["MBR B: south"]
  A --> a1["obj 1"]
  A --> a2["obj 2"]
  B --> b1["obj 3"]
  B --> b2["obj 4"]
```

## Multimedia databases | imp | 2081

> [!PLAIN] A database for pictures, sound and video that can search by what is inside them.

> [!KEY]
> A multimedia database manages ==text, images, audio, video and graphics==, and can search them **by content**.

```mermaid
flowchart LR
  Q["Query: a sample image"] --> F["Feature extraction"]
  F --> M["Similarity matching"]
  DB[("Objects + metadata + feature index")] --> M
  M --> R["Ranked results"]
```

| Media | Features used to search |
|---|---|
| Image | Colour, texture, shape |
| Audio | Pitch, loudness, speech text |
| Video | Scenes, motion, key frames |
| Text | Keywords, topics |

| Challenge | Response |
|---|---|
| Huge size | Compression (JPEG, MPEG, MP3), BLOB storage |
| No exact match | **Similarity** search on feature vectors |
| Audio and video together | Synchronization, quality of service |
| High dimensions | Multidimensional indexes |

**Two ways to retrieve:** by **metadata** (tags, date) or by **content** (content-based retrieval).
**Uses:** medical imaging, digital libraries, video on demand, surveillance, e-commerce.

## Deductive databases | must | 2082, 2079

> [!PLAIN] You give facts and rules, and it works out answers nobody typed in.

> [!KEY]
> Facts **+** rules **+** an inference engine → ==new facts that were never stored==.

```mermaid
flowchart LR
  F["Facts (EDB)"] --> E["Inference engine"]
  R["Rules (IDB)"] --> E
  Q["Query (goal)"] --> E
  E --> A["Derived answers"]
```

```prolog
parent(ram, shyam).                                  % facts
parent(shyam, hari).
parent(hari, gita).

ancestor(X, Y) :- parent(X, Y).                      % base rule
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).      % recursive rule

?- ancestor(ram, W).      % W = shyam, hari, gita
```

```mermaid
flowchart LR
  ram -->|parent| shyam -->|parent| hari -->|parent| gita
  ram -.ancestor.-> hari
  ram -.ancestor.-> gita
```

| Syntax | Meaning |
|---|---|
| `head :- body.` | head is true **if** body is true |
| `,` | AND |
| `X` (capital) | Variable |
| `ram` (small) | Constant |

| Inference | Direction |
|---|---|
| **Bottom-up (forward chaining)** | From facts, derive everything possible |
| **Top-down (backward chaining)** | From the goal, look for facts that prove it (Prolog) |

| Relational | Deductive |
|---|---|
| Stored facts | Facts and rules |
| SQL | Datalog / Prolog |
| Classic SQL has no recursion | **Recursion** is natural |

**Uses:** expert systems, bill of materials, access control, family trees.

## Information retrieval | imp | 2080

> [!PLAIN] Finding the best documents for some search words.

> [!KEY]
> IR finds ==relevant documents in unstructured text== for a keyword query and **ranks** them.

```mermaid
flowchart LR
  D["Documents"] --> P["Tokenize, remove stop words, stem"] --> I["Inverted index"]
  Q["Query"] --> M["Match and rank"]
  I --> M --> R["Ranked list"]
```

| Basis | IR | DBMS |
|---|---|---|
| Data | Unstructured text | Structured tables |
| Query | Keywords | SQL |
| Answer | Approximate, ranked | Exact |

**Inverted index:** D1 = "database system", D2 = "advanced database".

| Term | Documents |
|---|---|
| database | D1, D2 |
| system | D1 |
| advanced | D2 |

| Model | Idea |
|---|---|
| Boolean | AND, OR, NOT; no ranking |
| Vector space | Documents and query as vectors; cosine similarity |
| Probabilistic | Rank by probability of relevance |

**TF-IDF weight** = tf × log(N / df): frequent in this document and rare overall scores high.

| Measure | Formula |
|---|---|
| **Precision** | relevant retrieved ÷ retrieved |
| **Recall** | relevant retrieved ÷ all relevant |
| F-score | 2PR ÷ (P + R) |

> [!EXAMPLE]
> 100 relevant documents exist, 80 are retrieved, 60 of those are relevant. P = 60/80 = **0.75**, R = 60/100 = **0.60**, F = **0.67**.

## Web search | basic

> [!PLAIN] Collect web pages, list which words are where, then put the best pages first.

> [!KEY]
> Crawl → index → rank. ==Links between pages== are used to judge importance.

```mermaid
flowchart LR
  W["Web"] --> C["Crawler"] --> I["Indexer"] --> X[("Inverted index")]
  U["Query"] --> P["Query processor"] --> K["Ranking"] --> S["Results page"]
  X --> K
```

| Ranking idea | Meaning |
|---|---|
| Content | TF-IDF, words in title and headings |
| **PageRank** | A page is important if important pages link to it |
| **HITS** | Good **hubs** point to good **authorities** |

| Web mining type | Studies |
|---|---|
| Content | Text and media in pages |
| Structure | The link graph |
| Usage | Click and server logs |

**Challenges:** scale, spam, freshness, duplicate pages.

## Which is which | must

> [!PLAIN] The pairs in this unit that are easiest to swap by mistake. Cover the middle columns and test yourself.

| Don't mix up | First one is | Second one is | Quick test |
|---|---|---|---|
| **Valid** / **Transaction time** | True in real life | Recorded in the database | World or computer? |
| **BEFORE** / **AFTER** trigger | Can check or change the new row | Reacts once the change is done | Block it or follow it? |
| **Row** / **Statement** trigger | Runs once per row | Runs once per command | Is FOR EACH ROW written? |
| **Facts** / **Rules** | Stored data | Logic that derives data | Is there a `:-`? |
| **Precision** / **Recall** | Of what I got, how much is right | Of all that is right, how much I got | Divide by retrieved or by relevant? |
| **Spatial** / **Temporal** | Where | When | Map or calendar? |
