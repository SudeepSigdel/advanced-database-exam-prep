## How do spatial databases differ from regular databases? What are deductive databases? How do you apply a trigger in an active database? Illustrate with an example. | 10 | 2082:3
Keywords: geometry; spatial operators; R-tree; facts, rules, inference engine; ECA; CREATE TRIGGER; BEFORE/AFTER; FOR EACH ROW

**(a) Spatial vs regular databases**

| Basis | Regular | Spatial |
|---|---|---|
| Data | Alphanumeric | Points, lines, polygons, raster |
| Operators | =, <, > | Topological, directional, metric |
| Index | B+ tree, hash | R-tree, quadtree |
| Query | Salary > 5000 | Hospitals within 5 km |

**(b) Deductive databases** store **facts** and **rules** and use an **inference engine** to derive new facts.

```prolog
parent(ram, shyam).   parent(shyam, hari).
ancestor(X,Y) :- parent(X,Y).
ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).
?- ancestor(ram, hari).     % yes, although never stored
```

**(c) Applying a trigger** (Event, Condition, Action)

1. Choose the **event** and table.
2. Choose timing (**BEFORE/AFTER**) and granularity (**row or statement**).
3. Write the **condition**.
4. Write the **action**.
5. Create it; it then fires automatically.

```mermaid
flowchart LR
  E["UPDATE salary"] --> C{"new < old?"} -->|yes| A["reject"]
```

```sql
CREATE TRIGGER no_pay_cut
BEFORE UPDATE ON employee
FOR EACH ROW
BEGIN
  IF NEW.salary < OLD.salary THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Salary cannot decrease';
  END IF;
END;
```

`UPDATE employee SET salary = salary - 100;` is now rejected.

## What are triggers? What are the uses of triggers? | 5 | 2081:10
Keywords: stored rule; fires automatically; event, condition, action; integrity; auditing; derived data; notification

A **trigger** is a stored rule that the DBMS **executes automatically** when a specified **event** occurs on a table, if its **condition** holds, performing an **action**.

```mermaid
flowchart LR
  E["Event"] --> C{"Condition"} -->|true| A["Action"]
```

**Uses**

1. Enforce complex integrity constraints and business rules.
2. Audit and log changes.
3. Maintain derived data (totals, stock).
4. Send alerts and notifications.
5. Enforce security.
6. Replicate or synchronize tables.

**Example**

```sql
CREATE TRIGGER log_salary
AFTER UPDATE ON employee
FOR EACH ROW
BEGIN
  IF NEW.salary <> OLD.salary THEN
    INSERT INTO salary_audit VALUES (OLD.emp_id, OLD.salary, NEW.salary, NOW());
  END IF;
END;
```

**Event:** update of employee. **Condition:** salary changed. **Action:** write an audit row.

## What is the concept of an active database? What are triggers? | 5 | 2080:11
Keywords: active rules; ECA model; automatic; row level; statement level; immediate, deferred

An **active database** supports **active rules** that react **automatically** to events, so logic lives in the database instead of in every application.

**ECA model:** **Event** (change that activates), **Condition** (test), **Action** (what to do).

```mermaid
flowchart LR
  APP["Application: INSERT"] --> DB["Database"]
  DB --> R["Rule fires"] --> C{"Condition?"} -->|yes| ACT["Action"]
```

A **trigger** is how SQL writes such a rule.

```sql
CREATE TRIGGER low_stock
AFTER UPDATE OF qty ON product
FOR EACH ROW
WHEN (NEW.qty < 10)
BEGIN
  INSERT INTO reorder(pid, qty) VALUES (:NEW.pid, :NEW.qty);
END;
```

| Row-level | Statement-level |
|---|---|
| Fires once per affected row | Fires once per statement |
| Can use OLD and NEW | Sees the statement as a whole |

## What is a spatial database? Explain the concept of a trigger with an example. | 5 | 2079:11
Keywords: spatial data types; spatial operators; R-tree; GIS; trigger; ECA; automatic execution

**Spatial database:** a database that stores and queries data about **objects in space** (points, lines, polygons) with spatial data types, operators and indexes. Used in **GIS** and navigation.

```sql
SELECT name FROM hospital
WHERE ST_Distance(location, ST_Point(85.32, 27.70)) < 5000;   -- metres, projected data
```

**Trigger:** a rule that runs automatically on an **event**, when a **condition** is true, performing an **action**.

```mermaid
flowchart LR
  E["INSERT order"] --> C{"stock enough?"} -->|yes| A["reduce stock"]
```

```sql
CREATE TRIGGER take_stock
AFTER INSERT ON order_item
FOR EACH ROW
BEGIN
  UPDATE product SET qty = qty - NEW.qty WHERE pid = NEW.pid;
END;
```

Inserting an order of 3 units automatically lowers that product's quantity by 3.

## Why do we need spatial databases? What are the common types of analysis for spatial data? | 5 | 2081:11
Keywords: geometry; spatial index; GIS; measurement; spatial analysis; flow; location; terrain; search

**Need:** ordinary databases cannot represent shapes or answer "near", "inside" or "crosses" efficiently. Spatial databases add **geometry types, operators and indexes** for GIS, navigation, planning, disaster management and telecom.

| Analysis | Finds | Example |
|---|---|---|
| **Measurement** | Distance, area, perimeter | Area of a district |
| **Spatial analysis and statistics** | Patterns, correlation | Disease clusters |
| **Flow analysis** | Connectivity, shortest path | Ambulance route |
| **Location analysis** | Inside or within a buffer | Schools within 500 m of a road |
| **Terrain analysis** | Slope, watershed | Flood-prone land |
| **Search** | By theme or region | All lakes in Pokhara |

