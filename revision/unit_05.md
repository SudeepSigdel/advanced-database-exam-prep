## Active databases and triggers
def :: active database ==runs rules automatically when events happen==; Event → Condition → Action (ECA)
Event :: INSERT; UPDATE; DELETE; time
Condition :: WHEN; optional
Action :: SQL statements; procedure
Timing :: BEFORE (check, correct); AFTER (log, totals); INSTEAD OF (views)
Consideration :: immediate; deferred (at commit); detached (separate transaction)
OLD / NEW :: INSERT = NEW; UPDATE = both; DELETE = OLD
Applications :: stock control; fraud detection; share trading; production control; air traffic; medical
fig :: C{"Condition true?"}
```
CREATE TRIGGER fraud_check
AFTER INSERT ON transactions
FOR EACH ROW
WHEN (NEW.amount > 1000000)
  INSERT INTO alerts(acc_no, amount, noted_at)
  VALUES (NEW.acc_no, NEW.amount, CURRENT_TIMESTAMP);
```
| Aspect | Row level | Statement level |
| Written | FOR EACH ROW | FOR EACH STATEMENT |
| Runs | Per affected row | Once per statement |
| 50 rows | 50 times | 1 time |
| 0 rows | Not at all | Once |
| Sees | OLD, NEW | Transition tables |
| Speed | Slower | Faster |
pros :: business rules; audit, logging; derived data; alerts; replication; security
cons :: hard to debug; cascading; termination (endless loop); confluence (order); slower updates; no standard; few tools

fig :: Event: a withdrawal is inserted
ex :: Total salary trigger: event = INSERT on employee, condition = none, action = add NEW.salary to the department total.
mem :: ECA | Every Cat Attacks | Event, Condition, Action
mem :: BAI | - | BEFORE, AFTER, INSTEAD OF
tip :: **Fire alarm**: smoke = event, above the limit? = condition, bell = action.

## Temporal databases
def :: stores ==history: when a fact was true and when the database knew it==
Valid time :: real world; user sets it; Vst, Vet; can be corrected
Transaction time :: in the database; system sets it; Tst, Tet; cannot be changed; audit, rollback
Bitemporal :: both; 4 time columns
Snapshot :: ordinary table; present only
Update :: close old row; add new row
Delete :: set the end time only
Tuple versioning :: new row per change
Attribute versioning :: list of values with times
Terms :: chronon; period; time series; coalescing
Operators :: before; after; during; overlaps; meets
Standards :: TSQL2; SQL:2011
Applications :: finance; reservation; personnel; banking; insurance; medical
fig :: line 60,50 620,50
| Name | Salary | Vst | Vet |
| Ram | 40000 | 2018-01-01 | 2021-12-31 |
| Ram | 50000 | 2022-01-01 | now |
pros :: full history; audit; past, present, future queries
cons :: more storage; complex queries; repeated values

