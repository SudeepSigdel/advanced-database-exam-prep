## How do spatial databases differ from regular databases? What are deductive databases? How do you apply a trigger in an active database? Illustrate with an example. | 10 | 2082:3
Keywords: geometry; spatial operators; R-tree; facts, rules, inference engine; ECA; CREATE TRIGGER; BEFORE/AFTER; FOR EACH ROW

**(a) Spatial vs regular databases**

| Basis | Regular | Spatial |
|---|---|---|
| Data | Alphanumeric | Points, lines, polygons, raster |
| Operators | =, <, > | Topological, directional, metric |
| Index | B+ tree, hash | R-tree, quadtree |
| Query | Salary > 5000 | Hospitals within 5 km |

A spatial database treats shapes as data. *Topological* operators test relations such as inside and touches; *metric* ones calculate distance and area; *directional* ones compare positions such as north of. An **R-tree** groups nearby objects in rectangles, so a search can skip far regions.

**(b) Deductive databases** store **facts** (statements known to be true) and **rules** (how new facts follow from them), and use an **inference engine** to derive facts that were never stored.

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

1. **Enforce business rules:** checks that CHECK and foreign keys cannot express, such as "salary cannot decrease".
2. **Audit changes:** who changed what and when is recorded automatically.
3. **Maintain derived data:** totals or stock are corrected with every change.
4. **Send alerts:** for example, when stock falls below ten.
5. **Enforce security:** unusual or forbidden changes are blocked.
6. **Synchronize tables:** a copy is updated whenever the original changes.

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

An **active database** contains rules that react **automatically** to events. An ordinary (passive) database does only what it is told. Because the logic is in the database, it works for every application and cannot be forgotten.

**ECA model**

- **Event:** the change that starts the rule, such as INSERT, UPDATE or DELETE.
- **Condition:** a test made after the event. If it is false, nothing happens.
- **Action:** the statements carried out when the condition is true.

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

**Applications:** stock control, fraud detection in banks, share trading, network and air traffic control.

## What is a spatial database? Explain the concept of a trigger with an example. | 5 | 2079:11
Keywords: spatial data types; spatial operators; R-tree; GIS; trigger; ECA; automatic execution

**Spatial database:** a database that stores and queries data about **objects in space**.

- **Data types:** points (hospital), lines (road) and polygons (district).
- **Operators:** inside, touches, distance and area.
- **Index:** an R-tree, which finds nearby objects quickly.
- **Uses:** GIS, navigation and planning.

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

**Need**

- **Shapes as data:** ordinary databases have no types for points, lines and polygons.
- **Questions about space:** they cannot answer "near", "inside" or "crosses" directly.
- **Two-dimensional search:** a B+ tree sorts in one direction only; spatial indexes such as the R-tree work in two.
- **Applications:** GIS, navigation, planning, disaster management and telecommunications.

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

- **Contents:** *media data* (the image or sound itself), *format data* (resolution, sampling rate), *keyword data* (place, date, person) and *feature data* (colour, texture, shape).
- **Retrieval:** by keywords, or by **content**, which compares features and returns the most similar items.
- **Storage:** BLOBs or file pointers, with **compression** such as JPEG and MP3.
- **Challenges:** huge size, much processing and bandwidth, approximate matching, and keeping sound and picture together.
- **Applications:** medical images, digital libraries, video on demand, education and advertising.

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

**Steps:** text is divided into words (*tokenization*), common words such as "the" are removed (*stop words*), and words are reduced to their root (*stemming*). An **inverted index** then lists the documents containing each term.

**Models**

- **Boolean:** a document satisfies the AND/OR/NOT condition or not; there is no ranking.
- **Vector space:** documents and query are vectors of **TF-IDF** weights, compared by angle.
- **Probabilistic:** ranks by the estimated chance of relevance.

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

