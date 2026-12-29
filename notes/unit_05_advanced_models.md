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

> [!WHY]
> An ordinary (passive) database does only what it is told. If stock falls below ten, it says nothing until somebody asks. An **active** database watches for itself, like a fire alarm: smoke appears (**event**), is it above the limit? (**condition**), then ring the bell (**action**). The rule is written once in the database, so it works whichever program changed the data, and nobody can forget it.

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

**Example: fraud detection in a bank**

```mermaid
flowchart LR
  E["Event: a withdrawal is inserted"] --> C{"Condition: amount > 1,000,000?"}
  C -->|yes| A["Action: write an alert"]
  A --> T["Fraud team blocks the account or calls the customer"]
  C -->|no| N["Continue normally"]
```

```sql
CREATE TRIGGER fraud_check
AFTER INSERT ON transactions
FOR EACH ROW
WHEN (NEW.amount > 1000000)
  INSERT INTO alerts(acc_no, amount, noted_at)
  VALUES (NEW.acc_no, NEW.amount, CURRENT_TIMESTAMP);
```

(General SQL form. The exact syntax differs a little between products.)

**Row-level and statement-level compared**

| Aspect | Row level | Statement level |
|---|---|---|
| Written with | `FOR EACH ROW` | `FOR EACH STATEMENT`, or left out |
| Runs | Once for **every affected row** | Once for the **whole statement** |
| An UPDATE of 50 rows | 50 times | 1 time |
| An UPDATE of 0 rows | Not at all | Still once |
| Can see | OLD and NEW values of that row | The set of changed rows (transition tables) |
| Suits | Checking or logging each row | Totals, security checks |
| Speed | Slower for large changes | Faster |

> [!POINTS]
> - **Active database, definition:** a database that contains rules which run automatically when certain events occur.
> - **Trigger:** the usual SQL form of an active rule.
> - **Event:** what starts the rule: usually INSERT, UPDATE or DELETE, and sometimes a time.
> - **Condition:** a test made after the event. The action runs only if it is true; if no condition is written, it always runs.
> - **Action:** the SQL statements or procedure to be carried out.
> - **BEFORE trigger:** runs before the change, so it can check or correct the new values.
> - **AFTER trigger:** runs after the change, so it suits logs and totals.
> - **INSTEAD OF trigger:** replaces the original operation, mainly on views that cannot be updated directly.
> - **Row-level and statement-level:** if one UPDATE changes 50 rows, a row-level trigger runs 50 times and a statement-level trigger once.
> - **OLD and NEW:** the row's values before and after the change.
> - **Immediate, deferred and detached:** the condition is checked at once, at the end of the transaction, or in a separate transaction.
> - **Termination problem:** triggers may activate each other for ever. *Example:* A updates table B, whose trigger updates A.
> **Applications:** power-plant and production control, stock (inventory) control, share trading, network management, air traffic control, and medical or financial decision support.
>
> **Weaknesses:**
> - **No good design method:** it is difficult to plan and analyse many rules together.
> - **Lack of standard:** trigger syntax differs between products.
> - **Few tools:** finding which trigger caused a change is hard.
> - **Performance:** each change may start more work.

## Temporal databases | imp

> [!PLAIN] Keeps the old values too, with the dates when each was true.

> [!KEY]
> A temporal database stores ==history: when a fact was true, and when the database knew it==.

> [!WHY]
> A normal database is like a whiteboard: when a salary changes, the old number is wiped off. Then "What was Ram's salary in 2020?" cannot be answered. A temporal database is like a diary: nothing is erased, and each fact carries its dates.
>
> Two kinds of date matter. If Ram's raise began on 1 January but was typed in on 10 January, then 1 January is the **valid time** and 10 January is the **transaction time**.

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

**The three kinds of table, side by side**

*Valid-time table:* when was it true in life?

| Eno | Name | Salary | Valid start | Valid end |
|---|---|---|---|---|
| E1 | Rajesh | 12000 | 2079-03-28 | 2080-06-28 |
| E2 | Dinesh | 15000 | 2079-02-20 | 2080-03-20 |
| E2 | Dinesh | 20000 | 2080-03-21 | now |

*Transaction-time table:* when did the database hold it?

| Eno | Salary | Transaction start | Transaction end |
|---|---|---|---|
| E1 | 12000 | 2079-03-28 10:02:33 | until changed |

*Bitemporal table:* both.

| Eno | Salary | Valid start | Valid end | Trans. start | Trans. end |
|---|---|---|---|---|---|
| E2 | 15000 | 2078-12-15 | now | 2079-01-05 11:00 | 2080-04-02 09:30 |
| E2 | 15000 | 2078-12-15 | 2080-03-20 | 2080-04-02 09:30 | until changed |
| E2 | 20000 | 2080-03-21 | now | 2080-04-02 09:30 | until changed |