fig :: A["2018-01-01 to
ex :: Raise true from 2080-03-21, typed in on 2080-04-02 (bitemporal)
| Salary | Valid start | Valid end | Trans. start | Trans. end |
| 15000 | 2078-12-15 | now | 2079-01-05 | 2080-04-02 |
| 15000 | 2078-12-15 | 2080-03-20 | 2080-04-02 | until changed |
| 20000 | 2080-03-21 | now | 2080-04-02 | until changed |
mem :: VTB | - | Valid time, Transaction time, Bitemporal
tip :: **V**alid = in the **v**illage (real life). **T**ransaction = **t**yped into the computer. **Bi** = both.

## Spatial databases
def :: ==stores and queries objects in space==; geometry + operators + indexes
Data types :: point (hospital); line (road); polygon (district); raster (cells)
Topological operators :: inside; contains; overlaps; touches; disjoint
Directional operators :: north of; above; in front of
Metric operators :: distance; area; length
Queries :: range (inside area); nearest neighbour; spatial join
Analysis types :: measurement; spatial statistics; flow; location; terrain; search
Indexes :: R-tree (MBR); quadtree (four parts); grid
MBR :: smallest rectangle around a shape
Why needed :: distance and shape queries; 2-D index; linked map + facts; consistency; growth; 3D
Applications :: maps; navigation; city planning; disaster management; delivery
fig :: S["Spatial data types"]
fig :: area 20 20 280 190 MBR A
| Basis | Regular database | Spatial database |
| Data | Numbers, text | Geometry, raster |
| Operators | =, <, > | Topological, directional, metric |
| Index | B+ tree, hash | R-tree, quadtree, grid |
| Question | Salary > 50,000? | Hospitals within 5 km? |
| Output | Tables | Maps |
```
SELECT h.name FROM hospital h, district d
WHERE d.name = 'Kaski' AND ST_Within(h.location, d.boundary);
```

fig :: Root
ex :: Range: hospitals inside Kaski. Nearest: closest ATM. Spatial join: roads crossing rivers.
mem :: TDM | Touch, Direction, Measure | Topological, Directional, Metric
mem :: MSFLTS | My Sister Found Lovely Tibetan Shoes | Measurement, Statistics, Flow, Location, Terrain, Search

## Multimedia databases
def :: manages ==text, images, audio, video, graphics==; search by content
Media data :: the actual image or sound
Media format data :: resolution; sampling rate; encoding
Media keyword data :: place; date; person
Media feature data :: colour; texture; shape
Metadata-based retrieval :: tags, title, date; written by people
Content-based retrieval :: features extracted automatically; similarity; ranked
Features :: image = colour, texture, shape; audio = pitch, loudness; video = scenes, motion, key frames; text = keywords
Processing terms :: feature extraction; segmentation; compression; synchronization; quality of service
Applications :: medical imaging; digital library; video on demand; surveillance; e-commerce; teaching
fig :: rect M 330 115 Song: folk.mp3
fig :: Query: a sample image
| Challenge | Response |
| Huge size | Compression, BLOB |
| No exact match | Similarity search |
| Audio + video together | Synchronization, QoS |
| Many dimensions | Multidimensional index |
pros :: all media together; search by content; sharing
cons :: huge storage; no full design method; heavy processing, bandwidth; approximate matches

ex :: folk.mp3: media = sound, format = MP3 44.1 kHz, keyword = Pokhara 2079 singer, feature = tempo, pitch. Find a song by humming = content-based.
mem :: DFKF | Dogs Follow Kids Fast | Data, Format, Keyword, Feature

## Deductive databases
def :: ==facts + rules + inference engine → new facts==; logic programming + database
Fact :: directly true; stored; EDB (extensional)
Rule :: head :- body; like a view; IDB (intensional)
Inference engine :: applies rules to facts
Query (goal) :: ?- superior(james, rajesh).
Datalog :: Prolog-like; rule order does not matter
Syntax :: `:-` if; `,` AND; Capital = variable; small = constant
Recursive rule :: uses itself; needs a base rule
Safe rule :: finite results; head variables in the positive body
Applications :: expert systems; bill of materials; access control; family trees
fig :: Facts (EDB)
fig :: James --> Franklin
```
supervise(james, franklin).   supervise(franklin, rajesh).      % facts
superior(X, Y) :- supervise(X, Y).                              % base rule
superior(X, Y) :- supervise(X, Z), superior(Z, Y).              % recursive rule
?- superior(james, rajesh).                                     % yes
```
| Forward chaining | Backward chaining |
| Bottom-up | Top-down |
| Starts from facts | Starts from the goal |
| Derives everything | Only what is needed |
| Datalog style | Prolog |

| Relational | Deductive |
| Stored facts | Facts + rules |
| SQL | Datalog, Prolog |
| Recursion limited | Recursion natural |
pros :: derives new facts; recursion; less storage; compact rules
cons :: slow inference; hard to write rules; few products

ex :: Prove superior(james, rajesh): supervise(james, franklin) + superior(franklin, rajesh) → yes.
mem :: FRIQ | Friends Rarely Ignore Questions | Facts, Rules, Inference engine, Query
tip :: **F**orward starts from **F**acts. Backward starts from the question.

## Information retrieval
def :: finds ==relevant documents in unstructured text== for keywords and ranks them
Tokenize :: split into words
Stop-word removal :: drop the, is, a
Stemming :: connected → connect
Inverted index :: term → list of documents
Boolean model :: AND, OR, NOT; no ranking
Vector space model :: weights; cosine similarity
Probabilistic model :: chance of relevance
TF-IDF :: tf × log(N / df); frequent here, rare elsewhere
Precision :: relevant retrieved ÷ retrieved
Recall :: relevant retrieved ÷ all relevant
F-score :: 2PR ÷ (P + R)
Example :: 100 relevant, 80 retrieved, 60 correct; P = 0.75; R = 0.60; F = 0.67
fig :: Tokenize, remove stop words, stem
| Basis | Information retrieval | Data retrieval (DBMS) |
| Data | Unstructured text | Structured tables |
| Query | Keywords | SQL |
| Match | Approximate | Exact |
| Order | By relevance | None (or ORDER BY) |
| Model | Probabilistic | Deterministic |
| Small error | Tolerated | Wrong answer |

ex :: Inverted index of D1 = "database system", D2 = "advanced database"
| Term | Documents |
| database | D1, D2 |
| system | D1 |
| advanced | D2 |
mem :: TSSIMR | The Students Sit In My Room | Tokenize, Stop words, Stem, Index, Match, Rank
mem :: BVP | - | Boolean, Vector space, Probabilistic
tip :: **P**recision ÷ what you **p**icked. **R**ecall ÷ the **r**eal total.

## Web search
def :: IR on the web: ==crawl → index → rank==; links judge importance
Crawler :: visits pages; saves; follows links
Indexer :: inverted index
Query processor :: cleans words; finds pages
Ranking :: content; links; other signals
PageRank :: important pages link to it; link = vote
HITS :: hub (good links); authority (good content)
Web content mining :: text and media
Web structure mining :: link graph
Web usage mining :: click logs, server logs
Different from IR :: huge; linked; changing; spam
fig :: Crawler
cons :: scale; spam; freshness; duplicate pages

ex :: Query "pokhara hotel" → index lists → pages with both words → ranked by content + PageRank.
mem :: CIQR | Cats Inspect Quiet Rooms | Crawler, Indexer, Query processor, Ranking
mem :: CSU | - | Content, Structure, Usage
tip :: **Hub** = bus station (points everywhere). **Authority** = the place people want to reach.
