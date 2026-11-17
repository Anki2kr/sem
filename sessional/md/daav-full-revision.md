BCD-301-V · BCA SEMESTER V

# Data Acquisition, Analysis & Visualization

Quick revision · end-semester exam · definitions, diagrams, differences, mnemonics, short answers. Full notes: daav-full-notes.html

Unit I · Introduction: Big Data, Hadoop, NoSQLUnit II · Big Data Modeling and ManagementUnit III · Data AcquisitionUnit IV · Data Analysis

## Unit I Introduction: Big Data, Hadoop, NoSQL

What big data is, where it comes from, and the three tool families built to handle it: Hadoop, its ecosystem, and NoSQL databases.

### Important questions (Unit I)

1. What is Big Data? Discuss in detail → 1.1, 1.2
2. Sources of Big Data → 1.4
3. Types of Big Data with real-world examples → 1.3
4. Technologies used in Big Data (Hadoop, HDFS, NoSQL, open source) → 1.6, 1.8, 1.9, 1.13, 1.12
5. Hadoop architecture and how it helps Big Data → 1.11, 1.8
6. 5 V's of Big Data → 1.2
7. NoSQL: why use it, advantages and disadvantages → 1.13, 1.14
8. Integrating diverse data; aggregate data model → 1.7, 1.15

### 1.1 Big Data: Introduction and evolution

> **Definition: Big data** refers to data sets whose volume, velocity and variety exceed the capacity of traditional database systems to capture, store, manage and analyse them, and which therefore need new, distributed and cost-effective forms of processing to extract insight and support decisions.

**Fig 1.1 · Evolution of data management leading to big data**

Diagram labels: Flat files | 1960s | RDBMS | 1970s onward | Data warehouse | 1990s | Hadoop / NoSQL | 2006 onward | Cloud + data lakes | 2010s onward

Draw it: five boxes joined by arrows in order, a decade under each.

| Point | Traditional data | Big data |
|---|---|---|
| Size | Gigabytes to a few terabytes | Terabytes to petabytes and beyond |
| Structure | Mostly structured (tables) | Structured + semi-structured + unstructured |
| Schema | Schema-on-write, fixed | Often schema-on-read, flexible |
| Architecture | Centralised, scale-up | Distributed, scale-out |
| Processing | Mostly batch SQL on one server | Parallel batch and real-time streaming |
| Hardware | High-end servers | Clusters of commodity machines |

> **Common mistake:** "Big data" is not only about size. A small but very fast stream, or data in many mixed formats, is also a big-data problem.

**Fig 1.2 · Advantages of Big Data**

Diagram labels: Decisions | data-driven, not guesswork | Cost | commodity hardware, open source | Fraud | catches unusual patterns fast | Productivity | quick overview of huge data | Service | personalised offers | Agility | faster response than competitors

Draw it: six boxes in a 3×2 grid, one advantage word per box.

> **Mnemonic** Advantages **D-C-F-P-S-A**: **D**ecisions, **C**ost, **F**raud, **P**roductivity, **S**ervice, **A**gility. Disadvantages **T-S-C**: **T**alent, **S**ecurity, **C**ompliance.

> **Quick recall** Big data = data beyond traditional DB capacity (volume/velocity/variety). RDBMS fails due to scale-up limits, fixed schema, speed and cost.

### 1.2 Characteristics of Big Data (the Vs)

> **Definition:** The **characteristics of big data** are the properties that distinguish it from traditional data, commonly summarised as the 5 Vs: Volume, Velocity, Variety, Veracity and Value.

**Fig 1.3 · The 5 Vs of big data**

Diagram labels: Big Data | Volume | size | Velocity | speed | Variety | formats | Veracity | trust / quality | Value | usefulness

Draw it: an oval "Big Data" in the centre, five boxes around it like a star, one V in each.

| V | Question it answers | Everyday example |
|---|---|---|
| Volume | How much? | Photos stored by a social media app |
| Velocity | How fast? | Live cricket-score and click streams |
| Variety | What kinds? | Order table + review text + product images |
| Veracity | Can we trust it? | GPS points that jump due to weak signal |
| Value | Is it worth it? | Recommendations that increase sales |

> **Mnemonic** In order: **S**ize (Volume) · **S**peed (Velocity) · **S**orts (Variety) · **S**ach (Veracity) · **S**ona (Value). Five S words → five Vs in the same order.

> **Common mistake:** Veracity is about *accuracy/quality*, not size; Variability is about *change over time*, not about many formats (that is Variety).

> **Quick recall** 3 Vs (Laney) → 5 Vs: Volume, Velocity, Variety, Veracity, Value; + Variability, Visualization.

### 1.3 Types of Big Data

> **Definition:** Based on organisation, big data is classified as **structured** (fixed schema, rows and columns), **semi-structured** (self-describing tags or keys but no rigid schema) and **unstructured** (no predefined data model).

**Fig 1.4 · Classification of big data by structure**

Diagram labels: Big data types | Structured | RDBMS tables | Spreadsheets | Semi-structured | JSON / XML | Email headers | Unstructured | Text documents | Images, video

Draw it: root box, three child boxes, two example boxes under each.

| Point | Structured | Semi-structured | Unstructured |
|---|---|---|---|
| Schema | Fixed, before storing | Flexible, inside the data (tags/keys) | None |
| Storage | RDBMS, data warehouse | Document DBs, XML/JSON files | HDFS, data lakes, object stores |
| Querying | Easy (SQL) | Moderate (XPath, JSON queries) | Hard (text/image analytics) |
| Scalability | Harder | Better | Very high |
| Example | Employee table | JSON order record | Product review video |

> **Mnemonic T**able · **T**agged · **P**ile → Structured · Semi-structured · Unstructured.

> **Quick recall** Structured = fixed schema (SQL tables); Semi = tags/keys (JSON, XML); Unstructured = no model (text, image, video).

### 1.4 Sources of Big Data

> **Definition: Sources of big data** are the origins from which large data sets are generated; they are broadly grouped as human-generated, machine-generated and organisation (transactional) data.

**Fig 1.5 · Three families of big data sources**

Diagram labels: Sources of big data | Human-generated | Social media | Emails, reviews | Machine-generated | IoT sensors | Web / server logs | GPS, satellites | Organisational | Transactions | ERP / CRM

Draw it: root box, three category boxes, 2-3 example boxes under each.

| Source | Typical type | Typical V stressed | Example |
|---|---|---|---|
| Social media | Unstructured / semi | Variety, Volume | Instagram posts |
| IoT / sensors | Semi-structured | Velocity | Smart electricity meter readings |
| Web logs | Semi-structured | Volume, Velocity | Clickstream of a shopping site |
| Transactions | Structured | Volume, Veracity | Bank / UPI payment records |

> **Mnemonic H-M-O**: **H**umans, **M**achines, **O**rganisations.

> **Quick recall** Human (social, email) · Machine (sensors, IoT, logs, GPS) · Organisation (transactions, ERP/CRM) · plus open/public data.

### 1.5 Examples and applications of Big Data

> **Definition: Big data applications** are uses of large-scale data collection and analysis to improve decisions, predict outcomes or automate processes in a domain such as retail, banking, healthcare or transport.

**Fig 1.6 · Application areas of big data**

Diagram labels: E-commerce | recommendations, dynamic pricing | Banking | fraud detection, credit scoring | Healthcare | patient records, disease trends | Transport | route optimisation, ETA prediction | Telecom | network load, churn prediction | Government | census, tax analytics, smart cities

Draw it: a 3 × 2 grid of boxes, domain name on top, one use below.

**Fig 1.7 · Ten sector-wise applications of big data**

Diagram labels: Education | personalised learning, career prediction | Healthcare | early diagnosis, outbreak prediction | Government | welfare targeting, cyber-security | Media | content recommendation | Weather | forecasting, disaster study | Transport | route and traffic planning | Banking | anti-money-laundering | Marketing | targeted digital campaigns | Business insight | trend and behaviour analysis | Space | mission simulation

Draw it: a 4-wide grid of ten boxes, sector name bold on top, one use underneath.

> **Quick recall** Retail (recommendations), banking (fraud), healthcare (records), transport (routes/ETA), telecom (churn), government (census, smart city) · plus education, media, weather, marketing, business insights, space.

### 1.6 Big Data technologies

> **Definition: Big data technologies** are the software frameworks and platforms used to ingest, store, process, analyse and visualise very large and diverse data sets, typically on distributed clusters.

**Fig 1.8 · Big data technology landscape as layers**

Diagram labels: Visualisation | Tableau, Power BI, dashboards | Analytics / query | Hive, Pig, Spark SQL, ML libraries | Batch processing | MapReduce, Spark | Stream processing | Spark Streaming, Flink, Storm | Distributed storage | HDFS, cloud object store | NoSQL databases | HBase, Cassandra, MongoDB | Ingestion | Sqoop, Flume, Kafka | Data sources | apps, sensors, logs, RDBMS

Draw it: six stacked rectangles bottom-up (sources, ingestion, storage | NoSQL, batch | stream, analytics, visualisation).

| Point | Batch processing | Stream processing |
|---|---|---|
| Data | Stored, bounded data set | Continuous, unbounded flow |
| Latency | Minutes to hours | Milliseconds to seconds |
| Tools | MapReduce, Spark | Kafka Streams, Flink, Spark Streaming |
| Use | Monthly sales report | Live fraud alert |

> **Mnemonic I S P A V** = "**I S**ell **P**ani **A**nd **V**ada" → Ingest, Store, Process, Analyse, Visualise.

> **Common mistake:** Some sources list "Scala and Hadoop" as the two most popular open-source big data frameworks — but **Scala** is a general-purpose JVM programming language (created by Martin Odersky), not a big data framework by itself. **Apache Spark**, which happens to be written in Scala, is the framework usually meant there; Spark itself also offers APIs in Java, Python and R.

> **Quick recall** Layers: ingest (Sqoop/Flume/Kafka) → store (HDFS/NoSQL) → process (MapReduce/Spark, streaming) → analyse (Hive/Pig) → visualise. Core Hadoop is Java; jobs can also be written via Streaming (Python) or Pipes (C++).

### 1.7 Integrating diverse data

> **Definition: Data integration** is the process of combining data from heterogeneous sources (different formats, schemas and systems) into a unified, consistent and usable view for analysis.

**Fig 1.9 · ETL integration pipeline**

Diagram labels: Sources | DB, files, APIs, logs | Extract | Transform | clean, map, join | Load | Data warehouse | → BI reports

Draw it: five boxes in a row: Sources → Extract → Transform → Load → Warehouse.

**Fig 1.10 · ELT pipeline into a data lake**

Diagram labels: Sources | Extract | Load | raw, as-is | Data lake | schema-on-read | Transform | when queried

Draw it: same row as Fig 1.9 but swap order: Extract → Load → Lake → Transform.

| Point | ETL | ELT |
|---|---|---|
| Order | Extract → Transform → Load | Extract → Load → Transform |
| Where transform runs | Separate staging / ETL server | Inside target system (lake / cloud warehouse) |
| Data loaded | Cleaned, structured only | Raw, all types |
| Schema | Schema-on-write | Schema-on-read |
| Best for | Smaller, structured, traditional DW | Large, diverse, big data |

| Point | Data warehouse | Data lake |
|---|---|---|
| Data | Processed, structured | Raw: structured, semi, unstructured |
| Schema | Schema-on-write | Schema-on-read |
| Users | Business analysts (reports) | Data scientists, engineers |
| Storage cost | Higher | Lower (commodity / object storage) |
| Risk | Less flexible | Can become a "data swamp" without governance |

> **Mnemonic** ETL = "Tidy then Load" (warehouse). ELT = "Load then Tidy" (lake).

> **Common mistake:** ETL and ELT have the same three steps; only the position of Transform differs, and with it the place where transformation happens.

> **Quick recall** Integration = combine heterogeneous data into one view; challenges: format, schema, quality, speed; methods: ETL, ELT, schema mapping; warehouse (schema-on-write) vs lake (schema-on-read).

### 1.8 Introduction to Hadoop

> **Definition: Apache Hadoop** is an open-source Java-based framework for distributed storage and distributed processing of very large data sets across clusters of commodity hardware, using simple programming models, and designed to detect and handle failures at the software level.

**Fig 1.11 · Core components of Hadoop (Hadoop 2.x / 3.x)**

Diagram labels: Applications | MapReduce, Spark, Hive, Pig... | YARN | resource management + job scheduling | HDFS | distributed storage | Hadoop Common | shared Java libraries and utilities

Draw it: four stacked boxes, top to bottom: Applications, YARN, HDFS, Common.

**Fig 1.12 · The four core components of Hadoop architecture**

Diagram labels: MapReduce | distributed processing (Map + Reduce) | HDFS | distributed storage in blocks | YARN | resource management + scheduling | Common | shared Java libraries/utilities

Draw it: a row of four boxes, one component name and its one-line role in each.

**Fig 1.13 · Common uses of Hadoop**

Diagram labels: Analytics | TB–PB scale processing | Storage / archiving | low-cost, commodity disks | Data lakes | raw data, no preprocessing | Marketing analytics | CRM data | Risk management | banking / insurance models | AI / ML | data prep + model training

Draw it: a 3 × 2 grid of six boxes, one use-case name in each.

| Point | Hadoop 1.x | Hadoop 2.x / 3.x |
|---|---|---|
| Components | HDFS + MapReduce | HDFS + YARN + MapReduce (and other engines) |
| Resource management | JobTracker + TaskTracker | ResourceManager + NodeManager (YARN) |
| Processing models | MapReduce only | MapReduce, Spark, Tez and others on YARN |
| Default block size | 64 MB | 128 MB |
| NameNode HA | No (single point of failure) | Yes (active + standby) |

> **Mnemonic C-H-Y-M** = "**C**hai **H**ai **Y**aar, **M**asala": Common, HDFS, YARN, MapReduce.

> **Quick recall** Hadoop = open-source framework for distributed storage (HDFS) + processing (MapReduce) with YARN for resources, on commodity hardware; fault tolerant via replication.

### 1.9 HDFS: Hadoop Distributed File System

> **Definition: HDFS** is Hadoop's distributed file system that stores very large files as fixed-size blocks across many DataNodes, replicating each block for fault tolerance, and is designed for write-once, read-many, high-throughput streaming access.

**Fig 1.14 · HDFS architecture: NameNode, DataNodes, racks and 3 replicas of blocks B1, B2**

Diagram labels: HDFS Client | NameNode | metadata: file → blocks | Secondary NN | checkpoint | metadata | heartbeat + block report | Rack 1 | Rack 2 | DataNode 1 | DataNode 2 | DataNode 3 | DataNode 4 | B1 | B2 | data I/O

Draw it: NameNode box on top (Client left, Secondary NN right), two dashed racks below with 2 DataNodes each, write B1/B2 inside so each block appears 3 times.

**Fig 1.15 · How the NameNode rebuilds its state from fsimage + edit log**

Diagram labels: NameNode restart | Load last fsimage | snapshot of metadata | Replay edit log | every change since that snapshot | Current namespace in memory

Draw it: three boxes top to bottom (oval, box, highlighted box, oval) joined by arrows.

**Fig 1.16 · A 500 MB file split into HDFS blocks (block size 128 MB)**

Diagram labels: Block 1 | 128 MB | Block 2 | Block 3 | Block 4 | 116 MB (last)

Draw it: four equal boxes in a row, the last one labelled with the leftover size.

| Point | NameNode | DataNode |
|---|---|---|
| Role | Master | Slave / worker |
| Stores | Metadata (namespace, block map) | Actual data blocks |
| Number per cluster | One active (plus standby in HA) | Many |
| Hardware | Reliable machine, large RAM | Commodity machines, large disks |
| Failure effect | Whole file system unavailable (without HA) | Blocks re-replicated from other copies |

> **Mnemonic** HDFS numbers "**128-3-3**": 128 MB block, 3 replicas, heartbeat every 3 seconds.

> **Common mistake:** The Secondary NameNode is not a backup NameNode that takes over on failure; it only does checkpointing.

> **Quick recall** NameNode = metadata master; DataNode = blocks; blocks 128 MB; replication 3, rack-aware; heartbeats detect failure; write-once read-many.

### 1.10 MapReduce

> **Definition: MapReduce** is a programming model and processing engine for parallel, distributed batch processing of large data sets, in which a **map** function converts input records into intermediate key–value pairs and a **reduce** function aggregates all values that share the same key.

**Fig 1.17 · Phases of a MapReduce job**

Diagram labels: Input file in HDFS | Input splits | one map task per split | Map | record → (key, value) | Shuffle and sort | group values by key | Reduce | (key, [values]) → result | Output files in HDFS

Draw it: six boxes top to bottom with arrows; ovals for first and last.

**Fig 1.18 · Word count with MapReduce**

Diagram labels: Split | Map | Shuffle and sort | Reduce | deer bear river | car car river | deer car bear | (deer,1) | (bear,1) | (river,1) | (car,1) | bear → [1,1] | car → [1,1,1] | deer → [1,1] | river → [1,1] | (bear, 2) | (car, 3) | (deer, 2) | (river, 2)

Draw it: four columns (Split, Map, Shuffle and sort, Reduce); 3 small boxes in the first two, one tall box in the last two, arrows left to right.

| Point | Mapper | Reducer |
|---|---|---|
| Input | (k1, v1) records from a split | (k2, list of v2) after shuffle |
| Job | Filter / transform / emit pairs | Aggregate / summarise per key |
| Parallelism | One task per input split | Number set by the job |
| Output goes to | Local disk of the node | HDFS |

> **Mnemonic S-M-S-R** = "**S**ab **M**ilke **S**ort **R**ukho": Split, Map, Shuffle/Sort, Reduce.

> **Common mistake:** Sorting is not written by the programmer; the framework does shuffle and sort between Map and Reduce.

> **Quick recall** Map → (key, value); shuffle/sort groups by key; Reduce aggregates; map output on local disk, reduce output on HDFS; word count is the classic example.

### 1.11 YARN and Hadoop architecture

> **Definition: YARN** (Yet Another Resource Negotiator), introduced in Hadoop 2, is the cluster resource-management layer that separates resource management and job scheduling from data processing, allowing multiple processing engines (MapReduce, Spark, etc.) to share one Hadoop cluster.

**Fig 1.19 · YARN architecture**

Diagram labels: Client | ResourceManager | Scheduler + AppsManager | submit job | heartbeat / status | resource request | NodeManager 1 | App Master | Container | NodeManager 2

Draw it: ResourceManager box on top with Client on its left; two big NodeManager boxes below, each holding two small boxes (App Master / Containers); dashed arrows RM ↔ NMs.

**Fig 1.20 · Overall Hadoop cluster architecture (master–slave)**

Diagram labels: Master node(s) | NameNode (HDFS) + ResourceManager (YARN) | Worker 1 | DataNode + NodeManager | Worker 2 | Worker N

Draw it: one wide master box on top, three worker boxes in a row below, write the two daemons in each.

**Fig 1.21 · Features of YARN**

Diagram labels: Multi-tenancy | many engines, one cluster | Scalability | bigger clusters than Hadoop 1 | Cluster utilisation | dynamic resource sharing | Compatibility | old MapReduce jobs still run

Draw it: a row of four boxes, one feature name and its one-line benefit in each.

| Layer | Master daemon | Slave daemon |
|---|---|---|
| HDFS (storage) | NameNode (+ Secondary / Standby) | DataNode |
| YARN (resources) | ResourceManager | NodeManager |
| Per application | ApplicationMaster running in a container |  |

> **Mnemonic** "**R**am **N**eeds **A C**ontainer": ResourceManager, NodeManager, ApplicationMaster, Container. Features of YARN, **M-S-C-C**: "**M**eri **S**abzi **C**hatpati **C**hahiye": Multi-tenancy, Scalability, Cluster-utilisation, Compatibility.

> **Common mistake:** The ApplicationMaster is per application, not per cluster; the ResourceManager is per cluster.

> **Quick recall** YARN = RM (Scheduler + AppsManager) + NM per node + AM per app + containers; separates resource management from processing; features: multi-tenancy, scalability, cluster-utilisation, compatibility.

### 1.12 Hadoop ecosystem and open source technologies

> **Definition:** The **Hadoop ecosystem** is the set of **open source** projects (mostly under the Apache Software Foundation) that work with HDFS and YARN to ingest, store, process, query, coordinate and manage big data. Open source means the source code is freely available to use, study, modify and redistribute under a licence such as Apache License 2.0.

**Fig 1.22 · Hadoop ecosystem as layers (bottom: ingestion, top: management)**

Diagram labels: Oozie | workflow scheduling | ZooKeeper | coordination | Hive | SQL-like | Pig | scripting | Spark | in-memory | MapReduce + YARN | processing + resources | HDFS | file storage | HBase | NoSQL on HDFS | Sqoop | RDBMS data | Flume | log data | Kafka | event streams

Draw it: five rows bottom-up: Sqoop|Flume|Kafka, HDFS|HBase, MapReduce+YARN, Hive|Pig|Spark, Oozie|ZooKeeper.

| Tool | Category | One-line role |
|---|---|---|
| Hive | Query / warehouse | Data warehouse layer that lets you query HDFS data with SQL-like HiveQL (originally developed at Facebook). |
| Pig | Scripting | High-level data-flow language Pig Latin for ETL-style transformations, compiled to jobs (originally developed at Yahoo). |
| HBase | NoSQL storage | Distributed column-family database on HDFS for real-time random read/write, modelled on Google Bigtable. |
| Sqoop | Ingestion | Bulk import/export of data between relational databases and Hadoop (the project was retired to the Apache Attic in 2021). |
| Flume | Ingestion | Collects, aggregates and moves large volumes of streaming log/event data into HDFS. |
| ZooKeeper | Coordination | Centralised service for configuration, naming, synchronisation and leader election in distributed systems — in the project's own words, for "maintaining configuration information, naming, providing distributed synchronization, and providing group services". |
| Oozie | Workflow | Workflow scheduler that runs chains of Hadoop jobs (Hive, Pig, MapReduce) in order or on a time/data trigger. |
| Spark | Processing | Fast general-purpose engine using in-memory computation for batch, SQL, streaming and machine learning (originated at UC Berkeley). |
| Kafka | Streaming | Distributed publish–subscribe event-streaming platform for high-throughput real-time data pipelines (originated at LinkedIn). |
| Presto | Query (SQL engine) | Distributed SQL query engine for running interactive analytic queries directly over HDFS and other sources, from gigabytes to petabytes; originated at Facebook (2012), open-sourced in 2013. |
| Impala | Query (SQL engine) | Massively parallel, low-latency SQL query engine for data in HDFS/HBase, originated at Cloudera and now an Apache Software Foundation project. |
| Zeppelin | Analytics notebook | Apache web-based notebook (like Jupyter) for interactive, visual data analytics on top of Spark and Hadoop. |

**Fig 1.23 · Three more Hadoop-ecosystem query/analytics tools**

Diagram labels: Presto | interactive SQL over HDFS | Impala | low-latency SQL on Hadoop | Zeppelin | notebook for Spark/Hadoop

Draw it: three boxes in a row, tool name and one-line role in each.

| Point | Hive | Pig |
|---|---|---|
| Language | HiveQL (declarative, SQL-like) | Pig Latin (procedural data flow) |
| Users | Analysts who know SQL | Programmers / researchers |
| Best for | Reporting, ad-hoc queries on structured data | ETL pipelines, semi-structured data |

| Point | MapReduce | Spark |
|---|---|---|
| Intermediate data | Written to disk | Kept in memory where possible |
| Speed | Slower, especially iterative jobs | Much faster for iterative / interactive work |
| Workloads | Batch only | Batch, SQL, streaming, ML, graph |
| APIs | Java (low-level) | Scala, Java, Python, R (high-level) |