**Read it like a story.** Dinesh's raise was valid from 2080-03-21 but was typed in on 2080-04-02. The first row is not deleted: it shows what the database **believed** until then.

```eer
canvas 660 150
line 60,50 620,50
line 380,42 380,58
text 220 35 15000 is true
text 380 80 2080-03-21: raise begins (valid time)
text 480 35 20000 is true
line 60,120 620,120
line 440,112 440,128
text 250 110 database still says 15000
text 540 110 database says 20000
text 440 145 2080-04-02: raise is entered (transaction time)
```

> [!FIX]
> - In the handwritten valid-time table, Dinesh is E2 in one row and E3 in the next. The **same person keeps the same Employee_no**; only the salary and dates change.
> - A bitemporal row needs a transaction **start and end** time, not a single transaction time.

> [!POINTS]
> - **Temporal database, definition:** a database that stores time-related information and supports queries about past, present and future states.
> - **Valid time:** the period when a fact is true in the real world. A user gives it, and may correct it.
> - **Transaction time:** the period when the fact is recorded as current in the database. The system sets it, and it cannot be changed, which makes it good for audits.
> - **Bitemporal relation:** keeps both, so it can also answer "what did we *believe* on 5 January?"
> - **Snapshot relation:** an ordinary table that shows only the present state.
> - **Update in a valid-time table:** close the old version by setting its end time, then insert a new version.
> - **Delete in a valid-time table:** only set the end time; the history stays.
> - **Tuple versioning:** a new row for every change. Simple, but unchanged values are repeated.
> - **Attribute versioning:** each attribute keeps its own list of values with times inside one object.
> - **Chronon:** the smallest time unit the system uses, such as a day or a second (its *granularity*).
> - **Coalescing:** joining neighbouring rows with equal values into one longer period.
> - **Time series:** values recorded at particular regular times, such as daily share prices.
> - **Rollback of a transaction-time database:** you can ask to see the database exactly as it was at a past moment. Valid time alone cannot do this, because its history may have been corrected.
>
> **Applications explained:**
> - **Finance:** history of share prices.
> - **Reservation systems:** when a room or seat is occupied.
> - **Personnel:** history of salary and position.
> - **Banking:** history of debits, credits and loans.

## Spatial databases | must | 2082, 2081, 2079

> [!PLAIN] A database that understands maps: where things are and how near they are.

> [!KEY]
> A spatial database ==stores and queries objects in space== (points, lines, polygons) with spatial operators and indexes.

> [!WHY]
> You could store a hospital's latitude and longitude as two ordinary numbers. But then ask: "Which hospitals are within 5 km of me?" or "Which roads cross this river?" An ordinary database does not know what distance or crossing means, and a B+ tree sorts in one direction only, while a map has two. A spatial database adds **shapes as data types**, **questions about space** and **indexes for two dimensions**.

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

**An R-tree on the map**

```eer
canvas 640 230
area 20 20 280 190 MBR A
area 340 20 280 190 MBR B
rect h1 90 80 Hospital 1
rect h2 215 160 Hospital 2
rect h3 420 85 Hospital 3
rect h4 540 165 Hospital 4
text 320 222 A query about the left side checks only A and skips B completely
```

| Spatial data | Non-spatial data |
|---|---|
| Position and shape of rivers, farms, roads; weather maps; medical images | Names, phone numbers, emails |

> [!POINTS]
> - **Spatial database, definition:** a database optimised to store and query data about objects in space.
> - **Point, line and polygon:** a location with no size, a path with length, and an area with a boundary.
> - **Raster data:** a grid of cells with values, such as a satellite image.
> - **Topological operators:** relations that remain when the map is stretched, such as inside, touches and overlaps.
> - **Directional operators:** compare positions, such as north of or above.
> - **Metric operators:** calculate numbers, such as distance and area.
> - **Range query:** finds objects inside a given region.
> - **Nearest-neighbour query:** finds the object or objects closest to a location.
> - **Spatial join (overlay):** pairs objects of two sets by a spatial condition, such as houses inside flood zones.
> - **R-tree:** a balanced tree like a B-tree, in which each node stores a rectangle enclosing its children. Rectangles may overlap, so a search may follow several branches.
> - **Minimum bounding rectangle (MBR):** the smallest upright rectangle that contains a shape. It is quick to compare, and the exact shape is checked only for those that remain.
> - **Quadtree:** divides an area into four equal parts, again and again where there are many objects.
> - **Applications:** maps and navigation, city planning, disaster management, delivery services.
> **Why it is better than separate map files:**
> - **Large data in linked tables:** maps and facts are stored together and stay consistent.
> - **Rules on data entry:** wrong or inconsistent shapes can be refused.
> - **Growth and copies:** it can grow, and can be backed up or replicated like any other database.
> - **3D objects:** some systems also store solids such as buildings.

