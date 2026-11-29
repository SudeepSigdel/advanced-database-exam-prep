# Model Answers — Unit 5: Advanced Database Models ⭐⭐⭐

---

## A5.1 [5] What are triggers? What are the uses of triggers? / What is the concept of active database? What are triggers? 
**Asked: 2081 Q10, 2080 Q11** (also 2079 Q11 part, 2082 Q3 part)

**Active database:** a DBMS that supports **active rules** which **automatically react to events** (insert/update/delete/time) by executing actions — without user intervention. Rules follow the **ECA model**:
**Event** (what happens) → **Condition** (is it true?) → **Action** (what to do).

```mermaid
flowchart LR
    E["Event: INSERT/UPDATE/DELETE"] --> C{"Condition?"}
    C -- true --> A["Action: SQL / procedure"]
    C -- false --> X["Nothing"]
```

**Trigger:** a **stored rule/database object that fires automatically** when a specified event occurs on a table.
```sql
CREATE TRIGGER low_stock
AFTER UPDATE OF qty ON product
FOR EACH ROW
WHEN (NEW.qty < 10)
BEGIN
   INSERT INTO reorder_log VALUES (:NEW.pid, :NEW.qty, SYSDATE);
END;
```
**Uses:**
1. Enforce **complex integrity constraints / business rules**
2. **Auditing / logging**
3. Maintain **derived/summary data**
4. **Alerts / notifications**
5. **Security** (prevent invalid changes)
6. **Replication / synchronization**
7. **Cascading actions** automatically

> *Full marks:* definition of both terms, ECA diagram, example with E/C/A labelled, ≥5 uses.

---

## A5.2 [10 part] How do you apply trigger in active database? Illustrate with an example. 
**Asked: 2082 Q3 (part c), 2079 Q11 (concept of trigger with example)**

**Steps to apply a trigger**
1. Decide the **event** (INSERT/UPDATE/DELETE on which table).
2. Choose **timing**: BEFORE / AFTER / INSTEAD OF.
3. Choose **granularity**: row-level (`FOR EACH ROW`) or statement-level.
4. Write the **condition** (`WHEN`/`IF`).
5. Write the **action** (SQL block/procedure).
6. Create with `CREATE TRIGGER`; the DBMS **fires** it automatically on matching events.

**Example (company DB):** Notify supervisor when an employee's salary exceeds the supervisor's.
```sql
CREATE TRIGGER SALARY_VIOLATION
BEFORE INSERT OR UPDATE OF SALARY, SUPERVISOR_SSN ON EMPLOYEE
FOR EACH ROW
WHEN (NEW.SALARY > (SELECT SALARY FROM EMPLOYEE WHERE SSN = NEW.SUPERVISOR_SSN))
    INFORM_SUPERVISOR(NEW.SUPERVISOR_SSN, NEW.SSN);
```
- **Event:** insert/update of SALARY or SUPERVISOR_SSN · **Condition:** employee salary > supervisor salary · **Action:** call INFORM_SUPERVISOR.

**Audit example (MySQL)** — see notes §5.1 (trg_salary_update).
**Execution walk-through:** `UPDATE employee SET salary=90000 WHERE ssn='111'` → event fires → condition evaluated using `NEW`/`OLD` values → if true action executes in same transaction.

---

## A5.3 [10 part] How do spatial databases differ from regular databases? / Why do we need spatial databases? Common types of analysis? / What is spatial database? 
**Asked: 2082 Q3(a), 2081 Q11, 2079 Q11**

**Spatial database:** a DB that **stores and queries data defined in geometric space** (points, lines, polygons) with **spatial data types, operators and indexes**.

| Regular DB | Spatial DB |
|---|---|
| Alphanumeric data | **Geometric** data (point/line/polygon, raster) |
| =, <, > comparisons | **Topological** (intersects, within), **directional**, **metric** (distance) operators |
| B-tree / hash index | **R-tree, quadtree, grid** |
| Tabular output | **Map** visualization |
| Banking, HR | **GIS, navigation, planning** |

**Need:** conventional DBs can't represent/query geometry efficiently; needed for **GIS, GPS navigation, location-based services, urban planning, disaster mgmt, telecom, environment, defense**.