> **Mnemonic** Group by job: **In**gest = Sqoop, Flume, Kafka · **Store** = HDFS, HBase · **Process** = MapReduce, Spark · **Query** = Hive, Pig, Presto, Impala · **Manage** = ZooKeeper (zoo-keeper looks after the animals), Oozie (schedules the jobs) · **Notebook** = Zeppelin.

> **Common mistake:** class-note slides list Presto as "Developed by: Apache Software Foundation". Presto actually originated at Facebook (development started 2012, open-sourced in 2013) and since 2019 is governed by the Presto Foundation under the Linux Foundation, not the Apache Software Foundation — unlike Hive, Pig, HBase, Impala, Oozie and ZooKeeper, which genuinely are Apache Software Foundation projects. Also: Sqoop moves bulk data from RDBMS; Flume moves streaming log data — do not swap them.

> **Quick recall** Hive = SQL, Pig = scripts, HBase = NoSQL on HDFS, Sqoop = RDBMS transfer, Flume = logs, ZooKeeper = coordination, Oozie = workflows, Spark = in-memory engine, Kafka = event streaming, Presto/Impala = interactive SQL engines, Zeppelin = analytics notebook.

### 1.13 Introduction to NoSQL

> **Definition: NoSQL** ("Not only SQL") databases are non-relational, usually schema-less, distributed databases designed to store and retrieve large volumes of structured, semi-structured and unstructured data with horizontal scalability and high availability.

**Fig 1.24 · Vertical scaling (RDBMS) vs horizontal scaling (NoSQL)**

Diagram labels: Bigger server | Server | Scale up | buy a bigger machine | Node | + Node | Scale out | add commodity nodes

Draw it: left, small box with an up-arrow to a bigger box; right, a dashed cluster of equal boxes with one "+ Node".

| Point | RDBMS | NoSQL |
|---|---|---|
| Data model | Tables with rows and columns | Key-value, document, column-family, graph |
| Schema | Fixed, predefined | Dynamic / flexible |
| Scaling | Vertical (scale up) | Horizontal (scale out) |
| Query language | SQL (standard) | Product-specific APIs / query languages |
| Transactions | ACID | Mostly BASE (some offer ACID) |
| Joins | Supported | Usually avoided; data denormalised |
| Best for | Complex queries, strong consistency (banking ledgers) | Huge, fast, varied data (catalogues, feeds, sessions) |
| Examples | MySQL, Oracle, PostgreSQL | MongoDB, Cassandra, Redis, Neo4j |

| Advantages | Disadvantages |
|---|---|
| **Horizontal scaling** on cheap commodity servers | **Weaker consistency**: many systems are eventually consistent (BASE), not strictly ACID |
| **Flexible schema**: add fields without ALTER TABLE | **No standard query language**: each product has its own API |
| Handles **structured, semi-structured and unstructured** data | **Joins and complex queries** are weak or missing |
| **High availability** through replication | **Data duplication** (denormalisation) wastes space and must be kept in sync |
| **Fast reads and writes** for simple access patterns | Less mature tooling, reporting and skilled people than SQL |
| Mostly **open source**, lower cost | Not suited to multi-row transactions such as banking ledgers |
| Data stored close to application objects (fewer mappings) | Schema flexibility can let inconsistent data creep in |
| **No single point of failure**: a replicated, sharded cluster keeps serving even if one node dies | Does not suit highly relational, join-heavy data as well as an RDBMS does |
| Quick to start with for a simple, well-matched access pattern | **Limited or inconsistent GUI/admin tooling** — some products (e.g. MongoDB Compass) have good tooling, many do not |

**Fig 1.25 · CAP theorem triangle (typical textbook classification)**

Diagram labels: C | A | P | Consistency | Availability | Partition tolerance | CA: RDBMS | CP: HBase, MongoDB | AP: Cassandra, CouchDB

Draw it: triangle, circle C at top, A bottom-left, P bottom-right; write CA, CP, AP along the three sides.

| ACID (RDBMS) | BASE (many NoSQL) |
|---|---|
| **A**tomicity: all or nothing | **B**asically **A**vailable: system responds even during failures |
| **C**onsistency: data moves from one valid state to another | **S**oft state: state may change over time without input, as replicas sync |
| **I**solation: concurrent transactions do not interfere | **E**ventual consistency: replicas become consistent given time |
| **D**urability: committed data survives crashes | Favours availability and scale over immediate consistency |
| Pessimistic, strong consistency | Optimistic, weak/eventual consistency |

> **Mnemonic** ACID vs BASE: in chemistry acid and base are opposites, and so are these models (strict vs relaxed). CAP: "**C**ricket **A**lways **P**lays": pick 2, and P is compulsory.

> **Common mistake:** "C" in CAP (all replicas agree) is not the same as "C" in ACID (database constraints stay valid).

> **Quick recall** NoSQL = non-relational, schema-less, scale-out, BASE; CAP: pick C or A during a partition; ACID strict vs BASE eventual.

### 1.14 Types of NoSQL databases

> **Definition:** NoSQL databases are classified by data model into four types: **key-value** stores, **document** stores, **column-family** (wide-column) stores and **graph** databases.

**Fig 1.26 · Four types of NoSQL databases with examples**

Diagram labels: NoSQL databases | Key-value | Redis, DynamoDB | Document | MongoDB, CouchDB | Column-family | Cassandra, HBase | Graph | Neo4j

Draw it: root box, four type boxes, one example box under each.

**Fig 1.27 · Key-value store and document store**

Diagram labels: Key-Value | key | value | u101 | blob | u102 | s77 | get(key) → value | Redis, DynamoDB | Document | { | id: 101, | name: "Asha", | orders: [] | } | JSON / BSON documents | MongoDB, CouchDB

Draw it: left panel a two-column key | value table; right panel a box with a small JSON object in braces.

**Fig 1.28 · Column-family store and graph database**

Diagram labels: Column-family | Row key: u101 | profile | name | city | orders | o1 | o2 | o3 | row → family → column | Cassandra, HBase | Graph | Asha | Ravi | Book | FRIEND | LIKES | nodes + edges | Neo4j

Draw it: left panel a row-key strip with two column-family boxes under it; right panel three circles joined by labelled lines.

| Point | Key-value | Document | Column-family | Graph |
|---|---|---|---|---|
| Unit stored | Key → opaque value | Key → JSON/BSON document | Row key → column families → columns | Nodes and edges |
| Query by content | No (key only) | Yes (fields, indexes) | By row key, column family / column | Traversals (e.g. Cypher) |
| Strength | Speed, simplicity | Flexible rich records | Huge scale, fast writes | Relationships |
| Typical use | Cache, sessions, cart, leaderboards | Catalogue, CMS | Logs, time-series, IoT | Social network, recommendations |
| Examples | Redis, Memcached, DynamoDB | MongoDB, CouchDB | Cassandra, HBase | Neo4j, ArangoDB |

> **Mnemonic K-D-C-G** = "**K**uch **D**in **C**halo **G**oa": Key-value, Document, Column-family, Graph.

> **Common mistake:** A column-family store is not a relational table stored column-wise; each row can have its own set of columns, grouped into families.

> **Quick recall** Key-value (Redis) · Document (MongoDB) · Column-family (Cassandra, HBase) · Graph (Neo4j).

### 1.15 Aggregate data models

> **Definition:** An **aggregate** is a collection of related objects that is treated as a single unit for data manipulation and consistency management. An **aggregate data model** organises data as such units, so that each aggregate is stored, retrieved, updated and distributed as a whole (Sadalage and Fowler, *NoSQL Distilled*; the term comes from Domain-Driven Design).

**Fig 1.29 · Customer and Order aggregates (e-commerce example)**

Diagram labels: Customer aggregate | Customer | id, name | Billing Address | Order aggregate | Order | id, customerId | Order Item | Shipping | Address | Payment | by id

Draw it: two dashed boundaries; left holds Customer → Billing Address; right holds Order with three children (Item, Shipping Address, Payment); a dashed arrow "by id" from Order to Customer.

**Fig 1.30 · Aggregate-oriented vs aggregate-ignorant data models**

Diagram labels: Data models | Aggregate-oriented | Key-value | Document | Column-family | Aggregate-ignorant | Relational | Graph

Draw it: root box, two child boxes, three leaves under "oriented" and two under "ignorant".

> **Common mistake:** some class notes state flatly that "NoSQL databases don't support ACID transactions". This is stated as an absolute and is too strong. Aggregate-oriented databases DO give ACID guarantees *within one aggregate* — the same notes say this a line later ("aggregate-oriented databases support the atomic manipulation of a single aggregate at a time") — and several modern products go further still: MongoDB has supported multi-document ACID transactions since version 4.0 (2018), and graph databases such as Neo4j are fully ACID compliant. The accurate, narrower claim is that NoSQL databases generally do not give cheap ACID transactions spanning *many* aggregates/rows at once (e.g. a banking-style transfer between two accounts) the way an RDBMS does.

| Point | Aggregate-oriented | Aggregate-ignorant |
|---|---|---|
| Examples | Key-value, document, column-family | Relational, graph |
| Unit of storage | Whole aggregate | Rows / nodes and edges |
| Transactions | Atomic within one aggregate | ACID across many rows / nodes |
| Clusters | Easy to shard and replicate | Harder to distribute |
| Best when | Data accessed as a unit in one main way | Data accessed in many ways, relationship-heavy |

> **Mnemonic** "**K**eep **D**ata **C**lubbed" = Key-value, Document, Column-family are aggregate-oriented; **G**raph (and relational) **G**o their own way (ignorant).

> **Common mistake:** Graph databases are NoSQL but they are not aggregate-oriented; do not list them with key-value, document and column-family when asked for aggregate models.

> **Quick recall** Aggregate = related objects handled as one unit; KV (opaque), document (visible), column-family (two-level map) are aggregate-oriented; graph and relational are aggregate-ignorant; atomic per aggregate, aggregate = unit of distribution.

### 1.16 Short answers (1 mark)

- **Q1. Define big data.**: Data sets whose volume, velocity and variety exceed the capacity of traditional database systems to store, manage and analyse, requiring distributed and cost-effective processing to extract insight.

- **Q2. List the 5 Vs of big data.**: Volume (amount), Velocity (speed of generation/processing), Variety (formats), Veracity (trustworthiness/quality), Value (usefulness). Some books add Variability and Visualization.

- **Q3. Differentiate structured and unstructured data.**: Structured data has a fixed schema in rows and columns and is queried with SQL (e.g. bank table). Unstructured data has no predefined model and needs special analysis (e.g. images, videos, free text).

- **Q4. Name three sources of big data.**: Human-generated (social media posts, emails), machine-generated (IoT sensors, web server logs, GPS) and organisational/transactional (sales, banking, ERP records).

- **Q5. Expand ETL and ELT.**: ETL = Extract, Transform, Load (transform before loading, used with data warehouses). ELT = Extract, Load, Transform (load raw data first, transform inside the target, used with data lakes/big data).

- **Q6. Differentiate data lake and data warehouse.**: A data warehouse stores processed, structured data with schema-on-write for reporting. A data lake stores raw data of all types with schema-on-read for exploration and data science.

- **Q7. What is Hadoop?**: An open-source Apache framework for distributed storage (HDFS) and distributed processing (MapReduce, with YARN managing resources) of very large data sets on clusters of commodity hardware.

- **Q8. What is the role of the NameNode?**: The master of HDFS; it stores metadata (namespace, file-to-block mapping, block locations, permissions) and manages DataNodes, but does not store actual data.

- **Q9. What is the default block size and replication factor in HDFS?**: Block size is 128 MB in Hadoop 2.x/3.x (64 MB in Hadoop 1.x); default replication factor is 3. Both are configurable.

- **Q10. Expand YARN and name its components.**: Yet Another Resource Negotiator. Components: ResourceManager (Scheduler + ApplicationsManager), NodeManager, ApplicationMaster and Container.

- **Q11. What happens in the shuffle and sort phase?**: The framework transfers map outputs to reducers, sorts them by key and groups all values of the same key into a list, so each reducer receives (key, list of values).

- **Q12. Expand NoSQL and list its four types.**: "Not only SQL". Types: key-value store (Redis), document store (MongoDB), column-family store (Cassandra, HBase), graph database (Neo4j).

- **Q13. State the CAP theorem.**: A distributed data store cannot simultaneously guarantee Consistency, Availability and Partition tolerance; during a network partition it must give up either consistency or availability.

- **Q14. Expand BASE.**: Basically Available, Soft state, Eventual consistency: the relaxed consistency model used by many NoSQL systems, as opposed to ACID.

- **Q15. What is an aggregate in NoSQL?**: A collection of related objects (e.g. an order with its items, shipping address and payment) treated as a single unit for storage, retrieval, updates and distribution.

- **Q16. Why is a graph database called aggregate-ignorant?**: Because it splits data into many small nodes and edges focusing on relationships, with no notion of an aggregate boundary, like relational databases.

- **Q17. Give two advantages and two disadvantages of NoSQL.**: Advantages: horizontal scaling on commodity servers; flexible schema for semi-structured data. Disadvantages: weaker (eventual) consistency; no standard query language and weak joins.

- **Q18. List the advantages of big data.**: Better decision-making, reduced cost of business processes, fraud detection, increased productivity, improved customer service, and increased agility.

- **Q19. List the disadvantages/challenges of big data.**: Lack of skilled talent, security risks from large pooled data sets, and compliance with data-protection/regulatory requirements.

- **Q20. Name four sectors that use big data applications.**: Any four of: education, healthcare, government, media/entertainment, weather, transportation, banking, marketing, business insights, space.

- **Q21. Why does HDFS split a file into blocks?**: Storing and seeking through one huge file on a single disk is slow; splitting it into fixed-size blocks (128 MB) lets many machines store and read/write parts in parallel, cutting seek time.

- **Q22. What are the fsimage and the edit log?**: The fsimage is a snapshot of the NameNode's metadata at one point in time; the edit log records every change since. On restart the NameNode reloads the fsimage and replays the edit log to rebuild its current state.

- **Q23. List the four features of YARN.**: Multi-tenancy (many engines share one cluster), Scalability, Cluster-utilisation (dynamic resource sharing), Compatibility (old MapReduce jobs still run).

- **Q24. What do RecordReader and OutputFormat do in MapReduce?**: RecordReader converts an input split into (key, value) records for the Map function; OutputFormat (via a RecordWriter) writes the Reducer's final (key, value) pairs to HDFS, one record per line.

- **Q25. Is it correct to say NoSQL databases have no ACID support at all?**: No, that is an oversimplification. Aggregate-oriented NoSQL databases are atomic within a single aggregate, and some products (e.g. MongoDB since v4.0) support multi-document ACID transactions. What NoSQL generally lacks is cheap ACID transactions spanning many aggregates/rows at once, unlike an RDBMS.

### 1.17 Long-answer frames (8 marks)

#### Q1. What is big data? Explain its characteristics, types and sources with examples.

1. Definition of big data; why traditional RDBMS cannot handle it (scale-up, fixed schema, speed, cost).
2. Draw **Fig 1.3** (5 Vs) and explain Volume, Velocity, Variety, Veracity, Value with one example each; mention Variability, Visualization.
3. Types: structured, semi-structured, unstructured; draw **Fig 1.4**; comparison table.
4. Sources: human, machine, organisational; draw **Fig 1.5**; internal vs external.
5. Example: one online order producing all three data types.
6. Conclusion: understanding Vs, types and sources decides the storage and processing technology.

#### Q2. Explain the big data technology landscape and the challenges of integrating diverse data.

1. Definition of big data technologies; need for layered tools.
2. Draw **Fig 1.8**; explain ingestion, storage, NoSQL, batch and stream processing, analytics, visualisation with tool names.
3. Batch vs stream table.
4. Data integration: definition; challenges (formats, schema mismatch, quality, speed, semantics, privacy).
5. Draw **Fig 1.9** (ETL) and **Fig 1.10** (ELT); ETL vs ELT table; schema mapping example; data lake vs warehouse table.
6. Conclusion: ELT + data lakes suit big data; governance avoids a "data swamp".

#### Q3. What is Hadoop? Explain its architecture and core components with features and limitations.

1. Definition; brief history (Nutch, GFS/MapReduce papers, 2006, Apache).
2. Draw **Fig 1.11** (Common, HDFS, YARN, MapReduce) and **Fig 1.20** (master–slave cluster).
3. HDFS in brief: NameNode, DataNode, blocks, replication.
4. MapReduce in brief: map, shuffle-sort, reduce.
5. YARN in brief: RM, NM, AM, container.
6. Features: scalable, fault tolerant, cost-effective, flexible, data locality.
7. Limitations: small files, batch only, slow iterative jobs, complexity; Hadoop 1 vs 2 table.

#### Q4. Explain HDFS architecture. How does HDFS achieve fault tolerance?

1. Definition of HDFS; design goals (large files, write-once read-many, commodity hardware).
2. Draw **Fig 1.14**; explain NameNode (metadata), DataNode (blocks), Secondary NameNode (checkpoint).
3. Blocks: 128 MB default; draw **Fig 1.16**; worked example: 500 MB → 4 blocks, 12 replicas, 1500 MB.
4. Fault tolerance: replication factor 3, rack-aware placement, heartbeats and block reports, re-replication, NameNode HA; erasure coding in Hadoop 3.
5. NameNode vs DataNode table.
6. Conclusion: reliability comes from software replication, not expensive hardware.

#### Q5. Explain MapReduce with the word count example. Describe YARN.

1. Definition of MapReduce; map and reduce function signatures.
2. Draw **Fig 1.17**; explain input split, map, combiner, partitioner, shuffle and sort, reduce.
3. Draw **Fig 1.18**; word count worked example with result (bear 2, car 3, deer 2, river 2) and pseudocode.
4. YARN definition; draw **Fig 1.19**; ResourceManager, NodeManager, ApplicationMaster, container.
5. Job execution flow on YARN; why YARN replaced JobTracker/TaskTracker.
6. Conclusion: MapReduce limits (disk I/O) → Spark on YARN.

#### Q6. Describe the Hadoop ecosystem / open source big data technologies.

1. Meaning of open source and of the Hadoop ecosystem.
2. Draw **Fig 1.22** (layered ecosystem).
3. One paragraph-point each: Sqoop, Flume, Kafka (ingestion); HDFS, HBase (storage); MapReduce, Spark (processing); Hive, Pig (query); ZooKeeper, Oozie (management).
4. Tables: Hive vs Pig, MapReduce vs Spark.
5. Advantages and challenges of open source.
6. Conclusion: tools are combined into pipelines, not used alone.

#### Q7. What is NoSQL? Compare with RDBMS, explain its types and aggregate data models.

1. Definition; why NoSQL (scale-out, flexible schema, impedance mismatch); draw **Fig 1.24**.
2. RDBMS vs NoSQL table; CAP theorem with **Fig 1.25**; ACID vs BASE table.
3. Four types with **Fig 1.26**, **Fig 1.27**, **Fig 1.28**; uses and examples; comparison table.
4. Aggregate definition; draw **Fig 1.29** (customer and order aggregates); JSON order document.
5. Aggregate-oriented (KV, document, column-family) vs aggregate-ignorant (relational, graph) with **Fig 1.30**.
6. Consequences: atomic per aggregate, unit of distribution, fast designed path, awkward other queries.
7. Conclusion: choose the model that matches the access pattern.

## Unit II Big Data Modeling and Management