## Multimedia databases | imp | 2081

> [!PLAIN] A database for pictures, sound and video that can search by what is inside them.

> [!KEY]
> A multimedia database manages ==text, images, audio, video and graphics==, and can search them **by content**.

> [!WHY]
> You can store a photo as a file in any database, but can you ask for "photos that look like this sunset"? The database sees only millions of bytes. A multimedia database describes what is **inside** the media (colours, shapes, sounds) as numbers called *features*, and compares those. The answer is not a yes-or-no match but a list of the most similar items.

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

**What is stored for each media item**

```eer
canvas 660 230
rect M 330 115 Song: folk.mp3
rect A 110 50 Media data / the sound itself
rect B 550 50 Media format data / MP3, 44.1 kHz, 128 kbps
rect C 110 180 Media keyword data / Pokhara, 2079, singer
rect D 550 180 Media feature data / tempo, pitch, loudness
line A M
line B M
line C M
line D M
```

> [!POINTS]
> - **Multimedia database, definition:** a database that stores, manages and retrieves different media, such as text, images, audio and video.
> - **Metadata-based retrieval:** searching by descriptions added to the media, such as title, date or tags. Simple, but somebody must write them, and people describe things differently.
> - **Content-based retrieval:** searching by features found automatically in the media itself. *Example:* finding a song by humming.
> - **Feature extraction:** changing media into numbers that describe it, such as the amount of each colour.
> - **Similarity search:** ranking items by how near their features are to those of the query.
> - **Segmentation:** dividing a video into *shots* and scenes, or an image into regions, so that each can be searched.
> - **Compression:** reducing size for storage and transfer. *Lossy* methods, such as JPEG, drop details that people hardly notice.
> - **Synchronization:** keeping sound and picture together while playing.
> - **Quality of service:** delivering data steadily enough for smooth playing.
> - **Applications:** medical images, news archives, video on demand, security cameras and online teaching.
> **Four kinds of content:**
> - **Media data:** the actual image, sound or video.
> - **Media format data:** how it was made and stored, such as resolution, sampling rate and encoding.
> - **Media keyword data:** descriptions about its making, such as place, date and person.
> - **Media feature data:** facts taken from the content itself, such as colours, textures and shapes. Content-based search uses this.
>
> **Challenges:**
> - **Design:** there is no complete method for conceptual, logical and physical design of media.
> - **Storage:** files are huge, so compression and special layouts are needed.
> - **Performance:** playing and searching need much processing power and bandwidth.
> - **Queries and retrieval:** it is hard to say in words what a picture should look like, and matches are only approximate.

## Deductive databases | must | 2082, 2079

> [!PLAIN] You give facts and rules, and it works out answers nobody typed in.

> [!KEY]
> Facts **+** rules **+** an inference engine → ==new facts that were never stored==.

> [!WHY]
> You store "Ram is Shyam's parent" and "Shyam is Hari's parent". Nobody stores "Ram is Hari's grandparent", yet you know it, because you know the **rule**: a parent's parent is a grandparent. A deductive database can do the same. It keeps facts and rules, and works out the rest when asked. This saves storing endless derived facts, and it handles chains of any length, such as ancestors.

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

**Second example: supervisors.** This one is easy to draw in the exam.

```mermaid
flowchart TD
  James --> Franklin
  James --> Jenny
  Franklin --> Rajesh
  Franklin --> Roshan
  Jenny --> Dinesh
```

```prolog
supervise(franklin, rajesh).    supervise(franklin, roshan).
supervise(james, franklin).     supervise(james, jenny).
supervise(jenny, dinesh).

superior(X, Y)    :- supervise(X, Y).
superior(X, Y)    :- supervise(X, Z), superior(Z, Y).
subordinate(X, Y) :- superior(Y, X).

?- superior(james, rajesh).      % yes
?- subordinate(X, james).        % franklin, jenny, rajesh, roshan, dinesh
```

> [!EXAMPLE]
> **How `superior(james, rajesh)` is proved:**
> 1. Rule 1 needs supervise(james, rajesh). There is no such fact.
> 2. Rule 2 needs supervise(james, Z) and superior(Z, rajesh). Take Z = franklin, because supervise(james, franklin) is a fact.
> 3. Now superior(franklin, rajesh) is needed. Rule 1 gives it, because supervise(franklin, rajesh) is a fact.
> 4. So the answer is **yes**.

