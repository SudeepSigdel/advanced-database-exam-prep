# Unit 5 — Advanced Database Models, Systems and Applications (8 hrs) ⭐⭐⭐

> 🔥 **Triggers asked 4/4 years. Spatial 3/4. Deductive 2/4.** Temporal is **never asked** — high chance.

---

## 5.1 Active Database Concepts and Triggers ⭐⭐⭐
**Asked in:** 2082 (Q3), 2081 (Q10), 2080 (Q11), 2079 (Q11)

**Simple idea:** A normal database only does what you ask. An **active** database can **react by itself**: "If something happens, then automatically do this."

**Definition:** An **active database** is a DBMS that, besides storing data, supports **active rules** that are **automatically triggered by events** (insert/update/delete/time) to perform actions, without user/application intervention.

### ECA model (Event–Condition–Action)
```mermaid
flowchart LR
    E["EVENT<br/>(INSERT / UPDATE / DELETE occurs)"] --> C{"CONDITION<br/>true?"}
    C -- yes --> A["ACTION<br/>(execute SQL / procedure)"]
    C -- no --> N["Do nothing"]
```
- **Event:** what triggers the rule (a DML operation, a time, an external signal).
- **Condition:** a Boolean test that decides whether to run the action (optional).
- **Action:** SQL statements / stored procedure executed.

### Trigger
A **trigger** is a **stored database object / rule** that is **automatically executed (fired)** when a specified **event occurs** on a table.

**General syntax (SQL standard / Oracle style)**
```sql
CREATE TRIGGER trigger_name
{BEFORE | AFTER | INSTEAD OF} {INSERT | UPDATE [OF col] | DELETE}
ON table_name
[REFERENCING OLD AS o NEW AS n]
[FOR EACH ROW]           -- row-level; omit = statement-level
[WHEN (condition)]
BEGIN
    action statements;
END;
```

### Example 1 (E&N): salary violation — notify supervisor
```sql
CREATE TRIGGER SALARY_VIOLATION
BEFORE INSERT OR UPDATE OF SALARY, SUPERVISOR_SSN ON EMPLOYEE
FOR EACH ROW
WHEN (NEW.SALARY > (SELECT SALARY FROM EMPLOYEE WHERE SSN = NEW.SUPERVISOR_SSN))
    INFORM_SUPERVISOR(NEW.SUPERVISOR_SSN, NEW.SSN);
```
**Event:** insert/update of salary or supervisor. **Condition:** employee's salary > supervisor's. **Action:** call `INFORM_SUPERVISOR`.

### Example 2 (MySQL): audit log
```sql
CREATE TABLE salary_audit(emp_id INT, old_sal DECIMAL(10,2), new_sal DECIMAL(10,2), changed_on DATETIME);

DELIMITER //
CREATE TRIGGER trg_salary_update
AFTER UPDATE ON employee
FOR EACH ROW
BEGIN
    IF NEW.salary <> OLD.salary THEN
        INSERT INTO salary_audit VALUES (OLD.emp_id, OLD.salary, NEW.salary, NOW());
    END IF;
END//
DELIMITER ;

UPDATE employee SET salary = 60000 WHERE emp_id = 7;   -- trigger fires, a row is written to salary_audit
```
**How to apply a trigger (steps):** (1) identify the **event** & table → (2) decide **timing** BEFORE/AFTER → (3) write the **condition** (WHEN/IF) → (4) write the **action** → (5) `CREATE TRIGGER` → (6) it **fires automatically** on the event.

### Types / design options
| Option | Choices |
|---|---|
| **Timing** | BEFORE · AFTER · INSTEAD OF |
| **Granularity** | **Row-level** (FOR EACH ROW) · **Statement-level** |
| **Event** | INSERT · UPDATE · DELETE |
| **Consideration mode** | Immediate · Deferred · Detached |

**Uses of triggers** (asked 2081)
- Enforce **complex integrity constraints / business rules**
- **Auditing / logging** changes
- **Maintaining derived/redundant data** (e.g., update total, stock quantity)
- **Notifications / alerts** (email, message)
- **Security** (block illegal modifications)
- **Replication / synchronization** of tables
- Automatic **cascading updates**