```mermaid
flowchart TD
  S["Spatial analysis"] --> M["Measure"]
  S --> F["Flow"]
  S --> L["Location"]
  S --> T["Terrain"]
  S --> Q["Search"]
```

## Write short notes on: multimedia database. | 5 | 2081:12
Keywords: text, image, audio, video; BLOB; metadata; content-based retrieval; feature extraction; compression; synchronization

*(2081 Q12 part a, MapReduce, is in Unit 4.)*

A **multimedia database** stores and manages **text, images, audio, video and graphics** with ordinary data.

```mermaid
flowchart LR
  Q["Sample image"] --> F["Extract features"] --> M["Match by similarity"] --> R["Ranked images"]
  DB[("Media + features")] --> M
```

- **Retrieval:** by metadata or by **content** (colour, texture, shape, pitch).
- **Storage:** BLOB/CLOB or file pointers, with **compression** (JPEG, MPEG, MP3).
- **Challenges:** huge size, similarity rather than exact matching, synchronization, real-time delivery, copyright.
- **Applications:** medical imaging, digital libraries, video on demand, face recognition.

**Example:** upload a photo of a shoe and get visually similar products.

## Write short notes on: information retrieval. | 5 | 2080:12
Keywords: unstructured text; keyword query; inverted index; stop words; stemming; TF-IDF; ranking; precision; recall

*(2080 Q12 part a, Big Data, is in Unit 4.)*

**Information retrieval** finds documents relevant to a user's **information need**, mainly in **unstructured text**, using keyword queries and **ranking**.

```mermaid
flowchart LR
  D["Documents"] --> P["Tokenize, stop words, stemming"] --> I["Inverted index"] --> M["Match and rank"]
  Q["Query"] --> M
```

**Models:** Boolean, vector space (**TF-IDF**), probabilistic.

**Inverted index:** `database → D1, D2`; `system → D1`.

**Measures:** **Precision** = relevant retrieved / retrieved; **Recall** = relevant retrieved / all relevant.

**Example:** 80 retrieved, 60 relevant, 100 relevant in all: P = 0.75, R = 0.60.

**IR vs DBMS:** ranked and approximate against exact answers. **Web search** adds crawling and link analysis (PageRank).

## Write short notes on: deductive database. | 5 | 2079:12
Keywords: facts (EDB); rules (IDB); inference engine; Datalog; Prolog; recursion; bottom-up; top-down

*(2079 Q12 part a, CAP theorem, is in Unit 4.)*

A **deductive database** adds **rules** to stored **facts** and uses an **inference engine** to deduce new information. It is based on logic (**Datalog**, a subset of Prolog).

```mermaid
flowchart LR
  F["Facts"] --> I["Inference engine"]
  R["Rules"] --> I --> N["New facts"]
```

```prolog
supervise(james, franklin).   supervise(franklin, john).
superior(X,Y) :- supervise(X,Y).
superior(X,Y) :- supervise(X,Z), superior(Z,Y).
?- superior(james, john).     % true
```

- `:-` means **if**; `,` means **and**.
- Evaluation: **bottom-up** or **top-down**.
- Strength: **recursion**.
- Uses: expert systems, bill of materials, access control.

## Explain temporal database concepts. | 5 | predicted
Keywords: valid time; transaction time; bitemporal; history; Vst, Vet; tuple versioning; coalescing

A **temporal database** records **how data changes over time**.

| Time | Meaning |
|---|---|
| **Valid time** | When the fact is true in reality |
| **Transaction time** | When the database held it |
| **Bitemporal** | Both |

| Name | Salary | Vst | Vet |
|---|---|---|---|
| Ram | 40000 | 2018-01-01 | 2021-12-31 |
| Ram | 50000 | 2022-01-01 | now |

```mermaid
flowchart LR
  A["40000: 2018 to 2021"] --> B["50000: 2022 to now"]
```

```sql
SELECT salary FROM emp_vt
WHERE name = 'Ram' AND DATE '2020-05-01' BETWEEN vst AND vet;   -- 40000
```

An update **closes** the old row and **inserts** a new one. **Uses:** HR, banking, medical history, audit.

## What are the design and implementation issues of active databases? | 5 | predicted
Keywords: activate, deactivate, drop; immediate, deferred, detached; termination; confluence; cascading triggers

**Rule management:** rules can be **activated, deactivated and dropped**.

**Consideration and execution**

| Mode | When the condition is checked |
|---|---|
| Immediate | Right away, before or after the event |
| Deferred | At the end of the transaction |
| Detached | In a separate transaction |

**Issues**

- **Termination:** rules that trigger each other may never stop.
- **Confluence:** different firing orders may give different results.
- Hard debugging and runtime overhead.

```mermaid
flowchart LR
  A["Trigger on T1 updates T2"] --> B["Trigger on T2 updates T1"] --> A
```

**Example:** the loop above never terminates unless a condition stops it.

## Explain how web search works and how results are ranked. | 5 | predicted
Keywords: crawler; indexer; inverted index; query processor; TF-IDF; PageRank; hubs and authorities

```mermaid
flowchart LR
  W["Web"] --> C["Crawler"] --> I["Indexer"] --> X[("Index")]
  U["Query"] --> Q["Query processor"] --> R["Ranker"] --> P["Results"]
  X --> R
```

1. A **crawler** follows links and downloads pages.
2. The **indexer** builds an inverted index.
3. The **query processor** finds matching pages.
4. The **ranker** orders them.

**Ranking:** text relevance (**TF-IDF**) plus **link analysis**: **PageRank** (important pages are linked by important pages) and **HITS** (hubs and authorities).

**Example:** a page linked from many respected university sites outranks an identical page with no links.