**Formula to remember:** ==database + inference = deductive database==. A fact looks like a row without column names, and a rule is like a view: a *virtual relation*.

> [!POINTS]
> - **Deductive database, definition:** a database system that can derive new facts from stored facts by means of rules. It joins logic programming with databases.
> - **Fact:** a statement that is directly true, like a row in a table.
> - **Rule:** says that something is true if other things are true, similar to a view.
> - **Extensional database (EDB):** the facts really stored.
> - **Intensional database (IDB):** the facts defined by rules and derived when needed.
> - **Inference engine:** the part that applies the rules to the facts to find answers.
> - **Datalog:** a rule language like Prolog, but designed for databases. The order of its rules does not matter.
> - **Recursive rule:** a rule that uses itself, as ancestor does. It needs a base rule so that it can stop.
> - **Forward chaining (bottom-up):** begins with facts and keeps applying rules until nothing new appears. It may derive facts nobody asked for.
> - **Backward chaining (top-down):** begins with the question and searches only for what can prove it.
> - **Safe rule:** a rule that gives a finite number of results. Each variable in the head must also occur in a normal, non-negated part of the body.

## Information retrieval | imp | 2080

> [!PLAIN] Finding the best documents for some search words.

> [!KEY]
> IR finds ==relevant documents in unstructured text== for a keyword query and **ranks** them.

> [!WHY]
> In a database you ask for the student with roll number 12, and there is one exact answer. In a library search you type "climate farming Nepal" and expect the **most useful** documents first. No document is exactly right or wrong; some are only more relevant. Information retrieval deals with this uncertain matching between a short query and a lot of free text.
>
> To be quick, it prepares an **inverted index** beforehand: for each word, a list of the documents containing it.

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

| More differences | Information retrieval | Data retrieval |
|---|---|---|
| Works on | Documents, mainly text | Records in a DBMS |
| Finds | Information **about a subject** | Data that **satisfies the query** |
| Structure and meaning | Loose; words can be ambiguous | Well defined |
| Matching | Approximate, best match | Exact match |
| Order of results | By **relevance** | None, unless ORDER BY is used |
| Nature of the model | Mostly probabilistic | Deterministic |
| A small error | Is tolerated | Makes the answer wrong |

> [!POINTS]
> - **Information retrieval, definition:** finding documents in a large collection of unstructured text that satisfy a user's information need.
> - **Relevance:** how well a document answers what the user really wanted.
> - **Tokenization:** dividing text into separate words.
> - **Stop-word removal:** dropping very common words such as "the" and "is", which say little about the topic.
> - **Stemming:** reducing words to a common root, so that "connected" and "connection" both match "connect".
> - **Inverted index:** a list from each term to the documents that contain it. "Inverted" because it goes from word to document, not from document to word.
> - **Boolean model:** a document either satisfies the AND/OR/NOT condition or not. Clear, but it gives no order.
> - **Vector space model:** documents and query become lists of weights, and those with the smallest angle between them are most similar.
> - **Probabilistic model:** orders documents by their estimated chance of being relevant.
> - **TF (term frequency):** how often the word occurs in the document. **IDF (inverse document frequency):** higher for words found in few documents.
> - **Precision:** the share of the results that are relevant. **Recall:** the share of all relevant documents that were found. Raising one often lowers the other.

## Web search | basic

> [!PLAIN] Collect web pages, list which words are where, then put the best pages first.

> [!KEY]
> Crawl → index → rank. ==Links between pages== are used to judge importance.

> [!WHY]
> A search engine does not search the web when you press Enter; that would take days. It has already visited billions of pages and built an index, so your query looks only at this index. The harder problem is order: a million pages contain your words, so which ten come first? The clever idea was to treat a **link as a vote**: a page that many important pages link to is probably important.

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

> [!POINTS]
> - **Web search, definition:** information retrieval applied to the web, where pages are linked, numerous and constantly changing.
> - **Crawler (spider):** a program that visits pages, saves them and follows their links to find more.
> - **Indexer:** reads the saved pages and builds the inverted index.
> - **Query processor:** cleans the user's words and finds the matching pages in the index.
> - **Ranking:** puts results in order using page content, links and other signals.
> - **PageRank:** gives each page a score based on the number and the importance of pages linking to it.
> - **HITS:** gives each page two scores. An *authority* has good information; a *hub* links to many good authorities.
> - **Web content mining:** finds useful information in the text and media of pages.
> - **Web structure mining:** studies the links to find important or related pages.
> - **Web usage mining:** studies what visitors do, by means of server logs.
> - **Difference from ordinary IR:** the web is far larger, has links to use, changes all the time, and includes pages that try to cheat the ranking (*spam*).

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