**Problems:** hard to debug; **cascading/recursive triggers**, termination & **confluence** issues, performance overhead.

> ⚠️ **COMMON MISTAKE:** Forgetting `NEW` / `OLD` references. `NEW` = new row values (INSERT/UPDATE); `OLD` = previous values (UPDATE/DELETE).
> 💡 **TIP:** Always write **E-C-A** labels beside the example; examiners look for them.

---

## 5.2 Temporal Database Concepts ⭐⭐ (never asked — overdue)

**Simple idea:** Ordinary DB keeps only the **current** state (Ram's salary = 50000). A **temporal DB** also remembers **when** things were true and **history** (salary was 40000 until 2022, then 50000).

**Definition:** A **temporal database** stores **time-varying data**, supporting the **past, present and future** states with time attributes.

### Time dimensions
| Time | Meaning | Maintained by |
|---|---|---|
| **Valid time (VT)** | Period during which a fact is **true in the real world** | User/application |
| **Transaction time (TT)** | Period during which the fact is **stored (current) in the database** | DBMS automatically (cannot be changed) |
| **Bitemporal** | **Both** valid and transaction time | Both |

### Types of temporal relations
- **Valid-time relation** (EMP_VT): attributes `Vst` (valid start time), `Vet` (valid end time).
- **Transaction-time relation** (EMP_TT): `Tst`, `Tet`.
- **Bitemporal relation** (EMP_BT): `Vst, Vet, Tst, Tet`.
- **Snapshot** = ordinary (non-temporal) relation.

**Example (valid time)** — EMP_VT
| Name | Salary | Vst | Vet |
|---|---|---|---|
| Ram | 40000 | 2018-01-01 | 2021-12-31 |
| Ram | 50000 | 2022-01-01 | now (∞) |

Query: "salary on 2020-05-01" → 40000. Current → 50000. **Updates never overwrite** — old tuple's end time is closed, new tuple added.

**Other concepts:** **time point/instant, time period/interval, calendar**, **time series**, **event vs state**, **temporal operators** (before, after, during, overlaps), **coalescing**, **now / until-changed**. Standards: **TSQL2**; SQL:2011 temporal tables (`PERIOD FOR`).
**Applications:** banking histories, HR records, medical records, legal/insurance, audit.

---

## 5.3 Spatial Database Concepts ⭐⭐⭐
**Asked in:** 2082 (Q3), 2081 (Q11), 2079 (Q11)

**Simple idea:** A spatial DB understands **space** — maps, roads, rivers, buildings — so you can ask "which hospitals are within 5 km of me?".

**Definition:** A **spatial database** is optimized to **store and query data that represents objects defined in geometric space** (points, lines, polygons) together with their non-spatial attributes.

### How spatial DB differs from regular DB (asked 2082)
| Basis | Regular (conventional) DB | Spatial DB |
|---|---|---|
| Data types | Numbers, strings, dates | **Geometry** (point, line, polygon), **raster** |
| Data represents | Business/alphanumeric facts | **Location & shape** in space |
| Query | Equality / range on values | **Spatial queries**: within, intersects, nearest, distance |
| Operators | =, <, >, joins | **Topological, directional, metric** operators |
| Index | B-tree, hash | **R-tree, quadtree, grid, k-d tree** |
| Data size | Moderate | Very large (maps, satellite) |
| Applications | Banking, HR | **GIS, navigation, urban planning, environment** |
| Visualization | Tables | **Maps** |

### Spatial data types & concepts
- **Point** (hospital), **Line / polyline** (road, river), **Polygon / region** (district, lake).
- **Vector** (geometry) vs **Raster** (grid of pixels).
- **Spatial relationships**: **topological** (intersects, overlaps, **contains, within, touches, disjoint**), **directional** (north-of, east-of), **metric** (**distance**, area, length).

### Spatial queries
- **Range query** (objects in a window/region)
- **Nearest-neighbour** (k closest)
- **Spatial join** (pairs of objects that overlap)
- **Containment / proximity**

Example (Oracle/PostGIS style):
```sql
SELECT h.name FROM hospital h, district d
WHERE d.name='Kaski' AND ST_Within(h.location, d.boundary);
```

### Why do we need spatial DBs? (2081)
- Conventional DBs **can't store geometry** or perform spatial operations efficiently.
- **GIS**, navigation (GPS/maps), location services, urban planning, disaster management, telecom, agriculture, defense all need it.
- Efficient **spatial indexes** (R-tree) avoid scanning all objects.

### Common types of analysis for spatial data (2081)
1. **Measurements** — distance, perimeter, area, shape, adjacency, direction
2. **Spatial analysis / statistics** — pattern, autocorrelation, similarity indexes
3. **Flow analysis** — connectivity, shortest path, network flow
4. **Location analysis** — inside/outside, vicinity/proximity (buffer)
5. **Terrain analysis** — slope, aspect, watershed
6. **Search** — thematic search, search by region

**Spatial indexing — R-tree:** groups nearby objects into **Minimum Bounding Rectangles (MBRs)**, nested hierarchically like a B-tree; search skips whole MBRs that don't overlap the query window.

```mermaid
flowchart TD
    R["Root MBR"] --> A["MBR A"]
    R --> B["MBR B"]
    A --> a1["object 1"]
    A --> a2["object 2"]
    B --> b1["object 3"]
    B --> b2["object 4"]
```

---

## 5.4 Multimedia Database Concepts ⭐⭐
**Asked in:** 2081 (Q12b)

**Definition:** A **multimedia database (MMDB)** stores, manages and retrieves **multimedia objects** — **text, images, audio, video, graphics/animation** — in addition to conventional data.

**Types of data:** **Text/documents**, **images** (photos, X-rays), **audio** (speech, music), **video** (movies, CCTV), **graphics/animation**.

**Key concepts**
- Stored as **BLOBs/CLOBs** or in file system with pointers.
- **Content-based retrieval (CBR):** query by *content* (colour, texture, shape, pitch) not just keywords — e.g., query-by-example image search.
- **Feature extraction & indexing** (feature vectors, similarity search, multidimensional indexes).
- **Automatic analysis** of images/video/audio, **object recognition**, **speech/audio analysis**.
- **Temporal & spatial synchronization** (audio + video play together), **QoS**, streaming.

**Issues / challenges:** huge storage, **compression** (JPEG, MPEG, MP3), **similarity-based** (not exact) queries, indexing, **real-time delivery**, **synchronization**, copyright/security.
**Applications:** digital libraries, news/video-on-demand, medical imaging, e-learning, face recognition, **e-commerce catalogs**, entertainment.

```mermaid
flowchart LR
    U["User query<br/>(text / sample image)"] --> FE["Feature extraction"]
    FE --> SM["Similarity matching<br/>vs. feature index"]
    SM --> R["Ranked multimedia objects"]
    DB[("Multimedia store<br/>BLOBs + metadata + features")] --> SM
```

---

## 5.5 Deductive Database Concepts ⭐⭐⭐
**Asked in:** 2082 (Q3), 2079 (Q12b)

**Simple idea:** Store some **facts** and some **rules**; the DB can **deduce new facts** that were never stored.

**Definition:** A **deductive database** is a database system that includes **capabilities to define rules**, which can **deduce (infer) additional information** from the **facts stored** in the database, using an **inference engine**. Based on **logic programming (Prolog / Datalog)**.

**Components**
- **Facts** (extensional database, EDB) — stored data: `parent(ram, shyam).`
- **Rules** (intensional database, IDB) — define virtual relations: `ancestor(X,Y) :- parent(X,Y).`
- **Inference engine** — **bottom-up** (evaluate from facts) or **top-down** (from goal, Prolog).
- **Queries** (goals): `?- ancestor(ram, Who).`

**Example**
```
% Facts
parent(ram, shyam).
parent(shyam, hari).
parent(hari, gita).

% Rules
ancestor(X, Y) :- parent(X, Y).                       % base
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).       % recursive

% Query
?- ancestor(ram, W).      →  W = shyam, hari, gita
```
Derivation: ram→shyam (rule 1); ram→hari via shyam (rule 2); ram→gita via shyam, hari.

**Datalog notation:** `head :- body1, body2.` — `:-` means **IF**, comma = **AND**; variables uppercase, constants lowercase. **Recursion** is the major power (not possible in basic SQL-92).

**Deductive DB vs relational DB:** relational has only **stored** data (views non-recursive); deductive has **rules + recursion + inference**.

| Relational DB | Deductive DB |
|---|---|
| Stores facts (tuples) | Facts + **rules** |
| SQL | **Datalog / Prolog** |
| No (basic) recursion | **Recursion** supported |
| Views = defined queries | Rules = general inference |

**Applications:** expert systems, knowledge bases, bill of materials, access control, genealogy, program analysis.

---

## 5.6 Introduction to Information Retrieval (IR) & Web Search ⭐⭐
**Asked in:** 2080 (Q12b)

**Definition:** **Information retrieval** is the process of **finding relevant unstructured/semi-structured documents (text)** that satisfy a user's **information need**, typically via **keyword queries**, from a large collection.

**IR vs DBMS**
| IR | DBMS |
|---|---|
| **Unstructured** text | **Structured** data |
| **Keyword/natural language** query | SQL (precise) |
| **Approximate**, ranked results | **Exact** results |
| Relevance judged | Correctness by query |

### IR process
```mermaid
flowchart LR
    D["Document collection"] --> P["Pre-processing:<br/>tokenize, stop-word removal, stemming"]
    P --> I["Indexing<br/>(inverted index)"]
    Q["User query"] --> QP["Query processing"] --> M["Matching and ranking"]
    I --> M --> R["Ranked results"]
```

### Key concepts
- **Inverted index:** maps **term → list of documents (postings)** containing it. 
  Example: D1 = "database system", D2 = "advanced database" → `database → {D1, D2}`, `system → {D1}`, `advanced → {D2}`.
- **Vector space model; TF-IDF:** weight = **tf × idf**, where **tf** = term frequency in doc, **idf = log(N / df)** (N = docs, df = docs containing term) — rare terms get higher weight.
- **Boolean model**, **probabilistic model**.
- **Stop words** (the, is) removed; **stemming** (running → run).
- **Relevance feedback**.

### Evaluation measures
- **Precision = |relevant ∩ retrieved| / |retrieved|**
- **Recall = |relevant ∩ retrieved| / |relevant|**
- (F-measure = 2PR/(P+R))

**Worked example:** 100 relevant docs exist; system retrieves 80; 60 of them relevant. 
Precision = 60/80 = **0.75**; Recall = 60/100 = **0.60**; F1 = 2(0.75)(0.60)/(1.35) = **0.667**.

### Web search (introduction)
- **Web crawler (spider)** fetches pages → **indexer** builds inverted index → **query processor** → **ranking**.
- **Ranking:** content (TF-IDF) + **link analysis (PageRank)**: page is important if many important pages link to it.
- Challenges: scale, spam, freshness, duplicates.

```mermaid
flowchart LR
    W["World Wide Web"] --> CR["Crawler"] --> IX["Indexer"] --> INV[("Inverted index")]
    U["User query"] --> QPR["Query processor"] --> RK["Ranking<br/>(TF-IDF, PageRank)"] --> RES["Results page"]
    INV --> RK
```

---

## Memory aids (Unit 5)
- **ECA** = *"Event happens → Condition checked → Action done."*
- **Temporal:** *Valid = "world-time"; Transaction = "database-time"; Bi = both.*
- **Spatial:** *"Where" data — point, line, polygon; index = R-tree.*
- **Deductive:** *facts + rules ⇒ new facts; Datalog; "IF :- , AND".*
- **IR:** *Precision = exactness of what I got; Recall = completeness of what exists.*