How data science turns big data into value (strategy, 5 P's, process steps) and how big data is managed: ingestion, storage, quality, operations, scalability, security and real applications.

### Important questions (Unit II)

1. What is Data Science? Its components and the 5 P's → 2.1, 2.3, 2.4
2. Complete data science process with an example → 2.5
3. Big data modeling and management: ingestion, storage, security, scalability → 2.6, 2.7, 2.8, 2.11
4. Case study: Big Data Management Plan for customer data → 2.13
5. Real-world data science example and advanced techniques → 2.14

### 2.1 Data Science: Getting Value out of Big Data

> **Definition: Data science** is the process of using data (often big data from many sources) with statistics, computing and domain knowledge to produce **insights** that lead to informed **actions**, and therefore to business or scientific **value**.

**Fig 2.1 · Value chain: data becomes value only through insight and action**

Diagram labels: Big data | many sources | Analysis | data science | Insight | Action | Value

Draw it: 5 boxes in a row joined by arrows, last box (Value) shaded.

| Data | Information / Insight |
|---|---|
| Raw facts, unprocessed | Processed, meaningful result |
| No decision possible directly | Supports a decision |
| Example: 10 lakh UPI transactions | Example: "these 40 accounts look fraudulent" |

> **Mnemonic D-A-I-A-V**: "Data Analysis Is Actually Valuable" = Data → Analysis → Insight → Action → Value.

> **Common mistake:** writing "more data = more value". Value comes from insight + action, not from size alone.

> **Quick recall** Data → Analysis → Insight → Action → Value; integrating diverse sources is where big data gives new value.

### 2.2 Building a Big Data Strategy

> **Definition:** A **big data strategy** is an organisation's plan for using big data and analytics to meet clearly defined business objectives, covering the team, leadership buy-in, data sharing and policies, and an analytics-driven culture. The first step is always the **business objective**.

**Fig 2.2 · Steps in building a big data strategy (iterative)**

Diagram labels: Start | Set business objectives | Build diverse team | Get organisational buy-in | Build in-house expertise | Try small, then deploy | Share data + define policies | Analytics-driven culture | Review and adapt

Draw it: oval, 7 boxes top to bottom with arrows, oval "Review and adapt"; shade the first box.

**Fig 2.3 · Five components of a big data strategy document**

Diagram labels: Business goals | objectives the data must serve | Prioritisation | rank use cases by ROI | Governance policy | ownership, quality rules, access | Privacy & security | compliance + encryption + audits | Data architecture | lake / warehouse / hybrid design

Draw it: 5 small boxes side by side, title + 3-word meaning in each; shade Business goals.

> **Mnemonic "Big Plates Get Pretty Aloo"** = Business goals, Prioritisation, Governance, Privacy & security, Architecture.

**Fig 2.4 · The class notes' 7-step roadmap to build a big data strategy**

Diagram labels: Start | 1. Understand business objectives | 2. Initial assessment and scoping | 3. Connect strategy to business goals | 4. Identify big data sources | 5. Create a data strategy roadmap | 6. Set up monitoring and iteration | 7. Plan intelligent, data-driven decisions | Review and adapt

Draw it: oval, 7 numbered boxes top to bottom with arrows, oval "Review and adapt"; shade step 1.

> **Mnemonic "Odd Aunts Cook Idli, Relish Mango Dosa"** = Objectives, Assessment, Connect, Identify (sources), Roadmap, Monitor, Decide.

**Fig 2.5 · Real-estate case study pipeline (as reported in the source notes)**

Diagram labels: Property + demographic data | 1400+ attributes | Amazon S3 | storage | AWS Glue | transform | Prediction model | Likely-sellers list

Draw it: 5 boxes in a row joined by arrows, last box (Likely-sellers list) shaded.

> **Mnemonic "Only Tall Boys Enjoy Tasty Samosa Cutlets"** = Objectives, Team, Buy-in, Expertise, Try small, Share + policies, Culture.

> **Common mistake:** starting with "buy Hadoop" (technology first). Strategy is business-first; tools come after the objective.

> **Quick recall** Objectives → Team → Buy-in → Expertise → Try small → Share/Policies → Culture, and keep revising. Strategy's 5 components: goals, prioritisation, governance, privacy/security, architecture.

### 2.3 Five Components of Data Science

> **Definition:** The **five components of data science** are the essential ingredients of any data science activity: **Purpose**, **People**, **Process**, **Platforms** and **Programmability**. In the UC San Diego "Introduction to Big Data" framing these are called the **five P's** (details in 2.4).

**Fig 2.6 · Five components of data science as five cards**

Diagram labels: Purpose | the question / challenge | People | the team with skills | Process | steps from data to action | Platforms | hardware + software systems | Programmability | languages and tools

Draw it: 5 small boxes side by side, title + 3-word meaning in each; shade Purpose.

| Framing | Five components |
|---|---|
| Coursera / UCSD (Altintas) | Purpose, People, Process, Platforms, Programmability |
| Skill-based (many textbooks) | Domain knowledge, Statistics / maths, Programming, Machine learning, Communication |
| Process-based (some class notes) | Data collection, Data cleaning, EDA & visualisation, Data modeling, Model evaluation & deployment |

**Fig 2.7 · Five components of data science, process-based framing**

Diagram labels: Data collection | Data cleaning | EDA & visualisation | Data modeling | Evaluation & deployment

Draw it: 5 boxes in a row joined by arrows, last box shaded.

> **Mnemonic 5 P** = **P**urpose **P**eople **P**rocess **P**latforms **P**rogrammability ("Pehle Purpose, Phir People, Process, Platform, Programming").

> **Common mistake:** textbooks frame "five components" differently. Write the 5 P's, then add one line naming the skill-based version for full marks.

> **Quick recall** Five components = 5 P's: Purpose, People, Process, Platforms, Programmability (+ Product as output).

### 2.4 Five P's of Data Science

> **Definition:** The **five P's of data science** are **Purpose, People, Process, Platforms and Programmability**: the interdependent parts that together turn big data into a data product and value.

**Fig 2.8 · 5P wheel: five P's around data science**

Diagram labels: Data | Science | Purpose | People | Process | Platforms | Programmability

Draw it: centre circle "Data Science", 5 ellipses around it like a star, one spoke line to each.

| P | Question it answers | Example (food-delivery app) |
|---|---|---|
| Purpose | Why? | Predict delivery time accurately |
| People | Who? | Operations expert, ML engineer, data engineer |
| Process | How (steps)? | Acquire GPS + order data → prepare → model → report → act |
| Platforms | On what systems? | Cloud storage, Spark cluster, streaming system |
| Programmability | With what code/tools? | Python, SQL, scheduled workflows |

> **Mnemonic "Pooja's People Prefer Paneer Pakoda"** = Purpose, People, Process, Platforms, Programmability (same order as the wheel, clockwise from top).

> **Common mistake:** writing "Product" or "Price" (marketing 4P) in place of Programmability. Product is the output of the 5 P's, not one of the five.

> **Quick recall** Why-Purpose, Who-People, How-Process, On what-Platforms, With what code-Programmability.

### 2.5 Steps in the Data Science Process

> **Definition:** The **data science process** is an iterative sequence of five steps: **Acquire** data, **Prepare** it (explore + pre-process), **Analyze** it (build and evaluate models), **Report** the insights, and **Act** on them.

**Fig 2.9 · Data science process loop (5 steps, iterative)**

Diagram labels: find, retrieve | explore, clean | model, evaluate | communicate | apply insight | Acquire | Prepare | Analyze | Report | Act | iterate with new questions

Draw it: 5 boxes in a row with arrows, a return arrow under them from Act back to Acquire; write 2-word hints above.

| Step | Input | Output |
|---|---|---|
| Acquire | Question + data sources | Raw data set |
| Prepare | Raw data | Clean, understood data |
| Analyze | Clean data | Evaluated model / result |
| Report | Model results | Insights, charts |
| Act | Insights | Decision, deployment, value |

**Fig 2.10 · Data science process as a 6-stage cycle (CRISP-DM style)**

Diagram labels: Start | Business / problem understanding | Data understanding | Data preparation | Modeling | Evaluation | Deployment | Cycle repeats

Draw it: oval, 6 boxes top to bottom with arrows, oval "Cycle repeats"; shade the first box.

> **Mnemonic "All Players Are Really Active"** = Acquire, Prepare, Analyze, Report, Act. Prepare = **E**xplore + **P**re-process ("EP").

> **Common mistake:** treating the steps as one-way. The process is iterative; Report / Act often send you back to Acquire or Prepare. Also, the 5-step (Acquire-Prepare-Analyze-Report-Act) and 6-stage (CRISP-DM) versions are the SAME underlying process at different granularity, not two processes to memorise separately — use whichever the question names.

> **Quick recall** A-P-A-R-A; Prepare = explore + pre-process; Analyze = select technique, build model, evaluate. Same idea, 6-stage version: Business understanding → Data understanding → Data preparation → Modeling → Evaluation → Deployment.

### 2.6 Big Data Modeling and Management: Overview

> **Definition: Big data management** is the set of activities and systems for ingesting, storing, ensuring quality of, operating on, scaling and securing very large and varied data so it stays usable. A **data model** describes the data by three parts: **structure**, **operations** and **constraints**.

**Fig 2.11 · Six concerns of big data management**

Diagram labels: Big data management | Ingestion | Storage | Quality | Operations | Scalability | Security

Draw it: one root box, 6 child boxes in a row joined by tree lines.

> **Mnemonic "I Saw Queen Oprah Speak Secretly"** = Ingestion, Storage, Quality, Operations, Scalability, Security. Data model = **SOC**: Structure, Operations, Constraints.

> **Quick recall** Six concerns I-S-Q-O-S-S; data model = structure + operations + constraints.

### 2.7 Data Ingestion

> **Definition: Data ingestion** is the process of getting data from its sources into the data system being built or used (for storage and processing), either in **batches** or as a continuous **stream**, according to an **ingestion policy**.

**Fig 2.12 · Data ingestion pipeline**

Diagram labels: Sources | DB, files, sensors, APIs | collect | Ingestion layer | batch / stream | validate | Staging | clean, convert | load | Storage

Draw it: 4 boxes in order, label arrows collect, validate, load; shade Storage.

| Point | Batch ingestion | Streaming ingestion |
|---|---|---|
| Timing | Periodic (hourly, daily) | Continuous, as generated |
| Latency | High (wait for next batch) | Low (seconds or less) |
| Data size per load | Large chunks | Small records, many per second |
| Use case | Payroll, monthly reports | Fraud alerts, live traffic |
| Example tools | Sqoop, scheduled ETL jobs | Kafka, Flume |

**Fig 2.13 · ETL (top row) vs ELT (bottom row): same 3 steps, different order**

Diagram labels: Extract | Transform | Load

Draw it: two rows of 3 boxes with arrows; top row shade the 3rd box (Load), bottom row shade the 2nd box (Load).

| Point | ETL | ELT |
|---|---|---|
| Order | Extract → Transform → Load | Extract → Load → Transform |
| Transform happens | Before loading, in a separate engine | After loading, inside the target system |
| Best for | Structured data, strict schema, reports | Large raw / unstructured / semi-structured data |
| Target system | Data warehouse | Data lake / cloud platform |

| Feature | Structured | Semi-structured | Unstructured |
|---|---|---|---|
| Definition | Highly organised, predefined schema (rows and columns) | Partially organised with tags/markers for flexibility (JSON, CSV) | No predefined structure or organisation |
| Examples | Relational databases (MySQL, PostgreSQL) | JSON files, NoSQL databases, CSV logs | Images, videos, audio files, text documents |
| Ease of processing | Easiest — strict schema | Moderate — needs parsing and transformation | Most challenging — no structure |
| Storage | Relational databases / data warehouses | Data lakes, NoSQL databases, cloud storage | Data lakes / specialised raw-file storage |
| Ingestion approach | Typically batch | Flexible — real-time or batch | Ingested raw, processed later |
| Tools used | SQL tools: MySQL, PostgreSQL | MongoDB, Google BigQuery (flexible-schema tools) | Hadoop, Apache Spark, AI/ML processing tools |
| Use case examples | Reports, transactional systems | API responses, web/app logs | Image recognition, speech / sentiment analysis |

> **Mnemonic** Ingestion technique choice = **"B-C-I"**: Business need, data Complexity, existing Infrastructure. Ingestion challenges = **"V-Q-S-L"**: Volume, Quality, Security, Latency.

> **Mnemonic** Ingestion questions **"S-S-R-B-T"**: Sources (how many, growing?), Size, Rate, Bad data, Too much / too little.

> **Common mistake:** confusing ingestion with storage. Ingestion moves data in; storage is where it rests.

> **Quick recall** Ingestion = bringing data in; batch vs stream; ETL transforms before loading, ELT after, CDC replicates only the changes; sources are structured/semi-structured/unstructured; plan for volume, quality, security and latency.

### 2.8 Data Storage

> **Definition: Data storage** in big data management is the choice of devices and systems that hold data so that it can be retrieved efficiently, considering **capacity**, **speed** (memory hierarchy), **cost** and how storage **scales**.

**Fig 2.14 · Storage (memory) hierarchy: speed falls and capacity rises going down**

Diagram labels: CPU cache | fastest, smallest, costliest per GB | Main memory (RAM) | fast, volatile | SSD / flash | non-volatile, faster than HDD | Hard disk (HDD) | large, cheap, slower | Archive: tape / cold cloud | slowest, largest, cheapest

Draw it: 5 stacked boxes top to bottom; write "faster" arrow up on the side, "bigger, cheaper" arrow down.

| Point | Data warehouse | Data lake |
|---|---|---|
| Data type | Structured, cleaned | Raw: structured, semi-, unstructured |
| Schema | Schema-on-write (fixed before load) | Schema-on-read (applied when used) |
| Users | Business analysts, reports | Data scientists, exploration |
| Storage cost | Higher | Lower (cheap bulk storage) |

| Point | Primary (RAM) | Secondary (SSD/HDD) |
|---|---|---|
| Speed | Very fast | Slower |
| Volatility | Volatile | Non-volatile |
| Cost per GB | High | Low |
| Capacity | GBs | TBs to PBs (with many disks) |

**Fig 2.15 · Three big-data storage models**

Diagram labels: File-based | NoSQL databases | Cloud storage

Draw it: 3 boxes side by side, title + one line in each.

> **Mnemonic** Hierarchy top to bottom **"Clever Rats Steal Hot Tea"** = Cache, RAM, SSD, HDD, Tape. Storage models = **"F-N-C"**: File-based, NoSQL, Cloud.

> **Common mistake:** saying SSD is volatile. SSD is non-volatile; only RAM (and cache) are volatile.

> **Common mistake:** the notes list only 3 NoSQL types under storage (key-value, column-based, document) — missing the 4th, standard type: **graph databases** (e.g. Neo4j), used for highly connected data such as social graphs or recommendation networks.

> **Quick recall** Cache → RAM → SSD → HDD → Tape: speed down, capacity up, cost per GB down; choose by capacity, speed, cost, scale. Storage models: file-based (HDFS), NoSQL (4 types), cloud object storage — checked for scalability, fault tolerance, high availability.

### 2.9 Data Quality

> **Definition: Data quality** is the degree to which data is accurate, complete, consistent, valid and timely for its intended use. **Data cleaning** is the process of detecting and fixing or removing dirty data (missing, invalid, duplicate, inconsistent values and outliers).

**Fig 2.16 · Data quality / cleaning flow**

Diagram labels: Raw data | Profile / explore | Detect issues | missing, invalid, duplicate | Fix: remove, estimate, merge | Validate against rules | Clean data

Draw it: parallelogram "Raw data", 4 process boxes downward, parallelogram "Clean data".

**Fig 2.17 · The 6 DQAF dimensions**

Diagram labels: Completeness | % of data that is not missing | Timeliness | how current the data is for its use | Validity | follows the required format / rule | Integrity | facts are dependable, trustworthy | Uniqueness | each entity recorded only once | Consistency | same fact agrees everywhere it is stored

Draw it: 6 boxes in a 3×2 grid, one-word title + 3-word meaning in each.

> **Mnemonic** DQAF = **"C-T-V-I-U-C"**: Completeness, Timeliness, Validity, Integrity, Uniqueness, Consistency.

> **Common mistake:** some data-quality frameworks name the sixth dimension "Accuracy" instead of "Integrity" — both mean the same thing (the facts are correct/dependable). Use the name your own notes give (Integrity, here) but recognise "Accuracy" as the same idea if a question uses that word instead.

> **Mnemonic** Good quality = **"ACRC"**: Accuracy, Completeness, Relevance, Consolidation. Improve it = **"D-P-V-G-R-A"**: Define standards, Profile, Validate at entry, Govern, Regular audits, Automate monitoring.

> **Mnemonic** Dirty data **"MIDIO"** = Missing, Invalid, Duplicate, Inconsistent, Outliers.

> **Common mistake:** always deleting outliers. Some outliers are real events (a genuine fraud); check before removing.

> **Quick recall** Quality = accurate, complete, consistent, valid, timely; clean MIDIO by remove / estimate / merge / standardise. DQAF scores 6 dimensions (Completeness, Timeliness, Validity, Integrity, Uniqueness, Consistency); good quality = ACRC; improve with define → profile → validate → govern → audit → automate.

### 2.10 Data Operations

> **Definition: Data operations** are the procedures a data model allows for retrieving and manipulating data. They act either on a **single data item** or on a **collection** of items (selection/filtering, projection, join, union, aggregation, sorting), and at big data scale they are run in parallel.

**Fig 2.18 · Classification of data operations**

Diagram labels: Data operations | On single item | Read / update | Transform (crop image) | On collection | Selection / filter | Projection | Join / union | Aggregation

Draw it: root box, 2 children (single item, collection), leaves under each (2 and 4).

| Selection | Projection |
|---|---|
| Chooses rows (items) | Chooses columns (attributes) |
| Based on a condition | Based on attribute list |
| Reduces number of records | Reduces width of each record |

> **Definition: DataOps** is an Agile approach, borrowed from **DevOps**, for building and running the end-to-end data pipeline so that big data reaches business decisions faster, with better quality and predictability.

**Fig 2.19 · DataOps loop for a data pipeline**

Diagram labels: Build pipeline | Automated testing | validate data + logic | Deploy | Monitor | SPC, alerts

Draw it: 4 boxes in a row with arrows, loop the last box back to the first; shade "Automated testing".

> **Mnemonic** Collection operations **"SPJUA"**: "Sab Pizza Jaldi Uthao Abhi" = Selection, Projection, Join, Union, Aggregation.

> **Mnemonic** DataOps = Agile + DevOps for data: automated **test** → **deploy** → **monitor**, on repeat.

> **Common mistake:** mixing selection with projection: selection picks rows, projection picks columns.

> **Quick recall** Single item vs collection; collection ops = select, project, join, union, aggregate (run in parallel for big data). DataOps = Agile/DevOps-style pipeline operation: automated testing + SPC monitoring keep the pipeline fast and trustworthy.

### 2.11 Data Scalability and Security

> **Definition: Data scalability** is the ability of a data system to handle growing data volume and workload by adding resources, either by **scaling up** (a more powerful machine) or **scaling out** (more machines). **Data security** is protecting data from unauthorised access, change or loss through **access control**, **encryption**, **secure transmission** and **privacy** measures.

**Fig 2.20 · Scale up vs scale out**

Diagram labels: Scale up (vertical) | Server | Bigger server | more CPU, RAM, disk | limit: one machine's maximum | Scale out (horizontal) | Node | Node 1 | Node 2 | Node 3 | Node 4 | add more commodity nodes

Draw it: left, small box → big box; right, small box → 2×2 grid of small boxes; label each side.

| Point | Scale up | Scale out |
|---|---|---|
| How | Stronger single machine | More machines |
| Cost | Expensive high-end hardware | Cheap commodity hardware |
| Limit | Hardware ceiling | Practically very high |
| Failure | Single point of failure | Tolerant (replicas) |
| Software | Unchanged | Must be distributed |
| Example | Upgrade DB server RAM | Hadoop / Cassandra cluster |

**Fig 2.21 · Security layers around big data**

Diagram labels: Access control | authentication + authorisation (who can do what) | Encryption at rest | stored data unreadable without key | Secure transmission | encryption in transit (TLS / HTTPS) | Privacy protection | anonymise, mask personal data | Auditing and monitoring | logs of who accessed what

Draw it: 5 stacked boxes, each with one-line meaning; shade Access control.

**Fig 2.22 · CIA triad: the three goals of data security**

Diagram labels: Confidentiality | only authorised people can access it | Integrity | no unauthorised change or tampering | Availability | accessible whenever it is needed

Draw it: 3 boxes in a row, one-word title + short meaning in each.

> **Mnemonic** Scalability **"UP-OUT-PR"**: scale UP, scale OUT, Partition, Replicate. Security **"AESPA"**: Access control, Encryption, Secure transmission, Privacy, Auditing.

> **Mnemonic** Security goals = **"CIA"**: Confidentiality, Integrity, Availability — DLP is an extra control on top of AESPA that stops sensitive data leaving the organisation.

> **Common mistake:** thinking replication is only for backup. It also allows reads from several nodes, improving speed and availability.

> **Quick recall** Scale up = bigger box, scale out = more boxes (+ partition, replicate); key aspects = volume, performance, flexibility. Security = CIA triad (confidentiality, integrity, availability) delivered by access control, encryption (rest + transit), privacy, auditing and DLP.

### 2.12 Real Big Data Management Applications

> **Definition:** A **big data management application** is a real system in which an organisation ingests, stores, cleans, processes, scales and secures large, fast, varied data to support its operations and decisions.

**Fig 2.23 · Energy utility (smart meter) data management pipeline**

Diagram labels: Smart meters | usage readings | stream | Ingestion | validate, flag errors | Storage | distributed, time-stamped | Analytics | demand, outages | Actions | billing, load planning

Draw it: 5 boxes in a row: Meters → Ingestion → Storage → Analytics → Actions; label first arrow "stream".

**Fig 2.24 · Gaming analytics data management pipeline**

Diagram labels: Players | phones, consoles | events | Stream ingestion | clicks, purchases | Scalable store | NoSQL / cluster | Game analytics | retention, revenue | Game changes | offers, balancing

Draw it: 5 boxes in a row: Players → Stream ingestion → Store → Analytics → Game changes; label first arrow "events".

| Concern | Energy utility | Gaming analytics |
|---|---|---|
| Ingestion | Meter readings at fixed intervals | Bursty player events |
| Storage | Time-stamped, long history | Event logs, NoSQL |
| Quality | Missing / faulty readings | Duplicate or out-of-order events |
| Operations | Aggregate usage by area / hour | Aggregate by player / level |
| Scalability | Grows with number of meters | Spikes at launches |
| Security | Household privacy | Accounts and payments |

**Fig 2.25 · Real big data applications across four sectors**

Diagram labels: Healthcare | Finance | fraud detection, algorithmic trading, credit scoring | Retail / e-commerce | Social media | sentiment analysis, trend detection, targeted ads

Draw it: 4 boxes in a row, sector name + 3 short examples in each.

| Everyday use case | How big data helps | Example |
|---|---|---|
| Shopping / advertising | Track spending and search behaviour, then recommend and target ads to the right person | Amazon, Flipkart recommendations; ads retargeted after a search |
| Smart traffic | Combine road cameras and cab GPS data to suggest jam-free, faster routes | Ola / Uber trip data |
| Secure air travel | Sensor data (speed, temperature, moisture) predicts maintenance needs early | Aircraft engine / propeller sensors |
| Autonomous vehicles | Camera + sensor data judges distance, speed and steering in real time | Self-driving car obstacle avoidance |
| Virtual assistants | Location, time and question context are combined to answer naturally | Siri, Google Assistant, Amazon Alexa |
| Education | Search / watch-interest data used to target the right course ad to the right learner | Course ads shown after a tutorial search |

> **Mnemonic** Course cases **"Energy, Games, Flights"** = ConEd, Apmetrix, FlightStats ("Electric Game Flight"). Sectors **"H-F-E-S-S"**: Healthcare, Finance, E-commerce, Social media, Smart cities.

> **Common mistake:** describing an application only by its analysis. For this topic, map the example to all six concerns (ingestion to security).

> **Quick recall** Energy (smart meters) and gaming (player events) pipelines: sources → ingestion → storage → analytics → action, with quality, scale and security at each stage. Sector tour: healthcare, finance, retail/supply-chain, social media, smart cities/IoT all run the same six concerns under different names.

### 2.13 Case study: Big Data Management Plan for customer data

> **Big Data Management Plan:** A documented design that states, for one organisation's data, **how data enters** (ingestion), **where it is kept** (storage), **how it is kept correct** (quality), **what is done with it** (operations), **how the system grows** (scalability) and **how it is protected** (security).

**Fig 2.26 · Big data management plan for customer data from website, app and social media**

Diagram labels: Website | Mobile app | Social media | 1. Ingestion | stream + batch | 2. Storage | data lake + NoSQL | 3. Data quality | clean, dedupe, validate | 4. Operations | 360° customer view | Reports, offers | dashboards, ML models | 5. Scalability + 6. Security wrap every stage

Draw it: three source boxes on the left into Ingestion → Storage → Quality, then down to Operations → Reports; draw one dashed border around the pipeline and write "Scalability + Security" on it.

| Dimension | Plan | Example tools |
|---|---|---|
| **1. Ingestion** | Real-time **streaming** for clicks and app events; **batch** (nightly) for order database and social media exports. Validate format at entry; keep a copy of raw data. Handle peaks with a message queue (buffer). | Kafka / Flume (streams), Sqoop (from RDBMS), social media APIs |
| **2. Storage** | **Data lake** (HDFS / cloud object storage) holds raw data of all types. **NoSQL document store** for customer profiles (flexible fields); **column-family store** for high-volume event history; **data warehouse** for clean, structured reporting data. Hot data on fast disks, old data archived. | HDFS, MongoDB, Cassandra / HBase, Hive |
| **3. Data quality** | Remove **duplicates** (same customer from web, app and social), **validate** email and phone formats, standardise dates, city names and currency, fill or flag **missing values**, detect **outliers** (e.g. order value of ₹99 lakh). Link one customer across channels by email or phone (entity resolution). | Spark jobs, validation rules, data profiling |
| **4. Operations** | **Filter** (active customers), **join** (profile + orders + events), **aggregate** (spend per month, visits per week), **sort / top-N** (best customers), sentiment analysis of social posts, build the 360° view and feed ML models. | Spark, Hive SQL, MapReduce |
| **5. Scalability** | **Scale out** by adding commodity nodes; **partition / shard** data by date and customer id; **replicate** (factor 3) for fault tolerance; auto-scale compute on sale days. | Hadoop / YARN cluster, cloud auto-scaling |
| **6. Security** | **Encryption** at rest and in transit (TLS); **authentication** (Kerberos) and **role-based access control** (analyst sees masked data); **masking / anonymisation** of personal data; audit logs; customer consent and data retention rules as required by India's Digital Personal Data Protection Act, 2023. | Kerberos, Apache Ranger, TLS, encryption keys |

> **Mnemonic "I Saw Queen Operate Scaled Security"** = Ingestion, Storage, Quality, Operations, Scalability, Security.

> **Quick recall** Sources → ingest (stream + batch) → lake + NoSQL → clean and dedupe → join and aggregate into a 360° view → reports and ML; scale out with partitions and replication; secure with encryption, RBAC, masking, audit.

### 2.14 Real-world data science example and advanced techniques

> **Definition:** A **recommendation system** is a data science application that predicts which items (movies, products, songs) a user is likely to prefer, using the user's past behaviour and the behaviour of similar users.

**Fig 2.27 · A recommendation system walked through the five data science steps**

Diagram labels: Question: what should each user watch next? | Acquire: viewing history, ratings, searches, device, time | Prepare: clean logs, remove bots, build user × show matrix | Report: A/B test results, watch-time dashboards | Act: personalised home page for every user

Draw it: six boxes top to bottom, ovals at both ends; write the step name first in each box.

| Technique | What it does here |
|---|---|
| **Collaborative filtering** | Recommends what **similar users** liked (user-based) or items similar to what you liked (item-based) |
| **Matrix factorisation** | Breaks the huge, mostly empty user × item rating matrix into small **hidden taste factors** to predict missing ratings |
| **Content-based filtering** | Uses item features (genre, cast, language) to find shows similar to watched ones |
| **Deep learning** | Neural networks learn complex patterns from long viewing sequences |
| **NLP** | Reads titles, descriptions and reviews; **sentiment analysis** of text |
| **Computer vision** | Analyses images to choose attractive thumbnails |
| **Clustering** | Groups users with similar tastes into segments |
| **Time-series forecasting** | Predicts demand to plan server capacity |
| **A/B testing** | Shows two versions to two random user groups and keeps the one with more watch time |
| **Big data processing** | Spark / Hadoop jobs process billions of viewing events |

| Other real-world uses | Technique |
|---|---|
| UPI / credit card fraud detection | Classification, anomaly (outlier) detection in real time |
| Food delivery time estimate | Regression on distance, traffic, restaurant prep time |
| Crop disease detection from leaf photos | Deep learning (computer vision) |
| Weather and demand forecasting | Time-series models |
| Customer support chatbots | NLP |
| Early disease diagnosis (diabetes, heart disease) | Classification on medical records + image data |
| Self-driving cars, facial recognition | Deep learning (computer vision / image recognition) |
| Real-time trading (statistical arbitrage) | Pattern / anomaly detection on large-scale market data |
| Flight-delay prediction, dynamic pricing (travel) | Regression / classification on historical + live data |

> **Mnemonic "C-M-D-N"** core recommender toolkit = **C**ollaborative filtering, **M**atrix factorisation, **D**eep learning, **N**LP; checked by **A/B testing**.

> **Quick recall** Recommendation system: acquire viewing data → prepare user × item matrix → collaborative filtering / matrix factorisation / deep learning → A/B test → personalised page. Cosine similarity finds similar users.

### 2.15 Short answers (1 mark)

- **Q1. Define data science.**: Using data with statistics, computing and domain knowledge to produce insights that lead to actions and value. Chain: data → analysis → insight → action → value.

- **Q2. How is value obtained from big data?**: By integrating diverse data, analysing it to get insight, and acting on that insight (e.g. fraud detection, recommendations). Size alone gives no value.

- **Q3. What is the first step of a big data strategy?**: Defining business objectives (short and long term) with stakeholders; then team, buy-in, expertise, pilot, data sharing with policies, and analytics culture.

- **Q4. List the five P's of data science.**: Purpose, People, Process, Platforms, Programmability. They are also called the five components of data science.

- **Q5. What is "Programmability" in the 5 P's?**: The ability to program the analysis with languages and tools (Python, R, SQL, MapReduce, workflows) so steps are repeatable and scalable.

- **Q6. List the steps of the data science process.**: Acquire, Prepare (explore + pre-process), Analyze, Report, Act. The process is iterative.

- **Q7. What happens in the Prepare step?**: Explore: understand the nature of data by preliminary analysis (statistics, plots). Pre-process: clean dirty data and wrangle it (scaling, transformation, feature selection).

- **Q8. What are the steps in Analyze?**: Select technique (classification, regression, clustering etc.), build model, evaluate model.

- **Q9. Define data ingestion.**: Getting data from its sources into the data system for storage and processing, in batches or as a stream, under an ingestion policy.

- **Q10. Differentiate batch and streaming ingestion.**: Batch loads large chunks periodically with high latency (nightly sales). Streaming loads records continuously with low latency (sensor data, fraud alerts).

- **Q11. What is the memory hierarchy?**: Ordering of storage by speed and cost: cache → RAM → SSD → HDD → tape. Going down: slower, larger, cheaper per GB.

- **Q12. Name four dirty-data issues.**: Missing values, invalid values, duplicate records, inconsistent values (also outliers).

- **Q13. Differentiate selection and projection.**: Selection picks rows that satisfy a condition; projection picks chosen columns (attributes) of each row.

- **Q14. What is aggregation?**: A collection operation computing summary values (sum, count, average, min, max) over groups, e.g. total sales per city.

- **Q15. Differentiate scale up and scale out.**: Scale up: a more powerful single machine (hardware ceiling). Scale out: add more commodity machines to a cluster (partitioning + replication).

- **Q16. List data security measures.**: Access control (authentication, authorisation), encryption at rest, secure transmission (TLS), privacy (anonymisation, masking), auditing.

- **Q17. What are the three components of a data model?**: Structure (organisation of data), operations (what can be done), constraints (rules data must obey).

- **Q18. What is a big data management plan?**: A design stating how data is ingested, stored, kept at good quality, processed (operations), scaled and secured for an organisation's data.

- **Q19. Why is a data lake used for customer data from web, app and social media?**: It stores raw data of every type (structured, JSON, text, images) cheaply at scale, with schema applied only when data is read.

- **Q20. What is collaborative filtering?**: A recommendation technique that suggests items liked by users with similar behaviour, measured with a similarity such as cosine similarity.

- **Q21. What is A/B testing?**: Showing two versions to two random groups of users and keeping the version that performs better on a chosen metric.

- **Q22. What should be settled before building a big data strategy?**: Clear objectives, an approximate budget (with room for contingencies), a realistic time frame, and documentation of the existing data/systems.

- **Q23. List the five components of a big data strategy document.**: Business goals & objectives, prioritisation of use cases, data governance policy, data privacy & security needs, data architecture. (Different from the 5 P's of data science.)

- **Q24. Name any three factors that affect how long a big data strategy takes.**: Team size, volume/complexity of data, and regulatory/compliance requirements (also: technical debt, infrastructure specifics).

- **Q25. Give an alternate "five components of data science" answer built from the process.**: Data collection, data cleaning, EDA & visualisation, data modeling, model evaluation & deployment — the data science process (2.5) relabelled as components.

- **Q26. What is CRISP-DM?**: A widely used 6-stage cyclic data-mining process: business understanding, data understanding, data preparation, modeling, evaluation, deployment — the same idea as the 5-step Acquire-Prepare-Analyze-Report-Act process at finer granularity.

- **Q27. What did the real-estate case study predict, and with which tools?**: Which homeowners were about to sell their house, using Amazon S3 for storage and AWS Glue for data processing; the case study reports about 70% prediction accuracy.

- **Q28. What is a DQAF?**: Data Quality Assessment Framework: scores a dataset on 6 dimensions — completeness, timeliness, validity, integrity, uniqueness, consistency — each typically rated 0-100.

- **Q29. What are the 4 aspects of good data quality?**: Accuracy, Completeness, Relevance, Consolidation (ACRC) — error-free, nothing needed missing, fits the task, no duplicates.

- **Q30. Differentiate ETL and ELT.**: ETL transforms data before loading it into a warehouse (structured, strict schema). ELT loads raw data first into a lake / cloud platform and transforms it later, on demand.

- **Q31. What is Change Data Capture (CDC)?**: A technique that captures only the inserts/updates/deletes made at a source and replicates just those changes to the target in real time, instead of reloading the whole dataset.

- **Q32. What is DataOps?**: An Agile, DevOps-inspired approach to building and running the data pipeline (automated testing, monitoring, fast delivery) so big data reaches decisions faster and more reliably.

- **Q33. What is Data Loss Prevention (DLP)?**: Systems and policies that stop sensitive data from leaving an organisation's control, e.g. blocking an unauthorised export of customer files.

- **Q34. What is the CIA triad in data security?**: Confidentiality (only authorised access), Integrity (no unauthorised change), Availability (accessible when needed) — the three goals of data security.

- **Q35. Name the four NoSQL storage types.**: Key-value (Redis, DynamoDB), document (MongoDB), column-family (Cassandra, HBase), graph (Neo4j).

- **Q36. Give two examples of cloud object storage.**: AWS S3 and Azure Data Lake / Google Cloud Storage — managed, elastic services billed by usage.

### 2.16 Long-answer frames (8 marks)

#### Q1. What is data science? How do we get value out of big data? Explain the steps of building a big data strategy.

1. Define data science; value chain data → analysis → insight → action → value; draw **Fig 2.1**.
2. Sources of value: integration of diverse data; recommendations, fraud detection, predictive maintenance.
3. Define big data strategy; business-first, not technology-first.
4. Explain steps: objectives, diverse team, buy-in, in-house expertise, try small, share data + policies, culture; draw **Fig 2.2**.
5. Example: grocery app wastage pilot (2.2).
6. Conclusion: strategy is iterative and revised as the business grows.

#### Q2. Explain the five components / five P's of data science with a diagram.

1. Define the five components = 5 P's (Purpose, People, Process, Platforms, Programmability).
2. Draw the 5P wheel **Fig 2.8**.
3. Explain each P with meaning and example (question each P answers).
4. Interdependence of the P's; Product as the output.
5. Table: food-delivery example across the 5 P's.
6. Note: skill-based framing (domain, statistics, programming, ML, communication).
7. Conclusion: all five must be present for successful data science.

#### Q3. Explain the steps in the data science process with a neat diagram.

1. Introduction: process is iterative, 5 steps.
2. Draw **Fig 2.9** (Acquire → Prepare → Analyze → Report → Act, loop back).
3. Acquire: identify and retrieve; four source categories.
4. Prepare: explore (summary stats, plots) + pre-process (cleaning, wrangling).
5. Analyze: select technique, build model, evaluate; list techniques.
6. Report and Act: communicate with visuals; implement and monitor.
7. Example: IPL bowler selection; input/output table.
8. Conclusion: iteration improves results.

#### Q4. What is big data management? Explain data ingestion and data storage.

1. Define big data management; six concerns; data model (structure, operations, constraints); draw **Fig 2.11**.
2. Define ingestion; draw pipeline **Fig 2.12**; batch vs streaming table.
3. Infrastructure questions: sources, size, rate, bad data, too much / too little; error policy example (hospital records).
4. Worked example: smart meter ingestion rate (1111.1 readings/s, 19.2 GB/day).
5. Storage: memory hierarchy **Fig 2.14**; capacity, volatile vs non-volatile, hot vs cold data.
6. Storage choices: RDBMS, NoSQL, HDFS, cloud; warehouse vs lake table.
7. Conclusion: ingestion rate decides storage capacity and design.

#### Q5. Explain data quality and data operations in big data management.

1. Define data quality and its dimensions; why it matters.
2. Dirty data issues (MIDIO) with examples.
3. Cleaning flow **Fig 2.16**; remove, estimate, merge, standardise.
4. Worked example: temperature readings cleaned, mean 36.9.
5. Define data operations; classification tree **Fig 2.18**.
6. Explain selection, projection, join, union, aggregation; selection vs projection table.
7. Worked example: orders by city (totals 700 and 500).
8. Conclusion: clean data + parallel operations give reliable, fast analytics.

#### Q6. Discuss data scalability and security in big data systems.

1. Define scalability; draw **Fig 2.20** scale up vs scale out.
2. Comparison table (cost, limit, failure, software).
3. Partitioning and replication; worked example 1 TB → 8192 blocks, 24,576 copies.
4. Define security; draw security layers **Fig 2.21**.
5. Explain access control, encryption at rest, secure transmission, privacy, auditing.
6. Challenge: scale out spreads data over more nodes, more attack surface; encryption cost.
7. Conclusion: design for growth and protection together.

#### Q7. Describe a real big data management application (energy / gaming) with its architecture.

1. Introduction: course case studies ConEd (energy), Apmetrix (gaming), FlightStats (flights).
2. Draw energy pipeline **Fig 2.23**; map ingestion, storage, quality, operations, scalability, security.
3. Draw gaming pipeline **Fig 2.24**; map the same six concerns.
4. Comparison table energy vs gaming.
5. Brief flight-data example: integration of many sources in near real time.
6. Conclusion: the six management concerns appear in every real system.

#### Q8. A company collects customer information from websites, applications and social media. Design a Big Data Management Plan.

1. State assumptions: sources, data types, about 5 million events/day at 2 KB (10 GB/day, about 11 TB/year with replication 3).
2. Draw Fig 2.26 (sources → ingestion → storage → quality → operations → reports, wrapped by scalability and security).
3. Ingestion: streaming for clicks and app events, batch for orders and social exports, buffer with a message queue.
4. Storage: data lake for raw data, NoSQL for profiles and events, warehouse for reports.
5. Data quality: dedupe across channels, validate, standardise, missing values, outliers, entity resolution.
6. Operations: filter, join, aggregate, top-N, sentiment analysis, 360° customer view.
7. Scalability: scale out, partitioning, replication, auto-scaling on sale days.
8. Security: encryption, Kerberos + role-based access, masking, audit, consent and retention (DPDP Act, 2023). Conclude with the business outcome.

#### Q9. Describe a real-world example where data science is used and explain the advanced techniques involved.

1. Pick recommendation systems (streaming service); define them.
2. Walk through the 5 steps, draw Fig 2.16.
3. Netflix Prize fact (2006–2009, US$1 million, matrix factorisation).
4. Techniques table: collaborative filtering, matrix factorisation, content-based, deep learning, NLP, computer vision, clustering, forecasting, A/B testing, Spark.
5. Numerical: cosine similarity sim(A, B) = 0.979, sim(A, C) = 0.261 ⇒ recommend from B.
6. Other uses: fraud detection, delivery-time prediction, crop disease detection; conclusion.

## Unit III Data Acquisition

Real-time data acquisition: transducers, instrumentation systems, the data acquisition system (DAS) block by block, signal conditioners (DA, IA), ADC, sample and hold, pressure and temperature DAS designs, and the data logger.

### 3.1 Real-time data acquisition

> **Definition: Real-time data acquisition** is collecting sensor data and processing it within a fixed time limit, called the **deadline**, so that the result is available while the physical process is still running.

**Fig 3.1 · One cycle of a real-time acquisition loop: every step must finish before the next tick**

Diagram labels: Timer tick (fixed interval) | Read sensor (take a sample) | Convert with ADC | Process: scale, filter, check limits | Output: display, alarm or control action | Log the sample to memory | Wait for next tick, then repeat

Draw it: oval at top, 5 process boxes in a column with arrows, a shaded box for the output step, oval at the bottom; arrow back up to the top oval for the loop.

| Point | Real-time acquisition | Offline (batch) acquisition |
|---|---|---|
| When the data is used | While the process runs | After the test, or later |
| Deadline | Fixed and must be met | None |
| Response | Can raise an alarm or drive a control output | Analysis only |
| Main design concern | Timing and latency | Storage size and file format |
| Example | ICU patient monitor | Weather readings downloaded next day |

> **Common mistake:** real time does not mean fast. A very fast system that sometimes misses its deadline is not real-time. The test is "on time every time".

> **Quick recall** Real time = result before the deadline; deadline = $1/f_s$; minimum rate $f_s \ge 2 f_{max}$; hard real time = a miss is a failure, soft = a late result is tolerated.

### 3.2 Review of transducers

> **Definition:** A **transducer** is a device that converts one form of energy into another, usually into an electrical signal, so that a physical quantity (the **measurand**) can be measured, recorded or processed.

**Fig 3.2 · Active and passive transducers, with examples**

Diagram labels: Transducers | Active (generates its own output) | Thermocouple | Piezoelectric | Photovoltaic cell | Passive (needs external excitation) | RTD | Thermistor | Strain gauge | LVDT | Potentiometer

Draw it: root box at top, two boxes below it (Active, Passive), then the examples under each as a row of small boxes.

> **Mnemonic All Pupils Study Like Really Hard Daily** = Accuracy, Precision, Sensitivity, Linearity, Resolution, Hysteresis, Drift (static characteristics).

| Measurand | Transducer | Principle | Output | Type |
|---|---|---|---|---|
| Temperature | Thermocouple | Seebeck effect | Small voltage (mV) | Active |
| Temperature | RTD (Pt100) | Resistance rises with temperature, $R_T = R_0(1+\alpha T)$ | Resistance | Passive |
| Temperature | Thermistor (NTC) | Resistance falls steeply as temperature rises | Resistance | Passive |
| Force, pressure, load | Strain gauge (in a load cell) | Resistance changes with strain | Resistance, then voltage in a bridge | Passive |
| Displacement | LVDT | Inductive coupling moves with the core | AC voltage proportional to position | Passive |
| Displacement | Potentiometer | Slider moves along a resistance track | Voltage (divider) | Passive |
| Vibration, shock | Accelerometer (piezoelectric type) | Crystal produces charge under acceleration | Charge, read as voltage | Active |
| Light | Photovoltaic cell | Light creates a voltage | Voltage or current | Active |
| Sound | Microphone | Diaphragm moves with sound pressure | Small voltage | Active (dynamic type); passive (condenser type, needs bias) |
| Current (AC or DC) | Current transducer (shunt type) | Voltage across a precision resistor proportional to current | Voltage | Passive |

> **Common mistake:** do not write the sensor and the transducer as two separate blocks of the chain. In a DAS they are the same first element.

> **Quick recall** Transducer converts the measurand, usually to electrical; active makes its own output, passive needs excitation; static: accuracy, precision, sensitivity, linearity, resolution, hysteresis, drift; dynamic: response time.

### 3.3 Introduction to instrumentation systems

> **Definition:** An **instrumentation system** is an arrangement of functional elements that together sense a physical quantity, convert and condition it, transmit it, and present it in a usable form.

**Fig 3.3 · Functional elements of a temperature instrument, with a Pt100 as the sensor**

Diagram labels: Primary sensing element | Pt100 senses temperature | Variable conversion | bridge: resistance to voltage | Variable manipulation | amplifier and scaling | Data transmission | cable or bus | Data presentation | display, recorder or PC

Draw it: five boxes in a row joined by arrows, each with its name and a small label; shade the last box.

> **Mnemonic Some Cats Make Tasty Pizza** = Sensing, Conversion, Manipulation, Transmission, Presentation (the five elements in order).

| Functional element | Matching DAS block (3.6) |
|---|---|
| Primary sensing | Transducer |
| Variable conversion | Bridge or excitation part of the signal conditioner |
| Variable manipulation | Amplifier, filter and linearisation in the signal conditioner |
| Data transmission | Multiplexer and wiring to the ADC |
| Data presentation | Processor, display and storage |

> **Common mistake:** writing "transducer" for every element. The transducer is only the first (sensing) element. The other four elements are separate jobs, even when they sit in one box.

> **Quick recall** Sense, convert, manipulate, transmit, present. The first element senses, the last element shows.

### 3.4 Types of instrumentation systems

> **Definition:** An **analog instrument** works on a continuous signal and shows its reading on a moving scale or pen; a **digital instrument** works on coded numbers and shows its reading as digits. The class notes use this analog and digital split for data acquisition systems.

**Fig 3.4 · Two ways to classify instrumentation systems**

Diagram labels: Instrumentation systems | By signal | Digital: coded numbers; digital multimeter, digital DAS | By operation | Manual: operator sets range, reads and writes the value | Intelligent: microprocessor with self-check and calibration

Draw it: root box at top, two boxes (By signal, By operation) below, then two or three leaf boxes under each.

| Point | Analog instrument | Digital instrument |
|---|---|---|
| Signal | Continuous voltage or current | Coded numbers |
| Display | Pointer and scale | Digits or a screen |
| Limit on reading | Scale marks, reading error | Number of bits or digits |
| Storage and transfer | Chart or magnetic tape | Files, network, computer |
| Example | Analog voltmeter, paper chart recorder | Digital multimeter, digital DAS |

> **Common mistake:** "automatic" does not mean "intelligent". An automatic instrument follows a fixed sequence. An intelligent instrument also checks itself and corrects its own readings.

> **Quick recall** Analog = continuous signal, pointer; digital = coded numbers, digits; manual = operator does each step; automatic = fixed sequence, no operator per sample; intelligent = microprocessor with self-check and calibration.

### 3.5 Data acquisition system and its use in intelligent instrumentation

> **Definition:** A **data acquisition system** is the set of hardware and software that measures physical phenomena with sensors, converts the signals to digital form, and performs conversion, storage, transmission and processing of the data.

**Fig 3.5 · Digital DAS: the measurement chain from sensor to computer**

Diagram labels: Transducer | measures | Signal conditioner | amplify, filter | Multiplexer | one channel at a time | Sample and hold | holds the level | ADC | analog to digital | Computer | store, show, analyse

Draw it: six boxes in a row with arrows, the last box shaded; write one short label under each box.

**Fig 3.6 · Analog DAS: no converter, the conditioned signal goes to three outputs**

Diagram labels: Transducer | Signal | conditioner | Multiplexer | Visual display | Graphic recorder | Magnetic recorder

Draw it: three boxes in a row, one arrow between each pair, then a branch from the Multiplexer to three boxes stacked on the right.

| Point | Analog DAS | Digital DAS |
|---|---|---|
| Conversion | None; the signal stays analog | ADC converts the signal to numbers |
| Output | Visual display, graphic recorder, magnetic tape | Digital recorder, files on SSD or HDD, network |
| Processing | Limited, by hand or by a separate instrument | By computer, any formula or filter |
| Copies | Lose quality with each copy | Copied without loss |
| Typical example | Paper chart recorder | PC with a DAQ card |

> **Mnemonic Smart Lines Are Dependable, Connected** = Self-calibration, Linearisation, Auto-ranging, Diagnostics, Communication.

> **Common mistake:** an analog DAS is not "a DAS with no sensor". The analog DAS also has a transducer; only the ADC is missing.

> **Quick recall** DAS = sensors, conditioning, multiplexer, ADC, computer; analog DAS has no ADC; intelligent instrument = self-calibration, linearisation, auto-ranging, diagnostics, communication.

### 3.6 Blocks of a DAS in detail

> **Definition:** The **blocks of a DAS** are the stages that carry a physical signal from the transducer to digital storage or display. Each stage amplifies, selects, holds, converts, stores or shows the signal in one defined way.

**Fig 3.7 · Stage 1: transducer and signal conditioner**

Diagram labels: Physical quantity | temperature, force | mV or mA, small | Transducer | converts to electrical | noisy, weak | Signal conditioner | clean, scaled voltage

Draw it: three boxes in a row with two labelled arrows between them; shade the conditioner box.

**Fig 3.8 · Stage 2: channel select, hold and convert**

Diagram labels: Multiplexer | one channel | one at a time | Sample and hold | freezes the level | held voltage | ADC | n-bit code | digital word | Digital code

Draw it: four boxes in a row with three labelled arrows; shade the last box.

> **ADC resolution:** the smallest voltage step, one LSB, is $\text{LSB} = \frac{V_{FS}}{2^{n}}$, where $V_{FS}$ is the full-scale input range and $n$ the number of bits. A rounding converter has a quantization error of $\pm \frac{1}{2}\,\text{LSB}$. A truncating converter has an error between 0 and 1 LSB.

**Fig 3.9 · Stage 4: processor feeds storage and display; DAC drives an actuator for control**

Diagram labels: Processor | (MCU or PC) | From ADC | Storage | SSD / HDD | Display | or recorder | DAC | digital to analog | Actuator | valve, motor

Draw it: a central box (Processor) with an input arrow from the left; three arrows from its right side to Storage, Display and DAC stacked on the right; an arrow from DAC to a last box, Actuator.

> **Mnemonic Tom Can Make Some Awesome Pictures Stored Digitally** = Transducer, Conditioner, Multiplexer, Sample-hold, ADC, Processor, Storage, Display (the measurement chain in order; the DAC is the return path for control).

> **Common mistake:** the multiplexer is not a converter, and sampling rate is not resolution. The ADC converts. The sampling rate sets how often; the number of bits sets how finely each value is measured.

> **Quick recall** Transducer, conditioner (amplify, filter, isolate, linearise), multiplexer (select one), sample and hold (freeze), ADC (code), processor, storage and display; DAC goes back to analog for control. LSB = $V_{FS}/2^n$.

### 3.7 Signal conditioners: differential and instrumentation amplifiers

> **Definition: Signal conditioning** is the set of circuits that take the raw output of a transducer and **amplify, filter, linearise, isolate and excite** it, so that it becomes a clean voltage in the range the ADC can digitise.

**Fig 3.10 · Signal conditioning chain between sensor and ADC**

Diagram labels: Sensor | mV, noisy | Amplify | small to volts | Filter | remove noise | Linearise and isolate | clean signal | ADC | volts to number

Draw it: five boxes in one row with arrows; shade the ADC box at the end.

**Fig 3.11 · The four basic filter types**

Diagram labels: Signal filters | Low-pass: passes below cut-off fc, rolls off above | High-pass: passes above fc, blocks below | Band-pass: passes one band between two cut-offs | Band-reject (notch): blocks one band between two cut-offs

Draw it: root box "Signal filters", four leaf boxes below it, one per type.

> **Output:** $V_o = \frac{R_2}{R_1}\,(V_2 - V_1)$ with R1 = R3 and R2 = R4.

**Fig 3.12 · Differential amplifier: one op-amp, four matched resistors, output (R2/R1)(V2 - V1)**

Diagram labels: R1 | V1 | - | + | Vo | R2 | R3 | V2 | R4 | Matched pairs: R1 = R3, R2 = R4

Draw it: op-amp triangle; V1 to the minus input through R1; V2 to the plus input through R3; feedback R2 from output to minus input; R4 from plus input to ground; write R1 = R3 and R2 = R4.

> **Output:** $V_o = \left(1 + \frac{2R_1}{R_g}\right)\frac{R_3}{R_2}\,(V_2 - V_1)$

**Fig 3.13 · Three-op-amp instrumentation amplifier: stage 1 sets the gain with Rg, stage 2 is a difference amplifier**

Diagram labels: + | - | V1 | V2 | Rg | R1 | R2 | R3 | Vo | Stage 1: 1 + 2R1/Rg | Stage 2: R3/R2

Draw it: two input triangles with Rg joining their minus inputs, a third triangle on the right; R2 inputs and R3 feedback in stage 2; label stage 1 and stage 2.

| Point | Differential amplifier | Instrumentation amplifier |
|---|---|---|
| Op-amps | 1 | 3 |
| Input impedance | Low (input resistors load the source) | High (inputs go to the plus pins) |
| Gain set by | R2/R1, matched pairs must change together | One resistor Rg |
| CMRR | Depends on resistor matching | High |
| Typical use | Differential signal from a low-impedance source | Weak sensor signals: bridge, thermocouple |

> **Mnemonic** DA = 1 op-amp, 4 matched resistors. IA = 3 op-amps, 1 gain resistor (Rg). "One for DA, three for IA."

> **Common mistake:** writing the DA output as V1 - V2, or taking the gain as R3/R1. The output is (R2/R1)(V2 - V1): gain is R2 over R1 and the difference is V2 minus V1.

> **Quick recall** Conditioning = amplify, filter, linearise, isolate, excite. DA: one op-amp, four matched resistors, low input impedance. IA: three op-amps, high input impedance, gain set by Rg.

### 3.8 Signal converters: ADC

> **Definition:** An **analog-to-digital converter (ADC)** takes a continuous voltage, **samples** it at regular instants, **quantizes** each sample to the nearest of 2^n levels, and **encodes** the level as an n-bit binary code.

**Fig 3.14 · Sampling and quantization: a 3-bit ADC (8 levels) on a 0 to 5 V sine; each step is one LSB = 0.625 V**

Diagram labels: 5 V | 0 V | time | dashed: analog input solid: 3-bit output | LSB = 0.625 V

Draw it: axes first; dashed sine curve from 2.5 V centre to 0.1 V and 4.9 V peaks; then the solid staircase, flat across each sample, jumping to the nearest level.

**Fig 3.15 · Flash ADC: all comparators work in parallel, then an encoder gives the binary code**

Diagram labels: Analog input Vin | Resistor ladder gives 2^n - 1 reference levels | 2^n - 1 comparators compare all at once | Priority encoder | n-bit binary output

Draw it: input at top, reference ladder and comparator bank as one box, encoder box, binary output at bottom.

**Fig 3.16 · Successive approximation ADC: the DAC output is compared with Vin, one bit at a time**

Diagram labels: Vin | comparator | + | - | SAR logic | SAR register | DAC | n-bit output code

Draw it: comparator triangle at top left; DAC box bottom left; SAR register and SAR logic on the right; arrows: comparator to logic, logic to register, register to DAC, DAC back to comparator.

| Step | Code tried | Trial voltage | Trial at most Vin? | Bit kept |
|---|---|---|---|---|
| 1 | 1000 | 2.5000 V | yes | 1 |
| 2 | 1100 | 3.7500 V | no | 0 |
| 3 | 1010 | 3.1250 V | yes | 1 |
| 4 | 1011 | 3.4375 V | no | 0 |

> **Result:** $V_{in} = V_{ref}\,\frac{t_2}{t_1}$

**Fig 3.17 · Dual-slope ADC: the integrator output rises for the fixed time t1, then falls until it reaches zero after t2**

Diagram labels: output | phase 1: input, time t1 = 1000 counts | phase 2: reference, t2 = 360 | peak

Draw it: time axis; one rising ramp to a peak; then a falling ramp to zero; mark t1 under the first ramp and t2 under the second.

**Fig 3.18 · Counter ADC: increase and compare repeat until the DAC output reaches Vin**

Diagram labels: Start | Reset counter to 0 | Increase counter by 1 (repeat the compare) | DAC output at least Vin? | Stop: count = digital output

Draw it: oval Start, four process or decision boxes top to bottom, oval Stop; draw a loop arrow from the decision "No" back to the increase box.

| Type | Method | Clock cycles per conversion | Speed | Hardware | Typical use |
|---|---|---|---|---|---|
| Flash | All comparators at once | About 1 | Fastest | 2^n - 1 comparators | Very high-speed sampling |
| SAR | Binary search with a DAC | n | Medium to fast | One comparator, DAC, register | General data acquisition |
| Dual-slope | Integrate, then de-integrate | Two phases, count depends on input | Slow | Integrator, counter | Digital multimeters, noisy places |
| Counter (ramp) | Count until DAC matches Vin | Up to 2^n - 1 | Slow | Counter, DAC, comparator | Simple low-cost systems |

> **Mnemonic F-S-D-C**: Flash (all at once, 2^n - 1 comparators), SAR (Steps: n trials), Dual slope (two slopes), Counter (Count up to 2^n - 1).

> **Common mistake:** the class notes say the multiplexer "acts as a parallel to serial converter". That wording is loose. A multiplexer is a many-to-one selector: it selects one channel at a time and does not convert analog to digital. Write it as: many inputs, one output, one selected at a time.

> **Quick recall** Levels = 2^n; LSB = V_FS / 2^n; error at most ±½ LSB; fs ≥ 2 f_max. SAR takes n steps; flash uses 2^n - 1 comparators; counter takes up to 2^n - 1 cycles.

### 3.9 Sample and hold

> **Definition:** A **sample-and-hold (S/H)** circuit **samples** the analog input (switch closed, the hold capacitor follows the input), then **holds** the captured voltage (switch open) while the ADC converts.

**Fig 3.19 · Sample-and-hold: input buffer, switch, hold capacitor, output buffer. Switch closed = sample; switch open = hold**

Diagram labels: Vin | buffer | switch | sample / hold | C (hold) | Vout

Draw it: Vin into a buffer triangle, then a switch box, a node with a capacitor (two plates) to ground, then a second buffer triangle and Vout. Label the switch "sample / hold".

**Fig 3.20 · S/H output follows the input while sampling and stays flat while holding**

Diagram labels: 5 V | 0 V | time | dashed: input solid: S/H output (droop exaggerated)

Draw it: dashed sine; the solid line follows the sine in a short track part at each sample instant, then runs flat (a hold step) until the next sample.

| Point | Without S/H | With S/H |
|---|---|---|
| Input during conversion | Keeps changing | Held constant |
| Error for a fast sine | Large, input moves during conversion | Only droop and hold step |
| Extra parts | None | Switch, hold capacitor, two buffers |
| Output during conversion | Follows input | Flat |

> **Mnemonic A-A-D-P-F**: Acquisition, Aperture, Droop, Pedestal (hold step), Feedthrough.

> **Common mistake:** droop and hold step are different. Droop is a slow fall during the hold, caused by leakage. The hold step is an instant jump when the switch opens.

> **Quick recall** Track (sample), then hold, then convert. Droop = I_leak / C. Keep the droop during conversion below ½ LSB.

### 3.10 Designing a pressure measurement system using DAS

> **Definition:** A **pressure measurement DAS** uses a pressure sensor to turn pressure into a small voltage, conditions that voltage (bridge, instrumentation amplifier, filter), digitises it (sample-and-hold and ADC), and lets a processor convert the code to pressure, then display and log it.

**Fig 3.21 · Full bridge: G1 and G3 on one diagonal, G2 and G4 on the other; Vo = Vex × GF × strain**

Diagram labels: G1 | G2 | G3 | G4 | Vo+ | Vo- | +Vex | 0 V

Draw it: a diamond with corners top (+Vex), right (Vo+), bottom (0 V), left (Vo-); put one resistor box on each side; label G1 top-right, G2 bottom-right, G3 bottom-left, G4 top-left.

**Fig 3.22 · Pressure DAS: sensor, conditioning, digitising, processing**

Diagram labels: Pressure | Diaphragm with strain gauges (strain, change in R) | Full bridge: mV output, Vex = 5 V | Instrumentation amplifier: gain 250 | Low-pass filter (anti-alias) | Sample-and-hold and 12-bit ADC | Processor: code to bar, display, log

Draw it: pressure input oval, seven boxes top to bottom with arrows; shade the processor box.

| Pressure | Bridge output | Amplifier output | ADC code | Code back to bar (code × 10 / 4096) |
|---|---|---|---|---|
| 3 bar | 6 mV | 1.500 V | 1229 | 3.000 bar |
| 5 bar | 10 mV | 2.500 V | 2048 | 5.000 bar |
| 8 bar | 16 mV | 4.000 V | 3277 | 8.000 bar |

> **Common mistake:** a 12-bit ADC has codes 0 to 4095, so 10 bar (code 4096) is outside the converter. Treat the top of the range as code 4095, or scale the range to 9.99 bar.

> **Quick recall** Strain gauges on a diaphragm, full bridge (20 mV at full scale), instrumentation amplifier (gain 250, 5 V), low-pass filter, S/H and 12-bit ADC, processor: bar = code × 10 / 4096.

### 3.11 Designing a temperature measurement system using DAS

> **Definition:** A temperature DAS converts temperature into an electrical signal with a sensor, conditions it (bridge, amplifier, cold-junction compensation or linearisation, filter), digitises it with a sample-and-hold and ADC, and lets a processor convert the code to °C for display and logging.

| Sensor | Electrical output | Linearity | Conditioning needed | Typical use |
|---|---|---|---|---|
| Thermocouple | Voltage, about 41 µV/°C for type K near room temperature | Non-linear | Amplifier, cold-junction compensation, linearisation | Wide temperature range, furnaces, engines |
| RTD (Pt100) | Resistance: 100 Ω at 0 °C, α = 0.00385 /°C | Close to linear over a moderate range | Bridge or current excitation, IA, lead compensation | Accurate lab and process measurement |
| Thermistor (NTC) | Resistance, falls sharply as temperature rises | Strongly non-linear | Bridge, linearisation | Narrow to moderate range, high sensitivity |
| LM35 | Voltage, 10 mV per °C | Linear | Amplifier or direct to ADC, no cold junction | Simple low-cost monitoring, limited range |

> **Mnemonic T-R-T-L**: Thermocouple (microvolts, needs cold junction), RTD (ohms, linear-ish), Thermistor (ohms, steep, non-linear), LM35 (10 mV per °C).

**Fig 3.23 · Temperature DAS chain: sensor, conditioning, digitising, processing**

Diagram labels: Temperature | Sensor (TC, RTD, thermistor or LM35) | Bridge (RTD) or cold-junction sensor (TC) | Instrumentation amplifier | Linearise (table or formula), filter | ADC (10 or 12 bit) | Processor: counts to °C, display, log

Draw it: temperature oval, six boxes top to bottom with arrows; the TC branch goes through a cold-junction sensor box.

> **Common mistake:** reading the LM35 output as a temperature. The output is a voltage (10 mV per °C). The processor must scale it to °C; the ADC only gives counts.

> **Quick recall** TC: microvolts plus cold-junction compensation. RTD: R = R0(1 + αT), Pt100 gives 138.5 Ω at 100 °C. LM35: 10 mV per °C. Always convert counts to °C in the processor.

### 3.12 Data logger

> **Definition:** A **data logger** is a stand-alone, usually battery-powered data acquisition device. It measures one or more sensor channels at set intervals, time-stamps each reading and stores it in internal memory for later download and analysis.

**Fig 3.24 · Data logger blocks: the data path (top row) and the support blocks (below)**

Diagram labels: Sensors | channels | Signal conditioning | amplify, filter | MUX + ADC | one channel at a time | Microprocessor | time stamp, record | Memory | internal store | Real-time clock | gives the time stamp for each record | Battery and power | runs the logger without mains | Communication | USB, serial or network download | Display (optional) | shows the latest reading

Draw it: five boxes in a row with arrows (sensors to memory); below it four cards, each joined to the microprocessor box above.

**Fig 3.25 · Working cycle of a data logger, repeated at each sampling interval**

Diagram labels: Clock signal at each sampling interval | Multiplexer selects channel 1; conditioning; ADC converts | Repeat for each channel in turn | Microprocessor adds time stamp and channel number | Record written to memory | Sleep until next interval, then repeat

Draw it: oval at the top, five process boxes, oval at the bottom; write "repeat" beside the arrow back to the top.

| Point | DAS (computer-based) | Data logger |
|---|---|---|
| Operation | Usually connected to a computer | Stand-alone, runs without a PC |
| Display and analysis | Real-time display and analysis on the PC | Little or no real-time display; analysis after download |
| Storage | Hard disk or large storage on the PC | Internal memory, limited in size |
| Power | Mains, with the computer | Battery, portable |
| Processing | Full PC software | Small microprocessor with basic functions |
| Typical use | Lab tests and process monitoring with an operator | Long-term or remote monitoring |

> **Mnemonic C-I-S-B-D**: Channels, Interval, Storage, Battery, Download.

> **Common mistake:** a data logger is not just a memory card. It has its own sensor inputs, conditioning, ADC and clock, so it digitises the signal itself.

> **Quick recall** Logger = sensors, conditioning, MUX, ADC, microprocessor, memory, real-time clock, battery, communication. It records on a timer; a DAS is usually tied to a PC for real-time work.

### 3.13 Short answers (1.5 marks)

- **1. What is real-time data acquisition?**: Collecting and processing sensor data within a fixed deadline, so the result is available while the process is still running. Hard real time: a missed deadline is a failure. Soft real time: a late result is tolerated.

- **2. Define data sampling rate.**: The number of samples the ADC takes per second, written $f_s$ (in S/s or Hz). It must satisfy $f_s \ge 2 f_{max}$. It is not the resolution, which is the number of bits.

- **3. What is a transducer?**: A device that converts one form of energy into another, usually an electrical signal, so that a measurand such as temperature or force can be measured.

- **4. Active and passive transducers, with one example each.**: Active: generates its own output with no external supply (thermocouple, Seebeck emf). Passive: needs an external excitation and its property changes (RTD, resistance rises with temperature).

- **5. Name the static characteristics of a transducer.**: Accuracy, precision, sensitivity, linearity, resolution, hysteresis and drift. Range (span) is also a static term.

- **6. Differentiate accuracy and precision.**: Accuracy: closeness of the reading to the true value. Precision: closeness of repeated readings to each other. A precise instrument can be consistently wrong.

- **7. Name the five functional elements of an instrumentation system.**: Primary sensing element, variable conversion element, variable manipulation element, data transmission element, data presentation element.

- **8. What is a data acquisition system (DAS)?**: Hardware and software that measure physical phenomena with sensors, convert the signals to digital form, and store, display and analyse the data.

- **9. Differentiate single-channel and multi-channel DAS.**: Single-channel: one sensor, one conditioning path, one converter path; measures one quantity. Multi-channel: many sensors share an ADC through a multiplexer, or each has its own conditioner.

- **10. Differentiate analog and digital DAS.**: Analog DAS has no ADC; the conditioned signal goes to a display and recorders. Digital DAS converts with an ADC and stores, processes and transmits digital data.

- **11. What makes an instrument intelligent?**: A microprocessor that gives self-calibration, linearisation, auto-ranging, diagnostics and communication.

- **12. Role of the multiplexer in a DAS.**: It selects one of many channel inputs at a time and passes it on along one path, so one ADC can serve many channels. It switches only; it does not convert.

- **13. Define signal conditioning and list its tasks.**: Preparing the sensor output for digitising: amplification, filtering (low-pass, high-pass, band-pass, band-reject), isolation, linearisation and excitation.

- **14. Write the ADC resolution formula.**: LSB $= V_{FS} / 2^{n}$, where $V_{FS}$ is the full-scale range and $n$ the number of bits. Quantization error is $\pm \frac{1}{2}$ LSB for a rounding converter.

- **15. Define signal conditioning.**: Circuits between the transducer and the ADC that amplify, filter, linearise, isolate and excite the sensor signal so that it is a clean voltage the ADC can digitise.

- **16. List the four basic types of signal filter.**: Low-pass (passes below the cut-off, rolls off above), high-pass (passes above the cut-off), band-pass (passes one band between two cut-offs) and band-reject or notch (blocks one band between two cut-offs).

- **17. Differentiate between a differential amplifier and an instrumentation amplifier.**: The differential amplifier uses one op-amp and four matched resistors, with low input impedance. The instrumentation amplifier uses three op-amps, has high input impedance, and its gain is set by one resistor Rg.

- **18. Give the output of a differential amplifier.**: $V_o = \frac{R_2}{R_1}(V_2 - V_1)$ with R1 = R3 and R2 = R4. The output depends on the difference of the two inputs.

- **19. Give the gain of a three-op-amp instrumentation amplifier.**: $V_o = \left(1 + \frac{2R_1}{R_g}\right)\frac{R_3}{R_2}(V_2 - V_1)$. Changing Rg alone changes the gain.

- **20. What is CMRR and how is it given in decibels?**: Common-mode rejection ratio, the ratio of differential gain to common-mode gain, $\frac{A_d}{A_c}$. In decibels it is $20\log_{10}\frac{A_d}{A_c}$ dB; a larger value is better.

- **21. Define the resolution of an ADC in terms of the LSB.**: Resolution is the step size, LSB = V_FS / 2^n, where V_FS is the full-scale range and n the number of bits. An n-bit ADC has 2^n levels.

- **22. State the sampling theorem.**: The sampling rate must be at least twice the highest signal frequency: fs ≥ 2 f_max. Below this, aliasing creates a false lower-frequency signal in the samples.

- **23. Define sampling rate.**: The number of samples taken per second (Hz). The sampling interval is its reciprocal; for a 1 kHz tone sampled at 10 kHz, one sample is taken every 100 µs.

- **24. Explain the role of the multiplexer in a data acquisition system.**: It connects one of many analog inputs to the shared sample-and-hold and ADC at a time. One converter can then serve many channels, which reduces cost; each channel is sampled in turn.

- **25. What is a sample-and-hold and why is it needed?**: A circuit that samples the input and holds it constant on a capacitor while the ADC converts. Without it, a changing input would change during the conversion and cause an error.

- **26. Name the four types of ADC.**: Flash (all comparators at once, 2^n - 1 comparators), successive approximation (n trial steps with a DAC), dual-slope (integrate then de-integrate) and counter or ramp (count until the DAC matches the input).

- **27. Define a data logger.**: A stand-alone, usually battery-powered device that measures sensor channels at set intervals, time-stamps each reading and stores it in internal memory for later download.

- **28. Differentiate between a DAS and a data logger.**: A DAS is usually connected to a computer for real-time display and analysis. A data logger runs alone on battery, records on a timer into internal memory, and is downloaded later.

### 3.14 Long-answer frames (15 marks)

#### Q1. Explain the components of a data acquisition system with a suitable diagram. How are DAS different from data loggers?

1. Definition: a DAS measures physical phenomena with sensors, converts them to digital form, and stores, displays and analyses the data.
2. Transducer (sensor): converts the physical quantity (temperature, strain, displacement) into an electrical signal.
3. Signal conditioner: amplifies the weak signal, filters noise, isolates and linearises it, so it is ready to digitise.
4. Multiplexer: selects one channel at a time from many inputs, so one converter can serve several sensors.
5. Sample and hold, then ADC: the held voltage is converted into an n-bit code; sampling rate sets how often.
6. Computer with DAQ software: stores the codes, scales them into engineering units, and shows waveforms.
7. Draw Fig 3.5 (the digital DAS chain: transducer, conditioner, multiplexer, ADC, computer), with one label per box.
8. Example: 8 channels, each 1 000 samples per second and 12 bits, give 96 kbit/s, or 43.2 MB per hour.
9. Data logger: a stand-alone DAS with its own sensor inputs, memory and battery, that records readings over time with little or no computer attached.
10. Difference in brief: a DAS is usually a computer-based system for live display and analysis; a logger is a self-contained recorder for long unattended runs (full comparison in 3.12).
11. Conclusion: the chain is sensor, conditioning, multiplexing, conversion, then storage and analysis.
12. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-10 and the logger difference.

#### Q2. Differentiate between analog and digital data acquisition systems, with block diagrams.

1. Analog DAS: the signal stays continuous; there is no analog-to-digital converter.
2. Analog DAS blocks: transducer, signal conditioner, multiplexer, then visual display, graphic recorder and magnetic recorder.
3. Draw Fig 3.6 (analog DAS: multiplexer feeding three outputs).
4. Digital DAS: the signal is converted to numbers and kept as digital data.
5. Digital DAS blocks: transducer, signal conditioner, multiplexer, signal converter, A/D converter, display device, digital recorder, with a programmer that controls the multiplexer and the converters. The notes' diagram shows the signal converter block; the notes give no definition for it, so it is named here and not described.
6. Draw Fig 3.5 (digital DAS chain).
7. Operations of a digital DAS: acquisition of analog signals, conversion into digital data, processing of digital data.
8. Table: conversion (none or ADC), output (display and tape or files), processing (limited or by computer), copies (degrade or lossless).
9. Example: a paper chart recorder fed from a bridge amplifier is analog; a PC with a DAQ card is digital.
10. Conclusion: analog for simple display and recording; digital when the data must be stored, processed or transmitted.
11. If asked as 7.5 + 7.5: (a) = points 1-4 and the Fig 3.6 diagram, (b) = points 5-10.

#### Q3. Explain the functional elements of an instrumentation system with a suitable example.

1. Definition: an arrangement of elements that senses, converts, conditions, transmits and presents a physical quantity.
2. Primary sensing element: the first element, in contact with the measurand (here a Pt100 RTD).
3. Variable conversion element: turns the sensed change into a convenient form (a bridge turns resistance change into voltage).
4. Variable manipulation element: amplifies, filters, scales or linearises the signal.
5. Data transmission element: carries the signal by cable or bus.
6. Data presentation element: displays or records the result.
7. Draw Fig 3.3 (five boxes in a row, each named).
8. Example: at 100 °C, $R = 100 \times (1 + 0.00385 \times 100) = 138.5\ \Omega$; the bridge, amplifier, cable and display then give the reading 100 °C.
9. Mapping: the transducer is the sensing element; conditioning covers conversion and manipulation; processor, display and storage cover presentation.
10. Conclusion: the sensor only senses; the other four elements make the reading usable.
11. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-10.

#### Q4. Explain real-time data acquisition and its requirements.

1. Definition: collecting and processing sensor data within a fixed deadline, so the result is available during the process.
2. Hard real time: a missed deadline is a failure (for example, a ventilator alarm). Soft real time: a late result is tolerated (for example, a live chart).
3. Draw Fig 3.1 (the acquisition loop: tick, read, convert, process, output, log, wait).
4. Sampling rate: must satisfy $f_s \ge 2 f_{max}$ (sampling theorem).
5. Example: a signal with 2 kHz maximum needs at least 4 kS/s; 10 kS/s is chosen, so the sample period is $\frac{1}{10\,000} = 100\ \mu\text{s}$.
6. Latency: the delay from event to output must be small enough for the use.
7. Steady timing: the gap between samples must not vary, or frequencies come out wrong.
8. Buffering: samples wait in memory while the processor is busy.
9. Examples: a patient monitor, an industrial furnace loop, a weather station that displays live and logs data.
10. Real-time vs offline table: deadline, use of data, response, design concern.
11. Conclusion: real time means on time every time; a fast system that misses deadlines is not real time.
12. If asked as 7.5 + 7.5: (a) = points 1-6, (b) = points 7-11.

#### Q5. Classify transducers with examples. Differentiate active and passive transducers.

1. Definition: a transducer converts one form of energy into another, usually electrical.
2. Draw Fig 3.2 (root Transducers, branches Active and Passive, examples under each).
3. Active transducers generate their own output with no external supply: thermocouple (Seebeck emf), piezoelectric element (charge), photovoltaic cell (voltage from light).
4. Passive transducers change an electrical property and need excitation: RTD, thermistor, strain gauge, LVDT (AC excitation), potentiometer.
5. Other classifications: analog or digital output; primary or secondary element; by measurand.
6. Static characteristics: accuracy, precision, sensitivity, linearity, resolution, hysteresis, drift.
7. Dynamic characteristic: response time.
8. Table: active versus passive, with principle and example for each.
9. Example: sensitivity 1.0 V over 100 °C is 10 mV/°C (illustrative numbers).
10. Selection: range, accuracy, response time, environment, output form, cost.
11. Conclusion: the transducer choice fixes the signal conditioning that follows.
12. If asked as 7.5 + 7.5: (a) = points 1-5 and the diagram, (b) = points 6-11.

#### Q6. Explain the blocks of a DAS in detail, with the ADC resolution for a 10-bit converter on 0 to 5 V.

1. Transducer: converts the measurand to a small electrical signal.
2. Signal conditioner: amplification, filtering (four basic filters), isolation, linearisation, excitation.
3. Draw Fig 3.7 (transducer and conditioner, with labels for the signal at each step).
4. Multiplexer: selects one channel at a time; it does not convert.
5. Sample and hold: freezes the level during conversion.
6. ADC: $\text{LSB} = \frac{V_{FS}}{2^{n}} = \frac{5}{1024} = 4.883\ \text{mV}$; rounding error $\pm 2.441\ \text{mV}$.
7. Draw Fig 3.8 (multiplexer, sample and hold, ADC, digital code).
8. Sampling example: 100 kS/s shared by 8 channels gives 12.5 kS/s per channel, one sample every 80 µs.
9. Processor, storage and display: scaling and analysis; SSD or HDD; Y/T waveforms, bar graphs, FFT.
10. DAC: returns a digital control value to an analog output for a valve or motor; draw Fig 3.9 with it.
11. Conclusion: each block changes the signal in one defined way.
12. If asked as 7.5 + 7.5: (a) = points 1-6 with Fig 3.7 and 3.8, (b) = points 7-11 with Fig 3.9.

#### Q7. Write a short note on signal conditioning.

1. Definition: signal conditioning prepares the output of an analog sensor so that it can be sampled digitally.
2. Why needed: sensor outputs are weak, noisy and non-linear; the converter needs a clean signal at a nominal level.
3. Draw Fig 3.7 (transducer then conditioner, labelled signal steps).
4. Amplification: raises a few millivolts to a nominal range such as 0 to 5 V.
5. Filtering: noise comes from electromagnetic fields and voltage potentials; the four filters are low-pass, high-pass, band-pass and band-reject.
6. Isolation: separates the sensor circuit electrically, for safety and to break ground loops.
7. Linearisation: corrects non-linear sensors such as thermocouples.
8. Excitation: supplies a bridge or RTD.
9. Each sensor type needs its own conditioner, designed to match it.
10. Effect on the digital result: a clean, scaled signal gives a correct code.
11. Conclusion: conditioning is the bridge between the sensor and the ADC.
12. If asked as 7.5 + 7.5: (a) = points 1-4 and Fig 3.7, (b) = points 5-10.

#### Q8. Write short notes on signal conditioning. (Past paper May 2025, Q7(c))

1. Define: circuits between the transducer and the ADC that amplify, filter, linearise, isolate and excite the signal.
2. Why needed: sensor output is a few mV, noisy and often non-linear; the ADC needs volts inside its range.
3. Draw Fig 3.10 (sensor, amplify, filter, linearise and isolate, ADC) as five boxes with arrows.
4. Amplification: raises the signal to a usable level, for example 20 mV to 5 V with a gain of 250.
5. Filtering: removes electrical noise; mains hum at 50 Hz is the usual case in India.
6. Draw Fig 3.11 (the tree of the four filter types): low-pass, high-pass, band-pass, band-reject; cut-off is the 70.7 percent point.
7. Linearisation: corrects the non-linear output of a thermocouple or thermistor.
8. Isolation: separates the sensor from the computer; protects it and breaks ground loops.
9. Excitation and scaling: a stable supply for passive sensors (bridge, RTD) and scaling to the ADC input range.
10. Amplifier circuits: differential amplifier (one op-amp, gain R2/R1) and instrumentation amplifier (three op-amps, gain set by Rg); see the next frame.
11. Conclusion: the conditioner makes the sensor signal clean, scaled and linear so that the ADC can digitise it.
12. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.10 and Fig 3.11, (b) = points 6-10 and the conclusion.

#### Q9. Differentiate between a differential amplifier and an instrumentation amplifier. Derive the output of each.

1. Define the differential amplifier: its output is proportional to the difference V2 minus V1, and it rejects a voltage common to both inputs.
2. Draw Fig 3.12: one op-amp, inputs through R1 and R3, feedback R2, R4 to ground, with R1 = R3 and R2 = R4.
3. Apply the ideal op-amp rules (no current into the inputs, the two inputs at the same voltage) to get Vo = (R2/R1)(V2 - V1).
4. Define CMRR = Ad/Ac; in decibels 20 log10(Ad/Ac). Example: Ad = 10 (the gain R2/R1), Ac = 0.01 gives CMRR 1000, which is 60 dB.
5. Limitations of the differential amplifier: low input impedance (the resistors load the sensor), and gain depends on matched resistors.
6. Define the instrumentation amplifier: three op-amps, high input impedance, high CMRR.
7. Draw Fig 3.13: two input stages joined by Rg, followed by a difference stage A3.
8. State the IA gain: Vo = (1 + 2R1/Rg)(R3/R2)(V2 - V1). Rg alone changes the gain.
9. Worked example: Rg = 1 kΩ, R1 = 12 kΩ, R2 = 10 kΩ, R3 = 100 kΩ gives 25 × 10 = 250; a 20 mV input gives 5.0 V.
10. Table: op-amps (1 or 3), input impedance (low or high), gain set by (R2/R1 or Rg), CMRR, typical use (low-impedance differential signal or bridge and thermocouple).
11. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.12, (b) = points 6-11 with Fig 3.13 and the table.

#### Q10. Explain sampling, quantization and encoding in an ADC. A 10-bit ADC works on 0 to 5 V; find its LSB and the error for an input of 3.3 V.

1. Define the ADC: converts a continuous voltage into an n-bit binary number.
2. Sampling: read the input at intervals 1/fs; fs in samples per second.
3. Sampling theorem: fs at least 2 fmax; below this aliasing occurs.
4. Quantization: round each sample to the nearest of 2^n levels; error at most ±½ LSB.
5. Draw Fig 3.14: dashed sine and the solid staircase on the same axes, with the LSB marked.
6. Encoding: write the level number in n-bit binary.
7. Resolution: 10 bits give 1024 levels; LSB = 5 V / 1024 = 4.8828 mV; maximum error ±2.44 mV.
8. Input 3.3 V: code = round(675.84) = 676 = 1010100100; quantized voltage 3.3008 V; error -0.78 mV.
9. Multiplexed ADC: one ADC serves N channels, so each channel gets R/N samples per second.
10. Conclusion: the ADC resolution sets the smallest voltage it can distinguish.
11. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.14, (b) = points 6-10 with the worked numbers.

#### Q11. Explain the working of flash, successive approximation, dual-slope and counter ADCs with diagrams. Compare them.

1. Common idea: each converter turns the input into a binary code; they differ in how many steps and how long they take.
2. Flash: all 2^n - 1 comparators work at once, then a priority encoder gives the code. Draw Fig 3.15. Fastest; 3-bit needs 7 comparators, 8-bit needs 255.
3. Successive approximation: a binary search, one bit at a time from the MSB, DAC output compared with Vin. Draw Fig 3.16 (comparator, SAR logic, SAR register, DAC).
4. SAR example: 4-bit, Vfs = 5 V, Vin = 3.3 V: trials 2.5 (keep 1), 3.75 (clear), 3.125 (keep), 3.4375 (clear); code 1010 = 3.125 V in four clock cycles.
5. Dual-slope: integrate Vin for fixed t1, then integrate the reference until zero; Vin = Vref t2/t1. Draw Fig 3.17 (rise then fall of the integrator output).
6. Dual-slope example: Vref = 2.5 V, t1 = 1000 counts, t2 = 360 counts gives Vin = 0.9 V. Integration averages noise: if t1 is a whole number of 20 ms periods, mains hum at 50 Hz is rejected.
7. Counter (ramp): counter increases until the DAC output reaches Vin. Draw Fig 3.18 (start, reset, increase, compare, stop).
8. Counter example: 8-bit, Vfs = 5 V, Vin = 3.3 V stops at count 169 (DAC 3.3008 V); worst case 255 clock cycles.
9. Comparison table: method, clock cycles, speed, hardware and typical use for the four types.
10. Conclusion: flash is fastest and costliest; SAR is the common middle ground; dual-slope is slow and noise-tolerant; counter is simple and slow.
11. If asked as 7.5 + 7.5: (a) = flash and SAR with Fig 3.15 and Fig 3.16, (b) = dual-slope and counter with Fig 3.17 and Fig 3.18 and the table.

#### Q12. What is a sample-and-hold circuit? Explain with a diagram, the terms used, and a droop calculation.

1. Define: a circuit that samples the analog input and holds it constant on a capacitor while the ADC converts.
2. Why: the input moves during conversion. A 1 kHz, 5 V peak sine has a maximum slope of 31,416 V/s; in 12 µs it changes by 0.377 V (about 309 LSB of a 12-bit, 5 V ADC).
3. Draw Fig 3.19: input buffer, switch, hold capacitor to ground, output buffer; label sample and hold.
4. Modes: sample (switch closed, capacitor follows input); hold (switch open, capacitor keeps its voltage).
5. Draw Fig 3.20: dashed input, solid output that follows during the track part and stays flat during hold.
6. Terms: acquisition time (charge to within ½ LSB), aperture time (delay before the switch opens, jitter), droop rate (dV/dt = I_leak/C), hold step (pedestal), feedthrough.
7. Droop example: C = 0.1 µF, I_leak = 2 nA gives 20 mV/s; 0.2 mV in 10 ms, below ½ LSB (0.6104 mV).
8. Longest hold within ½ LSB: 0.6104 mV × 0.1 µF / 2 nA = 30.5 ms, much longer than the 12 µs conversion.
9. With 10 nA leakage the droop in 10 ms is 1.0 mV, which is too large for a 12-bit conversion.
10. Conclusion: the S/H keeps the input steady long enough for the ADC; the droop must stay below ½ LSB.
11. If asked as 7.5 + 7.5: (a) = points 1-6 with Fig 3.19 and Fig 3.20, (b) = points 7-10 with the droop numbers.

#### Q13. Design a pressure measurement system using a DAS for a range of 0 to 10 bar.

1. Sensor: strain-gauge diaphragm; metal foil (gauge factor about 2) or piezoresistive (larger gauge factor, more temperature-sensitive).
2. Bridge: full bridge with four active gauges; Vo = Vex × GF × strain. Draw Fig 3.21 (diamond with G1 to G4).
3. Assumed specification: Vex = 5 V, GF = 2, strain 2000 µε at 10 bar, so Vo = 5 × 2 × 0.002 = 20 mV.
4. Gain needed: 5 V / 20 mV = 250. Amplifier with Rg = 1 kΩ, R1 = 12 kΩ, R2 = 10 kΩ, R3 = 100 kΩ gives 25 × 10 = 250.
5. Draw Fig 3.22 (pressure, bridge, IA, filter, S/H and ADC, processor).
6. Sampling: pressure up to 20 Hz gives fs at least 40 Hz; choose 200 Hz; anti-alias cut-off above 20 Hz and below 100 Hz.
7. ADC: 12-bit, 0 to 5 V; LSB = 1.2207 mV; 1 LSB = 10 bar / 4096 = 2.44 mbar.
8. Codes: 3 bar gives 1229, 5 bar gives 2048, 8 bar gives 3277.
9. Processor: pressure (bar) = code × 10 / 4096; calibrate with a known pressure; show and log with a time stamp.
10. Note: code 4096 is outside a 12-bit ADC, so treat 10 bar as code 4095.
11. If asked as 7.5 + 7.5: (a) = points 1-5 with Fig 3.22 and Fig 3.21, (b) = points 6-11 with the codes and the processing rule.

#### Q14. Design a temperature measurement system using a DAS. Compare the sensors and compute the readings for a Pt100 at 100 °C and an LM35 at 25 °C.

1. Sensors: thermocouple (microvolts, non-linear, needs cold-junction compensation), RTD (ohms, close to linear), thermistor (steep, non-linear), LM35 (10 mV per °C, linear).
2. Give the comparison table of output, linearity, conditioning and use.
3. Draw Fig 3.23: sensor, bridge or cold-junction sensor, IA, linearise and filter, ADC, processor.
4. Cold-junction compensation: measure the reference junction temperature and add its equivalent voltage; an uncompensated 25 °C cold junction reads about 25 °C low.
5. Pt100: R = R0(1 + αT) = 100 × (1 + 0.00385 × 100) = 138.5 Ω at 100 °C; the change is 0.385 Ω per °C near 0 °C.
6. LM35 with a 10-bit ADC on 0 to 5 V: LSB = 4.8828 mV = 0.4883 °C; at 25 °C output 250 mV, code 51, reads 24.90 °C.
7. LM35 at 100 °C: output 1000 mV, code 205, reads 100.10 °C.
8. Processor converts counts to °C, corrects the non-linear sensors with a table or formula, and logs the result.
9. Note: the LM35 output is a voltage, not a temperature; scale it.
10. If asked as 7.5 + 7.5: (a) = points 1-4 with the table and Fig 3.23, (b) = points 5-9 with the computed readings.

#### Q15. Explain a data logger. How does a DAS differ from a data logger? (Past paper May 2025, Q5(b): the DAS versus data logger part only; for the DAS components part see §3.5)

1. Define: a stand-alone, usually battery-powered device that measures sensor channels at set intervals, time-stamps each reading and stores it in internal memory.
2. Draw Fig 3.24: the data path (sensors, conditioning, MUX + ADC, microprocessor, memory) and the support blocks (real-time clock, battery, communication, display).
3. Working cycle: the clock triggers the cycle; the multiplexer selects each channel; conditioning and ADC convert; the processor adds the time stamp; the record is stored. Draw Fig 3.25.
4. Features: channels, sampling interval, storage (records = memory / bytes per record), battery, download.
5. Storage example (assumed layout): 12-byte records, one per minute gives 17,280 bytes per day; 1 MB holds about 60.7 days.
6. Difference, point by point: a DAS is usually tied to a computer for real-time display; a data logger runs alone on battery.
7. Second difference: a DAS stores on a PC disk; a data logger stores in limited internal memory and is downloaded later.
8. Third difference: a DAS has full PC processing; a data logger has a small microprocessor with basic functions.
9. Applications of data loggers: weather stations, cold-chain monitoring, long-term industrial and laboratory monitoring.
10. The components of a DAS, with the diagram asked in the same question, are in Unit 3 section 3.5 (not this section).
11. If asked as 7.5 + 7.5: (a) = points 1-4 with Fig 3.24 and Fig 3.25, (b) = points 5-9 with the table and applications.

## Unit IV Data Analysis

Data analysis techniques (classification, regression, clustering, association analysis, graph analysis) and how MapReduce runs them: workflows, the anatomy of a job run, and classic MapReduce.

### 4.1 Data analysis: introduction

> **Definition: Data analysis** is the process of inspecting, cleaning, transforming and modelling data to find useful information, to answer a question and to support a decision.

**Fig 4.1 · Map of the techniques in this unit, grouped by what kind of data they use**

Diagram labels: Data analysis techniques | Supervised learning | (labelled data) | Classification | (output is a category) | Decision tree | Naive Bayes | Regression | (output is a number) | Linear regression | Unsupervised learning | (no labels) | Clustering | k-means | Hierarchical | Association rules | Apriori | Recommendation | Collaborative filtering | Graph analysis | PageRank | Shortest path

Draw it: one root box at top, four boxes under it (supervised, unsupervised, recommendation, graph). Under supervised, two boxes (classification, regression). Under unsupervised, two boxes (clustering, association). Add the leaf names in small text.

| Point of comparison | Supervised | Unsupervised |
|---|---|---|
| Input data | Labelled (input and correct output) | Unlabelled (input only) |
| Goal | Predict the output for new inputs | Find structure in the data |
| Examples | Decision tree, linear regression | k-means, Apriori |
| Evaluation | Compare predictions with known labels (accuracy, RMSE) | No labels to compare with; judge the groups or rules by their meaning and measures such as support |

**Fig 4.2 · The four types of analytics in order of effort**

Diagram labels: Descriptive | What happened? | Summary of past sales by city. | Diagnostic | Why did it happen? | Sales fell where stock ran out. | Predictive | What will happen? | Forecast of next month's demand. | Prescriptive | What should we do? | Restock plan for each city.

Draw it: four boxes in a row, each with its name on top and the question below it. Shade the last box.

| Type | Question it answers | Typical technique |
|---|---|---|
| Descriptive | What happened? | Averages, counts, charts |
| Diagnostic | Why did it happen? | Drill-down, correlation, comparison of groups |
| Predictive | What will happen? | Classification, regression |
| Prescriptive | What should be done? | Optimisation and rules built on a predictive model |

> **Mnemonic Category, Number, Group, Basket**: classification predicts a category, regression predicts a number, clustering forms groups, association finds the items in a basket that go together.

> **Common mistake:** calling clustering a classification. Classification needs labelled examples. Clustering works on unlabelled data and creates the groups itself.

> **Quick recall** Labels given: supervised (classification, regression). No labels: unsupervised (clustering, association). Four analytics: descriptive, diagnostic, predictive, prescriptive.

### 4.2 Classification

> **Definition: Classification** is a supervised learning task in which a model learned from labelled records assigns each new record to one of a fixed set of **classes** (categories). The output is categorical.

**Fig 4.3 · Train and test flow of a classifier**

Diagram labels: Labelled records | input with known class | Split: 80% train, 20% test | Train the model on the 80% | Predict the class of each test record | Compare with the known classes | Accuracy and confusion matrix

Draw it: six boxes down the page with arrows between them. Put the test records on their own side so they never reach the training step.

> **Definition:** A **decision tree** is a tree-like model in which each internal node tests one variable, each branch is one outcome of the test, and each leaf (terminal node) gives a class. It can perform classification or regression.

**Fig 4.4 · Decision tree from the class notes: the day is a go day only if the shampoo is finished and it is not raining**

Diagram labels: Out of shampoo? | Is it raining? | Do not go | Go | Yes | No

Draw it: root box at top, a Yes branch to the left and a No branch to the right. Under "Is it raining?" draw Yes to a Do not go box and No to a Go box. Label each arrow.

| Day | Out of shampoo | Raining | Go to market |
|---|---|---|---|
| 1 | Yes | Yes | No |
| 2 | Yes | No | Yes |
| 3 | No | Yes | No |
| 4 | No | No | No |
| 5 | Yes | No | Yes |
| 6 | Yes | Yes | No |
| 7 | No | No | No |
| 8 | Yes | No | Yes |
| 9 | No | No | No |

> **Common mistake:** reading the notes' algorithm list. The third algorithm is written as "Zero (developed by J.R. Quinlan)". The name is garbled. Quinlan developed ID3, C4.5 and C5.0, and the description (maximise information gain) fits those. CHAID stands for Chi-squared Automatic Interaction Detection; the notes print "Automation".

|  | Predicted Yes | Predicted No |
|---|---|---|
| Actual Yes | TP = 40 | FN = 10 |
| Actual No | FP = 5 | TN = 45 |

> **Common mistake:** measuring accuracy on the training records. The model has seen them, so the score is too high. Measure on the test set or with cross-validation.

> **Mnemonic Split, Train, Predict, Compare, Measure** = the five steps of the train and test flow.

> **Quick recall** Classifier = labelled data, test set, class output. Tree: root, branches, leaves; choose variable by information gain, assign data, prune. Naive Bayes: prior times likelihoods, largest score wins.

### 4.3 Regression

> **Definition: Regression** is a supervised learning task whose output is a continuous numerical value. **Linear regression** models the output as a straight-line function of the input: $\hat{y} = \beta_0 + \beta_1 x$, where $\beta_0$ is the intercept and $\beta_1$ the coefficient (slope) of the predictor $x$.

**Fig 4.5 · Five points and the least squares line (computed in the worked example below)**

Diagram labels: 1 | 2 | 3 | 4 | 5 | 6 | hours studied (x) | test score (y) | fitted: y = 2.2 + 0.6x

Draw it: two axes with arrows, five dots, one straight line that passes near all of them. Mark the line with its equation.

| $x$ | $y$ | $x-\bar{x}$ | $y-\bar{y}$ | $(x-\bar{x})(y-\bar{y})$ | $(x-\bar{x})^2$ | $\hat{y} = 2.2 + 0.6x$ | $e = y-\hat{y}$ | $e^2$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | -2 | -2 | 4 | 4 | 2.8 | -0.8 | 0.64 |
| 2 | 4 | -1 | 0 | 0 | 1 | 3.4 | 0.6 | 0.36 |
| 3 | 5 | 0 | 1 | 0 | 0 | 4.0 | 1.0 | 1.00 |
| 4 | 4 | 1 | 0 | 0 | 1 | 4.6 | -0.6 | 0.36 |
| 5 | 5 | 2 | 1 | 2 | 4 | 5.2 | -0.2 | 0.04 |
| Sum |  |  |  | 6 | 10 |  |  | 2.40 |

**Fig 4.6 · Types of regression named in the class notes**

Diagram labels: Regression | Simple linear | one predictor x | Multiple linear | x1, x2,... predictors | Non-linear | polynomial, spline | Penalised | ridge, lasso | Logistic | output is a class, not a number

Draw it: a root box "Regression" with five child boxes in a row. Put the small grey text under each child.

| Point | Linear regression | Logistic regression |
|---|---|---|
| Output | Continuous number (any real value) | Probability of a class (between 0 and 1), then a class label |
| Function | Straight line: $\beta_0 + \beta_1 x$ | Sigmoid of a straight-line score: $\sigma(\beta_0 + \beta_1 x)$ |
| Task type | Regression | Classification (despite the name) |
| Example | Predict marks from hours studied | Predict pass or fail from hours studied |
| Fitting method | Ordinary least squares | Maximum likelihood (in the usual texts) |
| Error measure | RMSE, adjusted R² | Accuracy, confusion matrix, log loss |

| Point | Regression | Classification |
|---|---|---|
| Output | Numerical | Categorical |
| Question | How much? How many? | Which class? |
| Examples | House price, marks, rainfall | Spam or not, pass or fail, fraud or not |
| Models | Linear, polynomial, ridge, lasso | Decision tree, naive Bayes, logistic, k-NN |

> **Mnemonic Line for a number, S-curve for a class**: linear regression fits a straight line; logistic regression squeezes the line through a sigmoid.

> **Common mistake:** treating logistic regression as a regression method because of its name. Its output is a class, so it belongs to classification.

> **Common mistake:** judging the fitted line by R² on the training data alone. Compute RMSE and adjusted R² on new test data, or use k-fold cross-validation (see 4.2).

> **Quick recall** $\hat{y} = \beta_0 + \beta_1 x$, $\beta_0 = \bar{y} - \beta_1\bar{x}$, $RMSE = \sqrt{SSE/n}$; logistic = sigmoid of a linear score.

### 4.4 Clustering

> **Definition: Clustering** (cluster analysis) is an unsupervised learning task that divides an unlabelled data set into groups, called **clusters**, so that points in the same cluster are similar and points in different clusters are not. Each cluster gets a cluster ID.

**Fig 4.7 · Clustering methods named in the class notes**

Diagram labels: Clustering methods | Partitioning | non-overlapping groups, centroid based | k-means | mean-shift | Hierarchical | tree of merges | Agglomerative (bottom-up) | Density-based | dense regions, any shape | DBSCAN | Distribution model-based | Gaussian distributions | EM with GMM | Fuzzy | soft: membership in several clusters | Fuzzy c-means

Draw it: root "Clustering methods" with five child boxes. Under partitioning write k-means and mean-shift, under hierarchical write agglomerative, under the others one algorithm each.

> **Definition: k-means** is a partitioning method. It divides the data into exactly k clusters, where k is given in advance, so that the total squared distance from each point to its cluster centroid is as small as possible.

**Fig 4.8 · k-means flowchart**

Diagram labels: Start | Input: data, k, initial centres | Assign each point to the nearest centre | Move each centre to the mean of its points | Did any point change cluster? | Yes: go back to the assign step. No: stop | Stop: clusters and centres

Draw it: oval Start, parallelogram Input, boxes for assign and move, diamond for the test, then the loop arrow back to assign, and an oval Stop.

| Record | to C1 | to C2 | Cluster |
|---|---|---|---|
| R1 (1, 1) | 0 | 7.211 | C1 |
| R2 (1.5, 2) | 1.118 | 6.103 | C1 |
| R3 (3, 4) | 3.606 | 3.606 | C1 (tie, see note) |
| R4 (5, 7) | 7.211 | 0 | C2 |
| R5 (3.5, 5) | 4.717 | 2.500 | C2 |
| R6 (4.5, 5) | 5.315 | 2.062 | C2 |
| R7 (3.5, 4.5) | 4.301 | 2.915 | C2 |

| Record | to C1 (1.83, 2.33) | to C2 (4.125, 5.375) | Cluster |
|---|---|---|---|
| R1 | 1.572 | 5.376 | C1 |
| R2 | 0.471 | 4.276 | C1 |
| R3 | 2.034 | 1.777 | C2 (moved) |
| R4 | 5.640 | 1.846 | C2 |
| R5 | 3.145 | 0.729 | C2 |
| R6 | 3.771 | 0.530 | C2 |
| R7 | 2.734 | 1.075 | C2 |

**Fig 4.9 · The seven records after two iterations: clusters and final centres**

Diagram labels: R1 | R2 | R3 | R4 | R5 | R6 | R7 | C1 | C2 | filled dot = cluster 1 · plain dot = cluster 2 | cross = final centre | 2 | 4 | 6 | 8 | 1 | 3 | 5 | Records R1 to R7 after two iterations

Draw it: two axes, seven dots at the coordinates in the table, two dots filled for cluster 1, two crosses for the centres (1.25, 1.5) and (3.9, 5.1).

> **Common mistake:** R3 is exactly the same distance (√13 = 3.606) from both starting centres. Any rule works for a tie; this answer puts R3 in C1 because it is the first centre. Write the rule you used in the exam.

> **Common mistake:** stopping after one iteration. The question asks for two; the centres change again in the second pass.

> **Definition: Agglomerative hierarchical clustering** is a bottom-up method. Each data point starts as a single cluster, the two closest clusters are merged at each step, and the result is a tree (dendrogram) of merges. The number of clusters is chosen by cutting the tree at a level.

**Fig 4.10 · Agglomerative clustering: merge steps, then cut the tree**

Diagram labels: Each point is one cluster | Merge the two closest clusters | Update the distances to the new cluster | One cluster left or k reached? | Cut the tree at the level wanted

Draw it: five boxes in a row with arrows; the diamond box has the question inside; the last box is shaded.

| Point | Clustering | Classification |
|---|---|---|
| Learning type | Unsupervised (no labels) | Supervised (labelled data) |
| Output | Cluster IDs that the algorithm creates | Class labels that are known in advance |
| Number of groups | Chosen by the user (k-means) or by the method | Fixed by the labels in the training data |
| Quality check | Within-cluster distance (WCSS), meaning of the groups | Accuracy on test data, confusion matrix |
| Example | Customer segments | Spam or not spam |

> **Mnemonic Pick, Assign, Average, Repeat** = k-means: choose k centres, assign points to the nearest, average each cluster to a new centre, repeat until nothing changes.

> **Common mistake:** thinking k-means finds the natural number of groups. It always returns the k you give it.

> **Quick recall** k-means: assign to nearest centre, move centre to the mean, repeat until no change; objective WCSS. Hierarchical: merge the two closest clusters, cut the tree. Clustering has no labels; classification has labels.

### 4.5 Association analysis

> **Definition: Association rule mining** finds frequent patterns in a transaction database and expresses them as rules $A \Rightarrow B$, read "if a customer buys $A$ then the customer also buys $B$ ". $A$ is the **antecedent** (if part), $B$ the **consequent** (then part), and $A$ and $B$ are disjoint sets of items.

| ID | Items |
|---|---|
| 1 | {Bread, Milk} |
| 2 | {Bread, Diapers, Beer, Eggs} |
| 3 | {Milk, Diapers, Beer, Cola} |
| 4 | {Bread, Milk, Diapers, Beer} |
| 5 | {Bread, Milk, Diapers, Cola} |

> **Common mistake:** the notes print the lift of Bread gives Milk as 0.6/(0.8 x 0.8) = 0.9. The product is 0.64, so the lift is 0.6/0.64 = 0.9375, about 0.94. Write 0.9375 in the exam.

> **Common mistake:** reversing the antecedent in words. For the notes' rule Computer gives Anti-virus Software, [support 20%, confidence 60%], the second explanation in the notes talks about customers who buy anti-virus software. Confidence is read from the antecedent: 60% of customers who buy a computer also buy anti-virus software.

> **Apriori property:** every subset of a frequent itemset is also frequent. Equivalently, if an itemset is infrequent, every superset of it is infrequent and can be dropped without counting.

**Fig 4.11 · Apriori: frequent itemsets first, then rules**

Diagram labels: Start: transactions, min_sup, min_conf | Count 1-itemsets; keep those with count at least min_sup | Make candidate k-itemsets from frequent (k-1)-itemsets | Drop candidates with an infrequent subset; count the rest | Any frequent itemset of size k? | Keep rules with confidence at least min_conf

Draw it: oval Start, then boxes for count, candidates, drop-and-count, a diamond for the test with a loop arrow back, then the rule step and a shaded last box.

| Transaction | Items |
|---|---|
| T100 | A, C, D |
| T200 | B, C, E |
| T300 | A, B, C, E |
| T400 | B, E |

| Rule | Support | Confidence | Strong at 50%? |
|---|---|---|---|
| A gives C | 50% | 2/2 = 100% | Yes |
| C gives A | 50% | 2/3 = 66.7% | Yes |
| B gives C | 50% | 2/3 = 66.7% | Yes |
| C gives B | 50% | 2/3 = 66.7% | Yes |
| B gives E | 75% | 3/3 = 100% | Yes |
| E gives B | 75% | 3/3 = 100% | Yes |
| C gives E | 50% | 2/3 = 66.7% | Yes |
| E gives C | 50% | 2/3 = 66.7% | Yes |
| B and C give E | 50% | 2/2 = 100% | Yes |
| B and E give C | 50% | 2/3 = 66.7% | Yes |
| C and E give B | 50% | 2/2 = 100% | Yes |
| B gives C and E | 50% | 2/3 = 66.7% | Yes |
| C gives B and E | 50% | 2/3 = 66.7% | Yes |
| E gives B and C | 50% | 2/3 = 66.7% | Yes |

> **Common mistake:** counting D as frequent. D appears in one transaction only (count 1 is below 2) and is dropped at step 1.

> **Definition: Collaborative filtering** is a recommendation technique that predicts a user's preference for an item from the preferences of other users (user-based) or from the preferences for similar items (item-based).

**Fig 4.12 · The two kinds of collaborative filtering named in the notes**

Diagram labels: User-based | Item-based

Draw it: two boxes side by side, one for user-based and one for item-based, each with its one-line rule inside.

> **Mnemonic S, C, L**: Support says how common, Confidence says how reliable, Lift says whether the link is real (above 1).

> **Quick recall** support(X) = count(X)/N; confidence(X gives Y) = support(X and Y)/support(X); lift = confidence/support(Y); Apriori prunes any itemset with an infrequent subset.

### 4.6 Graph analysis

> **Definition:** A **graph** G = (V, E) is a set of **nodes** (vertices) V joined by **edges** (links) E. **Graph analysis** uses the structure of these links, such as how many edges a node has, how far apart two nodes are, and which nodes form tight groups, to answer questions about the network.

**Fig 4.13 · Directed graph with 3 nodes and 4 edges (A to B, A to C, B to C, C to A), used for the degree and PageRank examples**

Diagram labels: A | B | C

Draw it: three circles, A at the top, B bottom left, C bottom right. Four arrows: A to B, A to C, B to C, and a curved arrow from C back up to A.

| Node | Out-edges to | Out-degree C(node) | In-edges from | In-degree |
|---|---|---|---|---|
| A | B, C | 2 | C | 1 |
| B | C | 1 | A | 1 |
| C | A | 1 | A, B | 2 |

> **Definition: PageRank** is the score of a node computed from the scores of the nodes that link to it. The simple form used here is $PR(A) = (1-d) + d \sum_{T_i} \frac{PR(T_i)}{C(T_i)}$, where the sum runs over the nodes $T_i$ that link to A, $C(T_i)$ is the out-degree of $T_i$, and the damping factor $d$ is usually 0.85.

> **Common mistake:** using a new value inside the same iteration. Iteration 2 must use the values from iteration 1 for all nodes, as above.

> **Common mistake:** mixing forms of PageRank. The simple form above starts with PR = 1 and the scores sum to N (here 3). The textbook form with a 1/N term starts from 1/N and the scores sum to 1. Use the form your course uses and state it.

**Fig 4.14 · Three questions that graph analysis answers**

Diagram labels: Degree centrality | Which nodes have the most links? Those are the hubs. | Shortest path | What is the fewest-hop route between two nodes? | Community detection

Draw it: three boxes side by side, each with its name in bold and its question below.

> **Mnemonic Degree, Distance, Dense groups, Ranking** = degree centrality, shortest path, community detection, PageRank.

> **Common mistake:** reading "degree" as the number of nodes. Degree is the number of edges at one node.

> **Quick recall** Node = vertex, edge = link. Degree = edges at a node. Shortest path = fewest edges. PR(A) = (1 - d) + d times the sum of PR(Ti)/C(Ti), d = 0.85, all nodes updated from the previous iteration.

### 4.7 MapReduce for data analysis

> **Definition:** To run a data analysis in MapReduce, the programmer writes a **mapper** that emits (key, value) pairs for each record, an optional **combiner** that pre-aggregates those pairs on the mapper's node, a **partitioner** that decides which reducer gets each key, and a **reducer** that aggregates all values of one key. The framework does the shuffle and sort between them.

**Fig 4.15 · Word count with a combiner: the same three lines as Fig 1.18, with real keys and values at every stage (9 pairs from the mappers, 8 after the combiner)**

Diagram labels: Split | Map | Combiner | Shuffle and sort | Reduce | deer bear river | car car river | deer car bear | (deer,1) | (bear,1) | (river,1) | (car,1) | (car,2) | bear → [1,1] | car → [2,1] | deer → [1,1] | river → [1,1] | partition: hash(key) mod r | (bear, 2) | (car, 3) | (deer, 2) | (river, 2)

Draw it: five columns left to right (Split, Map, Combiner, Shuffle and sort, Reduce). Three small boxes in the first three columns, one tall box for shuffle and sort, four small boxes for reduce. Arrows between columns; label the tall box "partition: hash(key) mod r".

| Analysis task | Mapper emits | Reducer does | Reducers needed? |
|---|---|---|---|
| Counting or summing (word count, sales per store) | (item, 1) or (item, amount) | Sum the values of each key | Yes |
| Searching or filtering (find the log lines with an error code) | Only the matching records | Nothing; output goes straight to HDFS | No (map-only job) |
| Sorting records by a field | (field value, whole record) | Identity: write each value out | Yes (the shuffle does the sort) |
| Join of two tables on a column | (join column, record tagged with its table) | Pair records of the two tables that share a key | Yes (reduce-side join) |

> **Mnemonic M C P S R** = "**M**y **C**ute **P**et **S**leeps **R**ight": Map, Combine, Partition, Shuffle and sort, Reduce.

> **Common mistake:** A combiner that outputs averages gives a wrong answer (4.5 instead of 4 above). Pass (sum, count) and divide once in the reducer.

> **Quick recall** Mapper emits pairs; combiner is an optional local reducer; partitioner = hash(key) mod r; shuffle and sort groups by key; reducer gets (key, values); counting needs a reducer, filtering does not.

### 4.8 MapReduce workflows

> **Definition:** A **MapReduce workflow** is a set of MapReduce jobs in which the output directory of one job is the input directory of another. The jobs form a **chain** (one after another) or a **directed acyclic graph (DAG)** (some jobs depend on several earlier jobs), and each job starts only after the jobs it depends on have finished.

**Fig 4.16 · A linear workflow: three jobs in a chain, each reading the HDFS output of the one before**

Diagram labels: Job 1 | word count (Fig 1.18) | HDFS dir | Job 2 | invert, sort by count | Job 3 | map-only filter, more than 2 | Final output

Draw it: four boxes in a row joined by arrows; label each arrow "HDFS dir"; shade the last box.

**Fig 4.17 · A DAG workflow: jobs A and B have no dependency and can run in parallel; job C starts only after both finish**

Diagram labels: Job A: visits per page | Job B: read page names | Job C: join the two

Draw it: two boxes on top side by side, one box centred below, arrows from both top boxes down into the bottom box.

**Fig 4.18 · Oozie layers: the coordinator decides when, the workflow decides what runs in which order**

Diagram labels: Coordinator | when to run: daily time or data arrival | starts | Workflow | DAG of action and control nodes | runs | Action | MapReduce, Hive, Pig or shell

Draw it: three boxes in a row, labelled arrows between them; the middle box is the workflow.

> **Common mistake:** A MapReduce workflow is a DAG, never a loop. An iterative algorithm runs the same jobs again from the driver program; the jobs themselves do not form a cycle.

> **Mnemonic W** = **What** runs and in which order (workflow). **C** = **When** it runs (coordinator).

> **Quick recall** Chain = one job after another; DAG = parallel jobs joined by dependencies; JobControl submits dependent jobs; ChainMapper keeps several map steps in one task; Oozie: workflow (DAG of actions and control nodes) plus coordinator (schedule or data trigger).

### 4.9 Anatomy of a MapReduce job run

> **Definition:** The **anatomy of a MapReduce job run** is the sequence of steps, on YARN (MapReduce 2), from job submission to job completion. The steps are carried out by the **client**, the YARN **ResourceManager**, the **NodeManagers**, the **MapReduce application master** and the distributed file system (HDFS).

**Fig 4.19 · The five independent entities in a MapReduce job run on YARN**

Diagram labels: Client | submits the job | ResourceManager | allocates containers | NodeManagers | launch and watch containers | MRAppMaster | runs one job | HDFS | shared job files

Draw it: five boxes (three in the top row, two below), each with a one-line role; the ResourceManager box shaded.

**Fig 4.20 · Anatomy of a job run on YARN with the numbered steps. Steps 5b, 6 and 7 happen inside NodeManager 1 and the application master; step 8 is shown on the ResourceManager box.**

Diagram labels: Client | 1 call submit() | ResourceManager | 8 allocates containers | HDFS | shared files | MRAppMaster | in NodeManager 1 | YarnChild (task JVM) | 9b launch, 11 run task | 2 get new application ID | 4 submit application | 3 copy job resources | 5a start container | 9a start container | 10 retrieve job resources

Draw it: five boxes (Client top left, ResourceManager top right, MRAppMaster in the middle, YarnChild bottom right, HDFS bottom left). Number the arrows in order: 2, 4 and 3 from the client, 5a from the ResourceManager, 9a to YarnChild, 10 back to HDFS.

**Fig 4.21 · Shuffle and sort in a job run: map side (spill, merge) and reduce side (copy, merge)**

Diagram labels: Map function emits pairs | Spill to local disk | Merge on the map node | spill files into one sorted, partitioned output | Copy to reducers | each reducer fetches its partition from every map | Merge on the reduce node | sorted segments merged in key order | Reduce function runs once per key

Draw it: six boxes top to bottom with arrows; ovals for the first and last; the copy box shaded.

**Fig 4.22 · What happens when a task fails: retry up to 4 attempts, then the job fails**

Diagram labels: A task attempt fails | Framework starts a new attempt | on another node, same input split | Has the attempt count reached 4? | Yes: the job is marked failed | no: the next attempt runs | Client sees the error

Draw it: an oval, a box, a diamond, a shaded box, an oval, with arrows; write "no" beside the arrow that goes back to the box.

> **Common mistake:** A common wrong fix for a failed task is "checkpointing". A MapReduce task is not checkpointed. A failed task is rerun from its input split, and HDFS replication protects the input data.

> **Mnemonic CRNAH** = "**C**ricket **R**ing **N**eeds **A**djusted **H**elmets": Client, ResourceManager, NodeManagers, Application master, HDFS.

> **Quick recall** Submit: application ID, checks, splits, copy to HDFS, submitApplication. Initialise: AM creates tasks. Assign: maps first, reduces after 5 percent of maps. Execute: YarnChild in its own JVM. Failure: 4 attempts, then the job fails.

### 4.10 Classic MapReduce (MapReduce 1)

> **Definition: Classic MapReduce** (MapReduce 1) is the Hadoop 1 architecture in which one **JobTracker** schedules and monitors all MapReduce jobs, and **TaskTrackers** on the worker nodes run the map and reduce tasks in fixed **slots**, reporting to the JobTracker through periodic **heartbeats**.

**Fig 4.23 · Classic MapReduce architecture: one JobTracker, worker TaskTrackers, and a child JVM for each running task**

Diagram labels: JobTracker (one per cluster) | TaskTracker 1 (map and reduce slots) | child JVM: map task | child JVM: reduce task | TaskTracker 2 (map and reduce slots)

Draw it: one root box at the top, two worker boxes below it, each worker with two child boxes (one map, one reduce).

**Fig 4.24 · Classic job run: submission, initialisation, task assignment by heartbeat, task execution, progress and completion**

Diagram labels: Client submits the job to the JobTracker | JobTracker creates the job | splits it into map and reduce tasks; queues it | TaskTracker sends a heartbeat | says it has free map or reduce slots | JobTracker replies with a task | a map task near its input block is preferred | TaskTracker starts the task | copies job JAR and config, starts a child JVM | Progress goes up the chain | child to TaskTracker to JobTracker, by heartbeat | JobTracker marks the job complete

Draw it: seven boxes top to bottom with arrows; ovals for the first and last; the reply box shaded.

**Fig 4.25 · The three kinds of failure in classic MapReduce, and what happens in each**

Diagram labels: Task failure | TaskTracker failure | JobTracker failure | single point of failure; all running jobs fail

Draw it: three boxes in a row, each with a bold title and one line of effect; shade the JobTracker box.

| Point | Classic MapReduce (MapReduce 1) | YARN (MapReduce 2) |
|---|---|---|
| Master daemons | JobTracker does both resource and job management | ResourceManager manages resources; one application master per job manages that job |
| Unit of resource | Fixed map and reduce slots per TaskTracker | Containers sized to the request |
| Failure of the master | JobTracker failure: all running jobs fail | Application master failure affects only its own job; the framework recovers |
| Other frameworks | MapReduce only | Other frameworks can share the same cluster |
| Scale limit | One JobTracker does all the scheduling and monitoring, so it becomes the bottleneck | The work is split between the ResourceManager and the per-job application masters |

> **Mnemonic** "**Boss plans, workers do, workers say I am alive**": the JobTracker plans, the TaskTrackers run tasks, and heartbeats prove they are alive.

> **Common mistake:** The MapReduce programming model (map, shuffle and sort, reduce) is the same in MapReduce 1 and in YARN. Only the cluster management changed.

> **Quick recall** JobTracker = one master for all jobs; TaskTracker = worker with fixed slots; heartbeat carries free slots and new tasks; slots are the weakness; JobTracker failure fails all running jobs; YARN moves resource work to the ResourceManager.

### 4.11 Short answers (1.5 marks)

- **1. Define data analysis.**: Inspecting, cleaning, transforming and modelling data to answer a question and support a decision. Steps: acquire, prepare, analyse, report, act.

- **2. Name the four types of analytics.**: Descriptive (what happened), diagnostic (why it happened), predictive (what will happen), prescriptive (what should be done).

- **3. Differentiate supervised and unsupervised learning.**: Supervised learning uses labelled data to predict a label or number (classification, regression). Unsupervised learning uses unlabelled data to find structure (clustering, association rules). Reinforcement learning learns from feedback in an environment.

- **4. Define classification. How does it differ from regression?**: Classification is supervised learning whose output is a category, built from labelled records. Regression is supervised learning whose output is a number, for example marks or price.

- **5. List the three steps of building a decision tree (notes).**: 1. Choose a variable for the node (highest information gain). 2. Assign the data to the child nodes and repeat. 3. Prune the tree to remove branches that do not help on new data.

- **6. Write the formulas for entropy and information gain.**: $H(S) = -\sum p_i \log_2 p_i$ and $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$. Entropy is 0 for a pure node; information gain is the drop in entropy after a split.

- **7. What is a confusion matrix? Give the accuracy formula.**: A table of actual against predicted classes, with counts TP, FN, FP and TN. $Accuracy = \frac{TP+TN}{TP+TN+FP+FN}$. Measure it on test records, not training records.

- **8. Write the least squares formulas for simple linear regression.**: $\hat{y} = \beta_0 + \beta_1 x$, $\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}$, $\beta_0 = \bar{y} - \beta_1 \bar{x}$. The line minimises the sum of squared residuals.

- **9. Differentiate linear and logistic regression.**: Linear regression outputs any real number from a straight line. Logistic regression passes a linear score through the sigmoid, giving a probability between 0 and 1, and is used for classification.

- **10. Describe the k-means algorithm in steps.**: Choose k and initial centres; assign each point to the nearest centre; move each centre to the mean of its points; repeat until no point changes cluster. It minimises the within-cluster sum of squares.

- **11. Differentiate clustering and classification.**: Clustering is unsupervised: it creates groups from unlabelled data. Classification is supervised: it assigns records to known classes learned from labelled data.

- **12. Define support, confidence and lift of a rule X gives Y.**: Support is the share of transactions containing X and Y. Confidence is support(X and Y) divided by support(X). Lift is confidence divided by support(Y): above 1 means a positive association, 1 means independence, below 1 a negative one.

- **13. What is the Apriori property?**: Every subset of a frequent itemset is frequent. An itemset with an infrequent subset is dropped without counting, which cuts the search.

- **14. Write the simple PageRank formula used in this unit.**: $PR(A) = (1-d) + d\sum_{T_i} \frac{PR(T_i)}{C(T_i)}$, where $T_i$ link to A, $C(T_i)$ is the out-degree of $T_i$, and $d$ is usually 0.85.

- **15. What is the role of the combiner in MapReduce?**: An optional local reducer that runs on one mapper's output before the shuffle. It cuts the number of pairs sent over the network. It may run zero, one or many times, so the result must not depend on it.

- **16. What is the default partitioner, and what does it use?**: The hash partitioner: partition = hash(key) mod r, where r is the number of reduce tasks. It uses the key only; the value is ignored.

- **17. What does shuffle and sort do?**: It moves each mapper's output to the reducers, groups all values of one key together, and sorts the keys. The values of one key are not sorted by default.

- **18. What arguments does the reducer receive, and what does it emit?**: A key and an iterator over all values for that key. It emits zero or more (key, value) pairs, written to HDFS, one file per reducer.

- **19. When is a reducer also usable as a combiner?**: When the operation is associative and commutative, such as sum or maximum. A mean is not: the combiner must pass on (sum, count) instead.

- **20. What is a map-only job, and when is it used?**: A job with zero reducers. The mapper output is written directly to HDFS, one file per mapper (there is no shuffle, sort or reduce). Used for filtering or searching, where no aggregation is needed.

- **21. What is secondary sorting, and how is it done in Hadoop?**: Sorting the values of one key. Hadoop has no built-in value sort, so the value is moved into a composite key (for example sensor id and time). Sort by both parts, partition and group by the first part only.

- **22. What is a MapReduce workflow?**: A set of MapReduce jobs where one job's output directory is the next job's input. Arranged as a chain (one after another) or a DAG (jobs with dependencies, some in parallel).

- **23. What do ChainMapper and ChainReducer do?**: ChainMapper runs several mapper functions one after another in one map task. ChainReducer runs one reducer followed by mapper functions. The data between the steps stays inside the task.

- **24. What are the workflow and the coordinator in Apache Oozie?**: The workflow is a DAG of action nodes (MapReduce, Hive, Pig, shell) and control nodes (start, end, fork, join, decision, kill). The coordinator starts a workflow on a time schedule or when input data arrives.

- **25. Name the five entities in a MapReduce job run on YARN.**: Client, YARN ResourceManager, YARN NodeManagers, the MapReduce application master (MRAppMaster), and HDFS.

- **26. When are reduce tasks requested during task assignment?**: Map requests come first, with higher priority. Reduce requests are made only after 5 percent of the map tasks have completed.

- **27. How many times is a failed task attempted by default, and what happens then?**: Up to 4 attempts. If the last attempt fails, the job fails.

- **28. What is the role of the JobTracker in classic MapReduce?**: The single master. It accepts jobs, splits them into tasks, assigns tasks to free slots on TaskTrackers, and tracks progress. A JobTracker failure makes all running jobs fail.

### 4.12 Long-answer frames (15 marks)

#### Q1. Explain the four types of analytics and differentiate supervised from unsupervised learning, with examples. (15 marks, topic 4.1)

1. Definition: data analysis inspects, cleans, models data and supports a decision.
2. Five steps: acquire, prepare, analyse, report, act.
3. Draw Fig 4.1 (technique map: supervised with classification and regression; unsupervised with clustering and association; recommendation; graph analysis).
4. Descriptive: what happened; example, sales summary by city.
5. Diagnostic: why it happened; example, sales fell where stock ran out.
6. Predictive: what will happen; example, forecast of next month's demand.
7. Prescriptive: what should be done; example, a restock plan for each city.
8. Draw Fig 4.2 (four boxes in a row: descriptive, diagnostic, predictive, prescriptive, the last shaded).
9. Supervised learning: labelled data; output is a category (classification) or a number (regression).
10. Unsupervised learning: no labels; finds groups (clustering) or co-occurrence rules (association).
11. Comparison table: input data, goal, examples, evaluation. Write it as a table with four rows.
12. Conclusion: the question decides the analytics type; the data labels decide the learning type.
13. If asked as 7.5 + 7.5: (a) = points 1-8 (definition, the four analytics types, Fig 4.1 and 4.2); (b) = points 9-12 (learning types, comparison table, conclusion).

#### Q2. Briefly outline the major steps of decision tree classification. (5 marks, May 2025 Q5(a))

1. Decision tree classification learns a tree of tests from labelled records and classifies a new record by following the tests down to a leaf.
2. Step 1, choose a variable for the root or an internal node: the variable with the highest information gain (or a lower Gini index).
3. Give the formulas: entropy $H(S) = -\sum p_i \log_2 p_i$; gain $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$.
4. Step 2, assign the data to the child nodes by the outcomes of the test; repeat on each child until its records are pure or no variable is left.
5. Step 3, prune the tree: remove branches that do not improve accuracy on new data.
6. Step 4, classify a new record: start at the root, follow the outcome of each test, read the class at the leaf.
7. Example: the 9-day table (shampoo, raining, go to market); the root is shampoo (gain 0.379 against 0.252 for raining).
8. Draw Fig 4.4 (the tree: root "Out of shampoo?", then "Is it raining?", leaves Do not go and Go).
9. If asked as 5 marks: points 2-6 with the figure. Points 7-8 are for a longer answer.

#### Q3. How will you solve a classification problem using Naive Bayesian classification? (5 marks, May 2025 Q3(a))

1. Naive Bayes assumes the attributes are independent given the class.
2. Step 1, from the training data, compute the prior $P(c) = \frac{\text{count of class } c}{N}$.
3. Step 2, for each attribute value of the new record, compute $P(x_i \mid c)$ from the counts inside class c.
4. Step 3, score each class: $P(c) \prod_i P(x_i \mid c)$.
5. Step 4, choose the class with the largest score; divide by the sum of scores for probabilities.
6. Example on the 9-day table, new day: shampoo Yes, raining No. Class Yes scores $\frac{3}{9} \cdot \frac{3}{3} \cdot \frac{3}{3} = 0.3333$; class No scores $\frac{6}{9} \cdot \frac{2}{6} \cdot \frac{3}{6} = 0.1111$.
7. Normalised: $P(\text{Yes} \mid x) = 0.75$, $P(\text{No} \mid x) = 0.25$. Predicted class: Yes (go to the market).
8. Zero counts: add 1 to each count (Laplace smoothing) or use the m-estimate.

#### Q4. Explain decision tree classification with the information gain measure, and describe the confusion matrix for checking the classifier. (15 marks, topic 4.2)

1. Definition: classification is supervised learning whose output is a category.
2. Train and test: split 80% train and 20% test; train on the first, measure on the second.
3. Draw Fig 4.3 (train and test flow of six boxes).
4. Decision tree: nodes test variables, branches are outcomes, leaves give classes. Parts: root, internal nodes, branches, leaves.
5. Entropy and information gain as the formulas; pure node has entropy 0.
6. Worked example: 9 days, $H(S) = 0.9183$; $IG(\text{Shampoo}) = 0.3789$, $IG(\text{Raining}) = 0.2516$; shampoo is the root.
7. Draw Fig 4.4 (the resulting tree).
8. Pruning and its purpose.
9. Confusion matrix: TP, FN, FP, TN; accuracy, precision, recall, F1.
10. Illustrative example: TP 40, FN 10, FP 5, TN 45 gives accuracy 85%, precision 88.9%, recall 80%.
11. Measure on test data, not training data.
12. If asked as 7.5 + 7.5: (a) = points 4-8 (tree and gain); (b) = points 1-3 and 9-11 (evaluation).

#### Q5. What do you mean by regression? Explain its types. Also differentiate between linear and logistic regression. (10 marks, May 2025 Q3(b))

1. Definition: regression is supervised learning with a numerical output; it fits a function that predicts y from x.
2. Simple linear regression: $\hat{y} = \beta_0 + \beta_1 x$, least squares coefficients as in 4.3.
3. Multiple linear regression: several predictors; an interaction effect means one predictor changes the effect of another.
4. Non-linear regression: polynomial or spline when the points follow a curve.
5. Penalised regression: ridge and lasso add a penalty on large coefficients.
6. Component-based: principal component regression and partial least squares.
7. Logistic regression: score $z = \beta_0 + \beta_1 x$ passed through the sigmoid $\sigma(z) = \frac{1}{1+e^{-z}}$.
8. Draw Fig 4.6 (types of regression tree).
9. Differences table: output (number against probability and class), function (line against sigmoid), task (regression against classification), example (marks against pass or fail), error measure (RMSE and adjusted R-squared against accuracy and confusion matrix).
10. Note that logistic regression has "regression" in its name but is a classifier.
11. If asked as 5 + 5: (a) = points 1-6; (b) = points 7-10.

#### Q6. Consider the data set D: T100 {A, C, D}, T200 {B, C, E}, T300 {A, B, C, E}, T400 {B, E}. Given minimum support 50% and minimum confidence 50%, apply the Apriori algorithm, find the frequent itemsets and generate the association rules. (10 marks, May 2025 Q4(a))

1. Support count needed: 50% of 4 transactions = 2.
2. Step 1, 1-itemsets: A 2, B 3, C 3, D 1 (drop), E 3.
3. Step 2, 2-itemsets from A, B, C, E: AC 2, BC 2, BE 3, CE 2 frequent; AB 1, AE 1 dropped.
4. Step 3, 3-itemsets: prune ABC (AB infrequent), ABE (AB and AE infrequent) and ACE (AE infrequent) before counting; count BCE, whose pairs BC, BE, CE are all frequent: count 2, keep.
5. Frequent itemsets: A, B, C, E, AC, BC, BE, CE, BCE.
6. Rules: confidence = support(whole) divided by support(antecedent). For {A, C}: A gives C 2/2 = 100%, C gives A 2/3 = 66.7%.
7. For {B, E}: B gives E 3/3 = 100%, E gives B 100%.
8. For {B, C, E} (support 2): BC gives E 100%; CE gives B 100%; BE gives C, B gives CE, C gives BE, E gives BC each 66.7%.
9. Remaining rules from {B, C} and {C, E}: B gives C, C gives B, C gives E, E gives C, each 66.7%.
10. All 14 rules have confidence at least 50%, so all are strong.
11. At min_conf 80%: only A gives C, B gives E, E gives B, BC gives E, CE gives B remain.
12. Show the 14-row table with rule, support, confidence, and the Apriori steps as a short flow (Fig 4.11).
13. If asked as 5 + 5: (a) = points 1-5; (b) = points 6-12.

#### Q7. For the given data, compute two clusters using K-means clustering where the initial cluster centres are (1.0, 1.0) and (5.0, 7.0). Execute for two iterations. Data: R1 (1, 1), R2 (1.5, 2), R3 (3, 4), R4 (5, 7), R5 (3.5, 5), R6 (4.5, 5), R7 (3.5, 4.5). (7 marks, May 2025 Q6(b))

1. k = 2 clusters; Euclidean distance to each centre.
2. Iteration 1 distances: R1 to C1 0 and to C2 7.211; R2 1.118 and 6.103; R3 3.606 and 3.606 (tie, placed in C1); R4 7.211 and 0; R5 4.717 and 2.500; R6 5.315 and 2.062; R7 4.301 and 2.915.
3. Iteration 1 clusters: C1 = {R1, R2, R3}, C2 = {R4, R5, R6, R7}.
4. New centres after iteration 1: C1 = (1.83, 2.33), C2 = (4.125, 5.375).
5. Iteration 2 distances: R1 1.572 and 5.376; R2 0.471 and 4.276; R3 2.034 and 1.777; R4 5.640 and 1.846; R5 3.145 and 0.729; R6 3.771 and 0.530; R7 2.734 and 1.075.
6. Iteration 2 clusters: C1 = {R1, R2}, C2 = {R3, R4, R5, R6, R7}.
7. New centres after iteration 2: C1 = (1.25, 1.5), C2 = (3.9, 5.1).
8. Draw Fig 4.9 (the seven points with the two final centres).
9. Note the tie rule used for R3.
10. Algorithm steps in one line: assign, move centres to means, repeat.
11. If asked as 7 marks: points 1-9 with the two distance tables.

#### Q8. Explain clustering. Describe the hierarchical clustering method and differentiate clustering from classification. (15 marks, topic 4.4)

1. Definition: clustering is unsupervised; it divides unlabelled records into groups that are similar inside.
2. Hard and soft clustering.
3. Draw Fig 4.7 (clustering methods tree: partitioning, hierarchical, density-based, distribution, fuzzy).
4. k-means: definition, the objective WCSS, steps.
5. Draw Fig 4.8 (k-means flowchart).
6. Limitations of k-means: k must be given, initial centres matter, outliers, round groups only.
7. Hierarchical clustering: each point starts as its own cluster, the two closest are merged, the result is a tree; cut the tree for the number of clusters.
8. Draw Fig 4.10 (merge steps, then cut).
9. Other methods: DBSCAN (density, any shape), EM with GMM, fuzzy c-means, affinity propagation.
10. Applications: segmentation, cancer cell identification, search results, land use.
11. Clustering against classification: labels, output, quality check, examples (table).
12. If asked as 7.5 + 7.5: (a) = points 1-6; (b) = points 7-11 with the table.

#### Q9. Explain association rule mining with the measures support, confidence and lift, and explain collaborative filtering. (15 marks, topic 4.5)

1. Definition: association rule mining finds frequent patterns in transactions and writes rules "if A then B".
2. Market basket example: the 5-transaction table of the notes.
3. Support of X: count of transactions with X divided by N.
4. Confidence of X gives Y: support of X and Y divided by support of X.
5. Lift of X gives Y: confidence divided by support of Y; the three cases 1, above 1, below 1.
6. Computed values: Bread gives Milk: support 0.60, confidence 0.75, lift 0.9375; Diapers gives Beer: lift 1.25.
7. Apriori: count 1-itemsets, prune by support, build candidates, drop those with an infrequent subset, repeat, then rules.
8. Draw Fig 4.11 (Apriori flow).
9. Collaborative filtering: user-based and item-based, with the orange and apple idea.
10. Draw Fig 4.12 (the two kinds side by side).
11. Uses in marketing: store layout, catalogue design, cross marketing, add-on emails.
12. If asked as 7.5 + 7.5: (a) = points 1-8; (b) = points 9-11.

#### Q10. Explain graph analysis: degree centrality, shortest path and PageRank. Compute PageRank for two iterations on a 3-node graph with edges A to B, A to C, B to C and C to A (d = 0.85, start PR = 1). (15 marks, topic 4.6)

1. Definition: a graph has nodes and edges; graph analysis uses the link structure.
2. Terms: directed and undirected edges, degree, in-degree, out-degree, path.
3. Draw Fig 4.13 (the 3-node directed graph).
4. Degree centrality: edges at a node; C has in-degree 2.
5. Shortest path: fewest edges; from A to C it is one edge.
6. PageRank formula: $PR(A) = (1-d) + d\sum \frac{PR(T_i)}{C(T_i)}$, d = 0.85.
7. Iteration 1: PR(A) = 1.000, PR(B) = 0.575, PR(C) = 1.425.
8. Iteration 2 from the iteration 1 values: PR(A) = 1.361, PR(B) = 0.575, PR(C) = 1.064.
9. Interpretation: A ranks highest after two iterations because C, a high-scored node, links only to A.
10. Community detection: groups of nodes densely linked inside; draw Fig 4.14 with the three questions.
11. Tools: Pregel, Giraph, GraphX, Neo4j.
12. If asked as 7.5 + 7.5: (a) = points 1-5; (b) = points 6-11.

#### Q11. Explain the working of the following phases of MapReduce with an example: (i) Map phase (ii) Shuffle and sort phase (iii) Reducer phase.

1. Intro: MapReduce runs a job in phases that pass (key, value) pairs; the input is split and each split goes to one map task.
2. Map phase: the user's map function runs once per record and emits zero, one or many (key, value) pairs. Example: "deer bear river" gives (deer,1), (bear,1), (river,1).
3. Map phase, map output: the pairs are written to the map node's local disk, not to HDFS.
4. Shuffle and sort phase: the framework sends each key's pairs to one reducer (hash of key mod number of reducers), groups all values of a key, and sorts the keys.
5. Draw Fig 4.15 (word count with combiner and partitioner): the map column and the shuffle column with real pairs; the values for bear are [1,1], for car [1,1,1] (without a combiner).
6. Reducer phase: the reduce function gets (key, list of values) once per key and sums them. Example: bear = 1 + 1 = 2, car = 1 + 1 + 1 = 3, deer = 2, river = 2.
7. Output: the reducer writes (key, value) pairs to HDFS, one file per reducer. Final result for the three lines: (bear, 2), (car, 3), (deer, 2), (river, 2).
8. Optional combiner: a local reducer on the map node; for car it turns (car,1), (car,1) into (car,2) before the shuffle, so 9 mapper pairs become 8. It must not change the final answer.
9. Conclusion: the map phase spreads the work, the shuffle and sort phase groups the data by key, and the reducer phase aggregates each group.
10. If asked as 4 + 4: (a) = map phase, then shuffle and sort (points 1-5); (b) = reducer phase with the example and output (points 6-7).

#### Q12. Explain how data analysis tasks such as counting, searching, sorting and joins are written as MapReduce jobs. Name the role of the mapper, the combiner and the reducer in each.

1. Intro: an analysis task becomes a MapReduce job once the key and the value are chosen for each record.
2. Counting or summing: the mapper emits (item, 1) or (item, amount); the reducer sums each key; the combiner can be the same sum to cut network traffic.
3. Searching or filtering: a map-only job. The mapper writes only matching records; there is no reducer and no combiner.
4. Sorting: the mapper emits the field value as the key; an identity reducer writes the records out; the shuffle does the sort.
5. Joins: reduce-side join. The mapper tags each record with its source table and emits the join column as the key; the reducer pairs records of different tables that share the key.
6. Combiner rule: it helps only when the operation is associative and commutative. A mean fails: a combiner that outputs averages gives 4.5 instead of 4 for values 2, 4, 6 split as (2, 4) and (6).
7. Correct mean: the combiner emits (sum, count); the reducer computes total sum divided by total count.
8. Secondary sort: if values must arrive in order, use a composite key (for example sensor id and time), partition and group by the first part only.
9. Compression: the posting list stores d-gaps, and Golomb or gamma codes shrink them; compression trades CPU time for disk and network.
10. If asked as 7.5 + 7.5: (a) = counting, searching and sorting (points 1-4); (b) = joins, combiner rule and mean (points 5-7).

#### Q13. What is a MapReduce workflow? Explain chain and DAG workflows, JobControl, ChainMapper and ChainReducer, and Apache Oozie.

1. Definition: a set of MapReduce jobs where one job's output directory is the next job's input.
2. Why: one job makes one pass over the data; multi-step pipelines and iterative algorithms need several jobs.
3. Chain: jobs run one after another. Draw Fig 4.16 (three jobs in a chain with HDFS directories between them).
4. DAG: some jobs have no dependency and run in parallel; a job waits for all its parents. Draw Fig 4.17 (two parallel jobs feeding one job).
5. Driver program and counters: an ordinary program submits jobs in a loop, reads a counter (for example, nodes still at infinite distance) and stops when it is zero.
6. JobControl: a Hadoop class that holds jobs with their dependencies and submits each one after its parents succeed.
7. ChainMapper and ChainReducer: several mapper functions in one map task, or a reducer followed by mappers; no HDFS write between the steps.
8. Apache Oozie: a workflow is a DAG of action nodes (MapReduce, Hive, Pig, shell) and control nodes (start, end, fork, join, decision, kill). Draw Fig 4.18 (coordinator, workflow, action).
9. Coordinator: starts a workflow on a time schedule or when input data arrives.
10. Example: word count, then invert and sort by count, then a map-only filter for counts above 2; output 3 car.
11. If asked as 4 + 4: (a) = chain, DAG and driver (points 1-5); (b) = JobControl, ChainMapper and Oozie (points 6-9).

#### Q14. Explain the anatomy of a MapReduce job run on YARN, with a neat diagram.

1. Intro: five entities take part: client, YARN ResourceManager, YARN NodeManagers, the MapReduce application master, and HDFS.
2. Draw Fig 4.19 (five boxes with one role each) and Fig 4.20 (numbered arrows for the main steps).
3. Job submission: the client asks for a new application ID, checks the output directory, computes the input splits, copies the JAR, configuration and splits to HDFS, and calls submitApplication().
4. Job initialisation: the scheduler allocates a container; the NodeManager launches the MRAppMaster; it creates the task objects, one map task per split, and the reduce tasks set by mapreduce.job.reduces.
5. Uber task: a small job may run completely inside the application master's JVM.
6. Task assignment: map requests come first; reduce requests are made after 5 percent of maps finish (10 maps of 200).
7. Task execution: the container is started through the NodeManager; YarnChild runs in its own JVM, localises the resources, and runs the map or reduce task.
8. Progress and completion: the client polls once per second; the application master marks the job complete and cleans up.
9. Shuffle and sort inside the run: spill, sort and merge on the map side; copy and merge on the reduce side (Fig 4.21).
10. Failures: a task is retried up to 4 times; a lost NodeManager's map output must be rerun; the application master and the ResourceManager failures are recovered.
11. If asked as 7.5 + 7.5: (a) = submission, initialisation and task assignment (points 1-6); (b) = task execution, progress, completion and failures (points 7-10).

#### Q15. Describe classic MapReduce (MapReduce 1): its architecture, job run and failures. Compare it with YARN.

1. Definition: one JobTracker schedules and monitors all jobs; TaskTrackers run tasks in fixed map and reduce slots.
2. Draw Fig 4.23 (JobTracker at the root, two TaskTrackers, a child JVM under each).
3. JobTracker: accepts jobs, splits them into tasks, assigns tasks to free slots, tracks progress.
4. TaskTracker: a worker with fixed slots; each task runs in its own child JVM.
5. Job run: submission, job creation and queueing, heartbeat from a TaskTracker, task reply, task start, progress up the chain, completion. Draw Fig 4.24 (seven steps, top to bottom).
6. Example: 10 nodes with 2 map slots each give 20 concurrent maps; 100 splits need 5 waves.
7. Failures: task failure is retried up to 4 times; TaskTracker failure makes the JobTracker rerun its tasks elsewhere; JobTracker failure makes all running jobs fail (Fig 4.25).
8. Limits: the JobTracker does all scheduling and monitoring, so it is a bottleneck; fixed slots leave capacity unused.
9. YARN: the ResourceManager handles resources, one application master per job handles the job, and containers replace fixed slots.
10. If asked as 7.5 + 7.5: (a) = architecture, job run and example (points 1-6); (b) = failures, limits and comparison with YARN (points 7-9).

↑ top