- **Syntax:** `:-` means **if**, and `,` means **and**. Capital letters are variables.
- **Facts (EDB):** what is really stored. **Rules (IDB):** what can be derived, like a view.
- **Bottom-up evaluation:** start from the facts and derive everything possible.
- **Top-down evaluation:** start from the question and look for facts that prove it.
- **Strength:** **recursion**, so chains of any length are handled.
- **Uses:** expert systems, bill of materials, access control.

## Explain temporal database concepts. | 5 | predicted
Keywords: valid time; transaction time; bitemporal; history; Vst, Vet; tuple versioning; coalescing

A **temporal database** records **how data changes over time**.

| Time | Meaning |
|---|---|
| **Valid time** | The period when the fact is true in the real world; given by the user |
| **Transaction time** | The period when the database held the fact as current; set by the system |
| **Bitemporal** | Both are stored, so past beliefs can also be seen |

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

**How an update works:** the old row is **closed** by setting its end time and a new row is **inserted**. Nothing is overwritten.

**Difference with an example:** a raise begins on 1 January but is entered on 10 January. The valid time starts on 1 January, the transaction time on 10 January.

**Uses:** personnel records, banking, reservations, share prices, medical history and audit.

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
- **Hard to debug:** the action runs without being called, so its source is not obvious.
- **Overhead:** each change may start more work and slow the system.
- **Lack of standard and tools:** syntax differs between products, and few tools help to design many rules together.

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

1. **Crawler:** a program that visits pages, saves them and follows their links to find more.
2. **Indexer:** reads the saved pages and builds an inverted index (word → pages).
3. **Query processor:** cleans the user's words and finds matching pages in the index, not on the live web.
4. **Ranker:** puts the pages in order of usefulness.

**Ranking:** text relevance (**TF-IDF**) plus **link analysis**: **PageRank** (important pages are linked by important pages) and **HITS** (hubs and authorities).

**Example:** a page linked from many respected university sites outranks an identical page with no links.

## Differentiate between row-level and statement-level triggers. | 5 | predicted
Keywords: FOR EACH ROW; once per row; once per statement; OLD and NEW; performance

A trigger's **granularity** says how many times it runs for one SQL statement.

| Aspect | Row level | Statement level |
|---|---|---|
| Written with | `FOR EACH ROW` | `FOR EACH STATEMENT`, or left out |
| Runs | Once for every affected row | Once for the whole statement |
| UPDATE of 50 rows | 50 times | 1 time |
| UPDATE of 0 rows | Does not run | Still runs once |
| Data seen | OLD and NEW values of the row | The changed rows as a set |
| Performance | Slower for large changes | Faster |
| Use | Checking or logging each row | Totals, security checks |

```mermaid
flowchart LR
  U["UPDATE changes 3 rows"] --> R["Row level: fires 3 times"]
  U --> S["Statement level: fires once"]
```

**Example.** Recording each employee's old and new salary needs a **row-level** trigger. Recording only "the salary table was changed by this user" needs a **statement-level** one.

## Differentiate between information retrieval and data retrieval. | 5 | predicted
Keywords: unstructured; structured; relevance; exact match; ranked; approximate; probabilistic; deterministic

**Information retrieval (IR)** finds documents **about a subject** in a large collection of mostly unstructured text. **Data retrieval** finds records that **exactly satisfy a query** in a database.

| Basis | Information retrieval | Data retrieval |
|---|---|---|
| Data | Unstructured text | Structured tables |
| Meaning | Words can be ambiguous | Well defined |
| Query | Keywords | SQL |
| Matching | Approximate, best match | Exact |
| Order of results | By relevance | None, unless ORDER BY is used |
| Model | Mostly probabilistic | Deterministic |
| Small errors | Tolerated | Make the answer wrong |

```mermaid
flowchart LR
  A["'climate farming Nepal'"] --> B["IR system"] --> C["Ranked list of useful documents"]
  D["WHERE roll = 12"] --> E["DBMS"] --> F["Exactly one record"]
```

**Example.** A web search is information retrieval; checking your marks by roll number is data retrieval.