**Spatial queries:** range, nearest neighbour, spatial join, containment.
**Analysis types:** **Measurements** (distance, area, perimeter), **spatial analysis/statistics** (patterns, autocorrelation), **flow analysis** (shortest path, connectivity), **location analysis** (inside/outside, buffers), **terrain analysis** (slope, watershed), **search** (thematic, region).

```mermaid
flowchart TD
    R["R-tree root MBR"] --> A["MBR A"]
    R --> B["MBR B"]
    A --> a1["Object 1"]
    A --> a2["Object 2"]
    B --> b1["Object 3"]
```

---

## A5.4 [5 part] What are deductive databases? Short note: Deductive database. 
**Asked: 2082 Q3(b), 2079 Q12b**

**Deductive DB:** a DB with **facts + rules + inference engine** that **deduces new facts** from stored facts. Based on **logic programming (Prolog/Datalog)**.
- **Facts (extensional):** `parent(ram, shyam). parent(shyam, hari).`
- **Rules (intensional):** `ancestor(X,Y) :- parent(X,Y).`  `ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).`
- **Query:** `?- ancestor(ram, W).` → W = shyam, hari.
- `:-` = IF; `,` = AND; **supports recursion**.
- **Inference:** **bottom-up** (evaluate facts forward) / **top-down** (goal-directed, Prolog).

| Relational | Deductive |
|---|---|
| Facts only | Facts + rules |
| No recursion (basic SQL) | **Recursion** |
| Views | General inference |

**Applications:** expert systems, knowledge bases, genealogy, bill-of-materials.

---

## A5.5 [5] Short note: Multimedia database 
**Asked: 2081 Q12b**

**MMDB** stores/manages **text, images, audio, video, graphics** along with conventional data.
**Features:** BLOB/CLOB storage; **content-based retrieval** (colour, texture, shape, pitch); **feature extraction & similarity indexing**; **compression** (JPEG, MPEG); **synchronization & QoS** (audio+video); streaming.
**Issues:** huge size, similarity (not exact) queries, real-time delivery, indexing, copyright.
**Applications:** digital libraries, video-on-demand, medical imaging, e-commerce, face recognition.
Include **query-by-example flow diagram** (notes §5.4).

---

## A5.6 [5] Short note: Information retrieval 
**Asked: 2080 Q12b**

**IR** = finding **relevant documents** (unstructured text) for a user's **information need** using **keyword queries**.
**Process:** documents → **preprocessing** (tokenize, stop-word removal, stemming) → **indexing (inverted index)** → query → **matching & ranking** → results.
**Models:** Boolean, **vector space (TF-IDF)**, probabilistic.
**Metrics:** **Precision** = relevant retrieved ÷ retrieved; **Recall** = relevant retrieved ÷ total relevant.
*Example:* 100 relevant docs, 80 retrieved, 60 correct → P = 0.75, R = 0.60.
**IR vs DBMS:** unstructured vs structured; ranked/approximate vs exact. **Web search:** crawler → indexer → ranking (PageRank).

---

## A5.7 [5] *(PREDICTED)* Temporal database concepts 
**Temporal DB** stores **time-varying data** — past, present, future — not just the current state.
- **Valid time:** when a fact is **true in reality**. **Transaction time:** when it is **recorded in the DB** (system-maintained). **Bitemporal:** both.
- Relations: **EMP_VT** (Vst, Vet), **EMP_TT** (Tst, Tet), **EMP_BT** (all four).
- **Example:** Ram: (40000, 2018-01-01 → 2021-12-31), (50000, 2022-01-01 → now). Query "salary on 2020-05-01" → 40000. Updates **close** old interval, **insert** new tuple (no overwriting).
- Concepts: time point/interval, calendar, **coalescing**, temporal operators (before/after/overlaps), TSQL2, SQL:2011.
- **Uses:** HR, banking, healthcare, insurance, audit.

| Valid time | Transaction time |
|---|---|
| Real-world truth | DB recording time |
| User-supplied, editable | System-supplied, immutable |
| Corrections possible | Gives audit trail |

---

## A5.8 [5] *(PREDICTED)* Active database — features & issues
Active DB = ECA rules; **Features:** automatic reaction, integrity enforcement, derived data. **Issues:** cascading/recursive triggers, **termination**, **confluence**, debugging, performance. **Design:** row vs statement, before/after, immediate/deferred.
