BCD-301-V · BCA SEMESTER V

# Data Acquisition, Analysis & Visualization

Full syllabus notes · Units I–IV · every syllabus topic, with diagrams you can draw in the exam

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

Big data is data too big, too fast or too messy for one ordinary database server to store and analyse in reasonable time. (itna data ki ek normal DB machine haath khade kar de)

> **Definition: Big data** refers to data sets whose volume, velocity and variety exceed the capacity of traditional database systems to capture, store, manage and analyse them, and which therefore need new, distributed and cost-effective forms of processing to extract insight and support decisions.

**Fig 1.1 · Evolution of data management leading to big data**

Diagram labels: Flat files | 1960s | RDBMS | 1970s onward | Data warehouse | 1990s | Hadoop / NoSQL | 2006 onward | Cloud + data lakes | 2010s onward

Draw it: five boxes joined by arrows in order, a decade under each.

**Evolution** (the stages drawn in Fig 1.1):

  - **File systems** — data kept in ordinary flat files, no query language.
  - **Relational databases** — Codd's relational model, 1970: tables and SQL.
  - **Data warehouses** — historical data gathered for reporting.
  - **Web-scale data** — search engines and social media outgrow a single server.
  - **Google's papers** — GFS (2003) and MapReduce (2004) show the distributed answer.
  - **Hadoop** — open-source implementation, 2006.
  - **NoSQL, Spark and cloud platforms** — today's stack.
- The term "3 Vs" (volume, velocity, variety) is usually traced to **Doug Laney**'s 2001 META Group note; later authors added more Vs.

**Why traditional RDBMS fails** at this scale:

  - **Scale-up only**: an RDBMS mostly grows by buying a bigger server; cost rises steeply and there is a hardware ceiling. (badi machine ki bhi limit hai)
  - **Fixed schema** (schema-on-write): table structure must be designed before loading; JSON, logs, images and video do not fit rows and columns.
  - **Speed**: continuous streams (clicks, sensor readings) arrive faster than row-by-row inserts and joins can keep up.
  - **Cost**: licensed database software plus high-end storage for petabytes is expensive.
  - **Single point of failure**: one large server failing stops everything.
- **Big data approach**: split data across many cheap (commodity) machines, move the computation to where data sits, store raw data first and decide structure later (schema-on-read).

| Point | Traditional data | Big data |
|---|---|---|
| Size | Gigabytes to a few terabytes | Terabytes to petabytes and beyond |
| Structure | Mostly structured (tables) | Structured + semi-structured + unstructured |
| Schema | Schema-on-write, fixed | Often schema-on-read, flexible |
| Architecture | Centralised, scale-up | Distributed, scale-out |
| Processing | Mostly batch SQL on one server | Parallel batch and real-time streaming |
| Hardware | High-end servers | Clusters of commodity machines |

> **Common mistake:** "Big data" is not only about size. A small but very fast stream, or data in many mixed formats, is also a big-data problem.

#### Big Data driving factors

- **Everything went online**: the web, e-commerce and now **smart/IoT objects** mean almost every action (a click, a swipe, a sensor reading) leaves a digital trace. (har cheez ab online, har cheez data chhod rahi hai)
- More kinds of sources add data every year: social media, sensor networks, digital images/video, cell phones, purchase/transaction records, web logs, medical records, archives, military/surveillance systems, e-commerce, and large scientific research projects.
- Early-2010s industry studies (e.g. IDC's "Digital Universe" reports) projected global data volume to grow many-fold through 2020 — figures like "tens of zettabytes" and "hundreds of times growth since 2005" are widely quoted in big-data tutorials. Treat these as order-of-magnitude illustrations of Volume, not numbers to reproduce precisely: different reports quote different exact figures, and none of them are current any more.

#### Advantages of Big Data

**Fig 1.2 · Advantages of Big Data**

Diagram labels: Decisions | data-driven, not guesswork | Cost | commodity hardware, open source | Fraud | catches unusual patterns fast | Productivity | quick overview of huge data | Service | personalised offers | Agility | faster response than competitors

Draw it: six boxes in a 3×2 grid, one advantage word per box.

- **Better decision-making**: more usable data means business decisions based on evidence rather than guesswork.
- **Reduced cost** of business processes: distributed storage/processing on commodity hardware plus open-source tools cut infrastructure spend versus scaling up one large server.
- **Fraud detection**: models trained on transaction history flag anomalies (an impossible travel pattern on a card, an odd purchase time) faster than manual review.
- **Increased productivity**: analysts and data scientists get a quick, tool-assisted overview of large data instead of sifting through it by hand.
- **Improved customer service**: data from social media, email and CRM systems exposes customer pain points, enabling targeted, personalised offers.
- **Increased agility**: insight ahead of competitors lets a business adjust products, communication and strategy faster.

#### Disadvantages / challenges of Big Data

- **Lack of talent**: skilled big-data engineers and data scientists are scarce, so hiring is slow and expensive, especially for smaller companies.
- **Security risks**: large pooled data sets attract attackers; a breach can leak sensitive information and damage trust.
- **Compliance**: personal/confidential data must be stored, handled and processed to government and industry rules, which gets harder to manage as volume grows.

> **Mnemonic** Advantages **D-C-F-P-S-A**: **D**ecisions, **C**ost, **F**raud, **P**roductivity, **S**ervice, **A**gility. Disadvantages **T-S-C**: **T**alent, **S**ecurity, **C**ompliance.

> **Quick recall** Big data = data beyond traditional DB capacity (volume/velocity/variety). RDBMS fails due to scale-up limits, fixed schema, speed and cost.

### 1.2 Characteristics of Big Data (the Vs)

Big data is described by its "Vs": started as 3 Vs, most textbooks now teach 5 Vs.

> **Definition:** The **characteristics of big data** are the properties that distinguish it from traditional data, commonly summarised as the 5 Vs: Volume, Velocity, Variety, Veracity and Value.

**Fig 1.3 · The 5 Vs of big data**

Diagram labels: Big Data | Volume | size | Velocity | speed | Variety | formats | Veracity | trust / quality | Value | usefulness

Draw it: an oval "Big Data" in the centre, five boxes around it like a star, one V in each.

- **Volume**: the sheer amount of data, measured in terabytes (TB), petabytes (PB), exabytes (EB). Example: years of transaction records of a bank. (kitna zyada)
- **Velocity**: the speed at which data is generated and must be processed, from batch (daily) to near real-time (every second). Example: UPI payments being checked for fraud as they happen. (kitni tezi se)
- **Variety**: different forms of data: structured tables, semi-structured JSON/XML, unstructured text, images, audio, video. (kitne prakar ka)
- **Veracity**: trustworthiness and quality: noise, missing values, duplicates, fake reviews, sensor errors. (kitna sach)
- **Value**: the business or social benefit extracted; data that gives no insight is only a storage cost. (kitne kaam ka)
- Value is often judged by whether a big-data initiative shows a positive **Return on Investment (ROI)** — insight that does not improve decisions or revenue does not justify the storage/processing cost.
- **Extensions** some books add: **Variability** (meaning or flow rate of data changes over time, e.g. seasonal sale spikes, a word changing sense) and **Visualization** (presenting huge data so humans can understand it). Some texts also list Validity or Volatility.

| V | Question it answers | Everyday example |
|---|---|---|
| Volume | How much? | Photos stored by a social media app |
| Velocity | How fast? | Live cricket-score and click streams |
| Variety | What kinds? | Order table + review text + product images |
| Veracity | Can we trust it? | GPS points that jump due to weak signal |
| Value | Is it worth it? | Recommendations that increase sales |

> **Example** Veracity problem in a small data table:

> One row shows age = −5 and a blank city field

> A negative age is impossible, and the missing city cannot be used for location analysis

> Low veracity → conclusions drawn from this row cannot be trusted until the data is cleaned

> **Mnemonic** In order: **S**ize (Volume) · **S**peed (Velocity) · **S**orts (Variety) · **S**ach (Veracity) · **S**ona (Value). Five S words → five Vs in the same order.

> **Common mistake:** Veracity is about *accuracy/quality*, not size; Variability is about *change over time*, not about many formats (that is Variety).

> **Quick recall** 3 Vs (Laney) → 5 Vs: Volume, Velocity, Variety, Veracity, Value; + Variability, Visualization.

### 1.3 Types of Big Data

Data comes in three shapes: neat tables, tagged text, and a free-form pile. (table, tag wala, aur bikhra hua)

> **Definition:** Based on organisation, big data is classified as **structured** (fixed schema, rows and columns), **semi-structured** (self-describing tags or keys but no rigid schema) and **unstructured** (no predefined data model).

**Fig 1.4 · Classification of big data by structure**

Diagram labels: Big data types | Structured | RDBMS tables | Spreadsheets | Semi-structured | JSON / XML | Email headers | Unstructured | Text documents | Images, video

Draw it: root box, three child boxes, two example boxes under each.

- **Structured**: predefined schema, stored in rows/columns, easy to query with SQL. Examples: bank account table, student marks sheet, IRCTC booking records.
- **Semi-structured**: no fixed table schema, but tags/keys mark the fields, so it is self-describing. Examples: JSON from an API, XML files, email (header fields + free body), web server logs.
- **Unstructured**: no data model; needs special processing (text mining, image/speech analysis). Examples: WhatsApp messages, YouTube videos, CCTV footage, PDFs, call recordings.
- Many books note that **unstructured data** forms the largest share of today's data; the exact percentage quoted varies by source.
- Some sources put this as high as **~80%** of an organisation's data being unstructured — a widely repeated estimate useful for a sense of scale, not a number to cite as an exact measurement.

| Point | Structured | Semi-structured | Unstructured |
|---|---|---|---|
| Schema | Fixed, before storing | Flexible, inside the data (tags/keys) | None |
| Storage | RDBMS, data warehouse | Document DBs, XML/JSON files | HDFS, data lakes, object stores |
| Querying | Easy (SQL) | Moderate (XPath, JSON queries) | Hard (text/image analytics) |
| Scalability | Harder | Better | Very high |
| Example | Employee table | JSON order record | Product review video |

> **Example** One online order, three types:

> Structured → orders table row: (order_id=501, amount=499, date=2024-05-10)

> Semi-structured → {"order_id": 501, "items": [{"sku": "B12", "qty": 2}]}

> Unstructured → customer's photo of a damaged parcel + review text

> Same business event, three data types

> **Mnemonic T**able · **T**agged · **P**ile → Structured · Semi-structured · Unstructured.

> **Quick recall** Structured = fixed schema (SQL tables); Semi = tags/keys (JSON, XML); Unstructured = no model (text, image, video).

### 1.4 Sources of Big Data

Data is produced by people, by machines, and by the business systems of organisations.

> **Definition: Sources of big data** are the origins from which large data sets are generated; they are broadly grouped as human-generated, machine-generated and organisation (transactional) data.

**Fig 1.5 · Three families of big data sources**

Diagram labels: Sources of big data | Human-generated | Social media | Emails, reviews | Machine-generated | IoT sensors | Web / server logs | GPS, satellites | Organisational | Transactions | ERP / CRM

Draw it: root box, three category boxes, 2-3 example boxes under each.

- **Human-generated** (social data): posts, likes, comments, tweets, photos, videos, emails, blogs, product reviews, search queries. Mostly unstructured.
- **Machine-generated** (sensor data): IoT devices, smart meters, CCTV, GPS in cabs, satellite imagery, RFID tags, and **logs** written by web servers and apps (clickstreams). High velocity.
- Modern connected consumer electronics — **smart TVs**, wearables, connected cars — are further examples of machine-generated sources, alongside IoT sensors, CCTV and GPS.
- **Organisational / transactional**: sales, billing, banking and UPI transactions, stock trades, ERP (inventory, HR) and CRM (customer) records. Mostly structured.
- Other named sources in books: **public/open data** (government portals such as data.gov.in, census), scientific data (genomics, telescopes), healthcare records, mobile call detail records (CDRs).
- The notes also name **archives** and **military/surveillance** data among machine/organisational sources, and **public records** alongside open government data — all still fit the Human / Machine / Organisation grouping above.
- Also split as **internal** (inside the company: ERP, logs) vs **external** (outside: social media, open data, purchased data).

| Source | Typical type | Typical V stressed | Example |
|---|---|---|---|
| Social media | Unstructured / semi | Variety, Volume | Instagram posts |
| IoT / sensors | Semi-structured | Velocity | Smart electricity meter readings |
| Web logs | Semi-structured | Volume, Velocity | Clickstream of a shopping site |
| Transactions | Structured | Volume, Veracity | Bank / UPI payment records |

> **Mnemonic H-M-O**: **H**umans, **M**achines, **O**rganisations.

> **Quick recall** Human (social, email) · Machine (sensors, IoT, logs, GPS) · Organisation (transactions, ERP/CRM) · plus open/public data.

### 1.5 Examples and applications of Big Data

Anywhere lots of data meets a decision, big data analytics is used.

> **Definition: Big data applications** are uses of large-scale data collection and analysis to improve decisions, predict outcomes or automate processes in a domain such as retail, banking, healthcare or transport.

**Fig 1.6 · Application areas of big data**

Diagram labels: E-commerce | recommendations, dynamic pricing | Banking | fraud detection, credit scoring | Healthcare | patient records, disease trends | Transport | route optimisation, ETA prediction | Telecom | network load, churn prediction | Government | census, tax analytics, smart cities

Draw it: a 3 × 2 grid of boxes, domain name on top, one use below.

- **Retail / e-commerce**: "customers who bought this also bought" recommendations from purchase and browsing history.
- **Banking and payments**: flag unusual transactions (location, amount, time) in near real time.
- **Healthcare**: analyse electronic health records and medical images; track outbreaks.
- **Transport and delivery**: GPS data from vehicles to estimate arrival times and plan routes (cab and food-delivery apps).
- **Media and entertainment**: streaming services suggest shows from viewing history.
- **Social media**: sentiment analysis of posts about a brand, film or election.
- **Manufacturing / IoT**: predictive maintenance from machine sensor readings.
- **Weather and science**: forecasting from satellite and sensor data.

> **Example** Fraud check on a card payment:

> Input: card used in Delhi at 10:00, then in another country at 10:05

> Rule / model compares with past behaviour (Velocity + Volume of history)

> Physically impossible travel → transaction held, SMS sent to customer

> Decision in seconds from streaming + historical data

#### Applications by sector (a closer look)

**Fig 1.7 · Ten sector-wise applications of big data**

Diagram labels: Education | personalised learning, career prediction | Healthcare | early diagnosis, outbreak prediction | Government | welfare targeting, cyber-security | Media | content recommendation | Weather | forecasting, disaster study | Transport | route and traffic planning | Banking | anti-money-laundering | Marketing | targeted digital campaigns | Business insight | trend and behaviour analysis | Space | mission simulation

Draw it: a 4-wide grid of ten boxes, sector name bold on top, one use underneath.

- **Education**: customised/dynamic learning programs built from each student's own learning history, course material reframed from real-time monitoring, improved grading systems, and career prediction from a student's full academic record — e.g. the notes cite the University of Alabama, a large public university, using analytics on student data to guide recruitment and retention instead of relying on manual review.
- **Healthcare**: lower treatment cost by cutting unnecessary diagnosis, predicting outbreaks of epidemics, catching preventable diseases earlier, and evidence-based medicine drawn from past case outcomes — e.g. a wearable such as the Apple Watch can feed real-time health data into a patient's electronic health record.
- **Government**: welfare schemes targeted through faster, more informed policy decisions, identifying areas needing urgent attention, tracking agriculture/land/livestock records, and tackling national challenges such as unemployment, terrorism and energy-resource exploration; also **cyber-security** — fraud/deceit recognition and catching tax evaders — e.g. the US Food and Drug Administration (FDA) analyses data to look for patterns behind food-borne illness outbreaks.
- **Media and entertainment**: predicting what audiences want, on-demand content scheduling, insight mined from customer reviews, and effective ad targeting — e.g. Spotify builds its music recommendations from each listener's own play history across its user base.
- **Weather**: sensor and satellite data feed weather forecasting, the study of global warming, understanding natural-disaster patterns, preparing for crises, and predicting usable-water availability.
- **Transportation**: route planning, real-time congestion/traffic control, and flagging accident-prone stretches to improve safety — e.g. Uber analyses driver, vehicle and trip data to predict demand, position drivers and set fares.
- **Banking**: anti-money-laundering and fraud-analytics software (e.g. SAS AML) scans transactions for suspicious patterns for banks and credit unions.
- **Marketing**: the shift from surveys and mass advertising to **digital marketing**, where purchase and browsing data drives targeted campaigns — e.g. Amazon studies purchase and payment patterns across its customers to design offers.
- **Business insights**: a large share of the data organisations collect is unstructured or never analysed (often quoted as roughly 60%, varies by source); mining it supports decisions on profit, customer satisfaction and product development — e.g. Netflix studies viewing behaviour to decide what to recommend or commission.
- **Space**: agencies mine data from satellites, probes and rovers to simulate flight paths and mission conditions before a launch — e.g. NASA uses data from Mars rovers and orbiters this way.

> **Quick recall** Retail (recommendations), banking (fraud), healthcare (records), transport (routes/ETA), telecom (churn), government (census, smart city) · plus education, media, weather, marketing, business insights, space.

### 1.6 Big Data technologies

No single tool does it all; big data systems are a stack of layers, each with its own tools.

> **Definition: Big data technologies** are the software frameworks and platforms used to ingest, store, process, analyse and visualise very large and diverse data sets, typically on distributed clusters.

**Fig 1.8 · Big data technology landscape as layers**

Diagram labels: Visualisation | Tableau, Power BI, dashboards | Analytics / query | Hive, Pig, Spark SQL, ML libraries | Batch processing | MapReduce, Spark | Stream processing | Spark Streaming, Flink, Storm | Distributed storage | HDFS, cloud object store | NoSQL databases | HBase, Cassandra, MongoDB | Ingestion | Sqoop, Flume, Kafka | Data sources | apps, sensors, logs, RDBMS

Draw it: six stacked rectangles bottom-up (sources, ingestion, storage | NoSQL, batch | stream, analytics, visualisation).

- **Ingestion**: bring data in. Sqoop (bulk RDBMS ↔ Hadoop), Flume (log collection), Kafka (event streaming).
- **Storage**: HDFS (distributed file system), cloud object storage (e.g. Amazon S3), data lakes.
- **NoSQL databases**: flexible-schema, scale-out stores: HBase, Cassandra, MongoDB, Redis, Neo4j.
- **Batch processing**: process stored data in large chunks: Hadoop MapReduce, Apache Spark.
- **Streaming (real-time)**: process data as it arrives: Kafka Streams, Spark Streaming, Apache Flink, Apache Storm.
- **Analytics**: SQL-on-Hadoop (Hive, Impala), scripting (Pig), machine learning (Spark MLlib), languages R and Python.
- **Visualisation**: Tableau, Power BI, Python/R plotting libraries.
- **Cloud platforms** package these as managed services (AWS, Microsoft Azure, Google Cloud).
- **Implementation languages**: Hadoop's core is written in **Java**; MapReduce jobs are most naturally written in Java, but Hadoop Streaming lets a mapper/reducer be written in **Python** (or any language that reads stdin/writes stdout), and Hadoop Pipes gives a native **C++** API — R is used mainly at the analytics/ML layer, not to write the core framework.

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

Data from many systems in many formats must be combined into one consistent view before it can be analysed. (alag-alag jagah ka data ek jagah, ek format mein)

> **Definition: Data integration** is the process of combining data from heterogeneous sources (different formats, schemas and systems) into a unified, consistent and usable view for analysis.

**Fig 1.9 · ETL integration pipeline**

Diagram labels: Sources | DB, files, APIs, logs | Extract | Transform | clean, map, join | Load | Data warehouse | → BI reports

Draw it: five boxes in a row: Sources → Extract → Transform → Load → Warehouse.

**Fig 1.10 · ELT pipeline into a data lake**

Diagram labels: Sources | Extract | Load | raw, as-is | Data lake | schema-on-read | Transform | when queried

Draw it: same row as Fig 1.9 but swap order: Extract → Load → Lake → Transform.

**Challenges** of integrating diverse data:

  - **Heterogeneous formats**: CSV, JSON, XML, tables, images.
  - **Schema mismatch**: `cust_id` in one system, `customerNo` in another; different units (INR vs USD, dd-mm vs mm-dd dates).
  - **Data quality** (veracity): duplicates, missing and conflicting values.
  - **Volume and velocity**: batch and streaming data must be combined.
  - **Semantic conflicts**: same word, different meaning ("customer" = buyer vs account holder).
  - **Security and privacy** when data leaves its original system.
- **Schema mapping**: define how each source field corresponds to a field in the target schema (e.g. `cust_id` → `customer_id`), including type and unit conversions.
- **Entity resolution** (record linkage): decide that "R. Sharma, Pune" and "Rahul Sharma, Pune" are the same customer.
- **ETL** (Extract, Transform, Load): transform on a staging server before loading; suits data warehouses with a fixed schema.
- **ELT** (Extract, Load, Transform): load raw data first, transform inside the powerful target (Hadoop, cloud warehouse); suits big data.
- Other approaches: **data virtualisation / federation** (query sources in place without copying), **change data capture** (move only changed rows), streaming integration with Kafka.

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

> **Example** Schema mapping two sources into one customer table:

> Source A (CRM, CSV): cust_id, full_name, city

> Source B (App, JSON): {"customerNo":..., "name":..., "location": {"city":...}}

> Mapping: cust_id, customerNo → customer_id; full_name, name → name; city, location.city → city

> Then remove duplicates where the same person appears in both

> Unified table: customer_id | name | city

> **Mnemonic** ETL = "Tidy then Load" (warehouse). ELT = "Load then Tidy" (lake).

> **Common mistake:** ETL and ELT have the same three steps; only the position of Transform differs, and with it the place where transformation happens.

> **Quick recall** Integration = combine heterogeneous data into one view; challenges: format, schema, quality, speed; methods: ETL, ELT, schema mapping; warehouse (schema-on-write) vs lake (schema-on-read).

### 1.8 Introduction to Hadoop

Hadoop lets a cluster of cheap computers store and process huge data together, as if it were one big machine. (bahut saari sasti machines milkar ek badi machine)

> **Definition: Apache Hadoop** is an open-source Java-based framework for distributed storage and distributed processing of very large data sets across clusters of commodity hardware, using simple programming models, and designed to detect and handle failures at the software level.

**Fig 1.11 · Core components of Hadoop (Hadoop 2.x / 3.x)**

Diagram labels: Applications | MapReduce, Spark, Hive, Pig... | YARN | resource management + job scheduling | HDFS | distributed storage | Hadoop Common | shared Java libraries and utilities

Draw it: four stacked boxes, top to bottom: Applications, YARN, HDFS, Common.

- **History**: created by Doug Cutting and Mike Cafarella out of the Nutch web-search project, based on Google's GFS (2003) and MapReduce (2004) papers; became a separate project in 2006 and an Apache top-level project in 2008. Named after a toy elephant belonging to Cutting's son.
- **Core modules**: **Hadoop Common** (libraries), **HDFS** (storage), **YARN** (resources, added in Hadoop 2), **MapReduce** (processing model).
- **Key idea: data locality**: send the program to the nodes where the data blocks already are, instead of moving terabytes over the network. (data ke paas code bhejo)
- **Master–slave** design: a master keeps metadata and schedules work, many slave (worker) nodes store data and run tasks.
- **Real-world adoption**: well-known users include Facebook, Yahoo, Netflix and eBay; vendors and integrators such as Microsoft, IBM, Intel, MapR, Cloudera and Hortonworks built products and distributions around Hadoop.

**Fig 1.12 · The four core components of Hadoop architecture**

Diagram labels: MapReduce | distributed processing (Map + Reduce) | HDFS | distributed storage in blocks | YARN | resource management + scheduling | Common | shared Java libraries/utilities

Draw it: a row of four boxes, one component name and its one-line role in each.

#### Features / advantages

- **Scalable**: add nodes to grow storage and compute (scale-out).
- **Fault tolerant**: blocks are replicated (default 3 copies); failed tasks are re-run on another node.
- **Cost-effective**: runs on commodity hardware; open source (Apache License 2.0).
- **Flexible**: stores any data type without a schema up front.
- **High throughput**: parallel processing of large batches.

#### Limitations

- **Small files problem**: every file and block is metadata in NameNode memory, so millions of tiny files overload it.
- **Batch-oriented**: MapReduce is not suited to low-latency, interactive or real-time queries.
- **Slow for iterative jobs** (machine learning, graph algorithms) because MapReduce writes intermediate data to disk; Spark addresses this with in-memory processing.
- **Complex to program and manage**: low-level Java MapReduce code; many moving parts.
- **Security** was minimal by default in early versions (Kerberos integration added later).
- In Hadoop 1.x the NameNode was a **single point of failure**; Hadoop 2 added NameNode High Availability.

#### Uses of Hadoop

- **Analytics and big data**: research, production data processing and analytics that need to process terabytes to petabytes of data.
- **Data storage and archiving**: low-cost storage on commodity hardware for transactions, clickstreams, sensor/machine data.
- **Data lakes**: complements a data lake by storing large amounts of raw, unrefined data without preprocessing.
- **Marketing analytics**: storing and analysing customer relationship management (CRM) data.
- **Risk management**: banks, insurers and other financial firms build risk-analysis and risk-management models on Hadoop.
- **AI and machine learning**: processes data and runs model-training workloads for machine learning applications.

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

HDFS cuts a huge file into big blocks and keeps 3 copies of each block on different machines.

> **Definition: HDFS** is Hadoop's distributed file system that stores very large files as fixed-size blocks across many DataNodes, replicating each block for fault tolerance, and is designed for write-once, read-many, high-throughput streaming access.

**Fig 1.14 · HDFS architecture: NameNode, DataNodes, racks and 3 replicas of blocks B1, B2**

Diagram labels: HDFS Client | NameNode | metadata: file → blocks | Secondary NN | checkpoint | metadata | heartbeat + block report | Rack 1 | Rack 2 | DataNode 1 | DataNode 2 | DataNode 3 | DataNode 4 | B1 | B2 | data I/O

Draw it: NameNode box on top (Client left, Secondary NN right), two dashed racks below with 2 DataNodes each, write B1/B2 inside so each block appears 3 times.

- **NameNode** (master): stores the **metadata**: namespace (directory tree), file → block list, block → DataNode locations, permissions. It does not store the actual data. (register rakhta hai, maal nahi)
- **DataNode** (slave): stores the actual blocks on local disk, serves read/write requests, and sends a **heartbeat** (every 3 s by default) and periodic **block reports** to the NameNode. A cluster may have anywhere from a handful of DataNodes up to 500 or more; more DataNodes means more storage and more parallel I/O.
- **Secondary NameNode**: periodically merges the edit log into the fsimage (checkpointing) so the NameNode restarts faster. It is **not** a hot standby. In HA setups a **Standby NameNode** does this job.
- **Block**: a file is split into fixed-size blocks; default **128 MB** in Hadoop 2.x/3.x (64 MB in 1.x), configurable via `dfs.blocksize`. The last block holds only the remaining bytes, so it can be smaller.
- **Replication factor**: default **3** (`dfs.replication`). Rack-aware default placement: 1st replica on the writer's node (or a random node), 2nd on a node in a different rack, 3rd on a different node in the same rack as the 2nd. A **rack** is simply the physical group of nodes (commonly on the order of 30–40 machines) sharing one network switch; choosing the closest rack for a read/write cuts network traffic.
- If a DataNode stops sending heartbeats, the NameNode marks it dead and **re-replicates** its blocks from surviving copies.
- **Write-once, read-many**: files can be appended but not edited in the middle; good for large sequential reads, poor for random updates.
- Hadoop 3 adds optional **erasure coding**, which gives fault tolerance with less storage overhead than 3× replication.
- **fsimage and edit log**: the NameNode keeps its metadata in two files. The **fsimage** is a complete snapshot of the namespace at one point in time; the **edit log** is an append-only record of every change (create, rename, append,...) since that snapshot. On restart the NameNode reloads the fsimage and replays the edit log to rebuild its current state, instead of writing a brand-new snapshot on every single change.
- The Secondary NameNode periodically pulls the edit log over RPC and merges it into its own copy of the fsimage (this is exactly what "checkpointing" means), so a restarted NameNode has a shorter edit log to replay and recovers faster — but, as above, it still cannot take over automatically the way a Standby NameNode in HA mode can.
- Because the NameNode keeps this state in memory, production clusters typically also persist it to **two local disks** (in case one disk fails) and to an **NFS-mounted volume** (in case the whole machine fails).

**Terms:**

  - **Heartbeat** — the signal a DataNode sends the NameNode at regular intervals; missing heartbeats mark it dead.
  - **Balancing** — after a DataNode dies its blocks become under-replicated, so the NameNode signals DataNodes holding surviving copies to replicate them elsewhere, restoring even distribution.
  - **Replication** — the copying itself is carried out by the DataNodes, not the NameNode.
  - **Rule** — no two replicas of the same block are ever placed on the same DataNode.

**Fig 1.15 · How the NameNode rebuilds its state from fsimage + edit log**

Diagram labels: NameNode restart | Load last fsimage | snapshot of metadata | Replay edit log | every change since that snapshot | Current namespace in memory

Draw it: three boxes top to bottom (oval, box, highlighted box, oval) joined by arrows.

**Fig 1.16 · A 500 MB file split into HDFS blocks (block size 128 MB)**

Diagram labels: Block 1 | 128 MB | Block 2 | Block 3 | Block 4 | 116 MB (last)

Draw it: four equal boxes in a row, the last one labelled with the leftover size.

> **Example** A 500 MB file, block size 128 MB, replication factor 3:

> Number of blocks = ceil(500 / 128) = ceil(3.906...) = 4

> Block sizes = 128 + 128 + 128 + (500 − 3 × 128) = 128, 128, 128, 116 MB

> Block replicas stored = 4 × 3 = 12

> Raw disk used = 500 × 3 = 1500 MB (the last block uses only 116 MB per copy, not 128)

> 4 blocks, 12 replicas, 1500 MB raw storage

#### Features of HDFS

- **Distributed data storage** across many DataNodes rather than one machine.
- **Blocks reduce seek time**: splitting a huge file into fixed blocks makes parallel reads/writes far faster than seeking through one giant file on a single disk.
- **High availability**: the same block sits on multiple DataNodes, so data stays reachable even if one copy is unreachable.
- **High reliability**: even if several DataNodes go down at once, work can continue as long as one replica of each block survives.
- **High fault tolerance**: lost blocks are automatically re-replicated from surviving copies.

#### Limitations of HDFS

- **Low-latency data access**: HDFS is built for high-throughput streaming reads, not millisecond-level random access, so it suits batch jobs poorly suited to interactive, low-latency lookups.
- **Small file problem**: lots of small files mean lots of seeks between DataNodes to fetch each one, which is a very inefficient access pattern (and, as covered under Hadoop's limitations, it also bloats NameNode memory since every file/block is metadata there).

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

MapReduce breaks one big job into many small parallel jobs (Map), then combines their answers (Reduce). (kaam baanto, phir jodo)

> **Definition: MapReduce** is a programming model and processing engine for parallel, distributed batch processing of large data sets, in which a **map** function converts input records into intermediate key–value pairs and a **reduce** function aggregates all values that share the same key.

**Fig 1.17 · Phases of a MapReduce job**

Diagram labels: Input file in HDFS | Input splits | one map task per split | Map | record → (key, value) | Shuffle and sort | group values by key | Reduce | (key, [values]) → result | Output files in HDFS

Draw it: six boxes top to bottom with arrows; ovals for first and last.

- **Input split**: logical chunk of input (usually one HDFS block); a **RecordReader** turns it into (key, value) records, e.g. (byte offset, line). Its job is purely to hand the Map function well-formed records — the key here is positional information, the value is the actual data.
- **Map phase**: user's map function runs on each record in parallel on many nodes, producing intermediate (key, value) pairs. Map output is written to the node's **local disk**, not to HDFS. A map function may emit zero, one or many pairs per input record.
- **Combiner** (optional): a "mini-reducer" on the map side that pre-aggregates to cut network transfer.
- **Partitioner**: decides which reducer gets each key (default: hash of key mod number of reducers), commonly written as `partition = key.hashCode() % numReduceTasks`.
- **Shuffle and sort**: framework transfers map outputs to reducers and sorts/groups them so each key arrives with a list of all its values. Shuffling can start as soon as some map tasks finish — it does not wait for every mapper to complete, which is part of why the pipeline overlaps rather than running fully sequentially.
- **Reduce phase**: user's reduce function processes (key, list of values) and writes the final output to HDFS.
- **OutputFormat**: once the reducer is done, a **RecordWriter** writes each final (key, value) pair to the output file, one record per line, key and value separated by whitespace.
- Formally: `map: (k1, v1) → list(k2, v2)`, `reduce: (k2, list(v2)) → list(k3, v3)`.

**Fig 1.18 · Word count with MapReduce**

Diagram labels: Split | Map | Shuffle and sort | Reduce | deer bear river | car car river | deer car bear | (deer,1) | (bear,1) | (river,1) | (car,1) | bear → [1,1] | car → [1,1,1] | deer → [1,1] | river → [1,1] | (bear, 2) | (car, 3) | (deer, 2) | (river, 2)

Draw it: four columns (Split, Map, Shuffle and sort, Reduce); 3 small boxes in the first two, one tall box in the last two, arrows left to right.

> **Example** Word count for the three lines "deer bear river", "car car river", "deer car bear":

> Map emits (word, 1) for every word → 9 pairs in total

> Shuffle/sort groups: bear→[1,1], car→[1,1,1], deer→[1,1], river→[1,1]

> Reduce sums each list: bear = 1+1 = 2, car = 1+1+1 = 3, deer = 2, river = 2

> (bear,2) (car,3) (deer,2) (river,2)

```java
// pseudocode
map(key = offset, value = line):
    for each word w in line:
        emit(w, 1)

reduce(key = word, values = [1, 1,...]):
    emit(word, sum(values))
```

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

YARN is Hadoop's "operating system": it hands out CPU and memory on the cluster to whichever application needs them.

> **Definition: YARN** (Yet Another Resource Negotiator), introduced in Hadoop 2, is the cluster resource-management layer that separates resource management and job scheduling from data processing, allowing multiple processing engines (MapReduce, Spark, etc.) to share one Hadoop cluster.

**Fig 1.19 · YARN architecture**

Diagram labels: Client | ResourceManager | Scheduler + AppsManager | submit job | heartbeat / status | resource request | NodeManager 1 | App Master | Container | NodeManager 2

Draw it: ResourceManager box on top with Client on its left; two big NodeManager boxes below, each holding two small boxes (App Master / Containers); dashed arrows RM ↔ NMs.

- **ResourceManager (RM)**: master daemon, one per cluster; arbitrates all cluster resources. Two parts: **Scheduler** (allocates resources, e.g. FIFO, Capacity, Fair schedulers) and **ApplicationsManager** (accepts job submissions, starts the ApplicationMaster, restarts it on failure). The scheduler side also tracks each job's priority, its dependencies on other jobs, and timing information.
- **NodeManager (NM)**: slave daemon on every worker node; launches and monitors containers and reports the node's resource usage and health to the RM.
- **ApplicationMaster (AM)**: one per application; negotiates containers from the RM and works with NMs to run and monitor the application's tasks.
- **Container**: a bundle of resources (memory, CPU cores) on one node in which a task runs.

**Job flow** (order of steps):

  1. Client submits the job.
  2. RM starts the AM in a container.
  3. AM requests containers; RM grants them.
  4. AM asks the NMs to launch the tasks.
  5. Tasks report progress to the AM.
  6. AM finishes and deregisters.
- YARN replaced Hadoop 1's **JobTracker/TaskTracker**, which mixed resource management with MapReduce and limited scalability.

**Fig 1.20 · Overall Hadoop cluster architecture (master–slave)**

Diagram labels: Master node(s) | NameNode (HDFS) + ResourceManager (YARN) | Worker 1 | DataNode + NodeManager | Worker 2 | Worker N

Draw it: one wide master box on top, three worker boxes in a row below, write the two daemons in each.

- Storage layer (HDFS) and compute layer (YARN) run **side by side on the same worker nodes**, which is what makes data locality possible.

#### Features of YARN

- **Multi-tenancy**: several processing engines (MapReduce, Spark, Hive,...) and several applications/users can share the same cluster at the same time.
- **Scalability**: moving resource management out of MapReduce lets a YARN cluster scale far beyond what Hadoop 1's JobTracker could manage.
- **Cluster utilisation**: the ResourceManager hands out CPU and memory dynamically to whichever application needs them, instead of Hadoop 1's fixed map/reduce "slots" which often sat idle.
- **Compatibility**: existing Hadoop 1 MapReduce applications keep running on YARN unchanged, since MapReduce is now just one of several application types on top of it.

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

Around the Hadoop core grew a family of open-source tools, each solving one job: ingest, query, store, coordinate, schedule.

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

- **Open source advantages**: no licence fee, large community, transparency, no vendor lock-in, rapid innovation.
- **Open source challenges**: support depends on community or paid vendors, integration and version compatibility effort, need for skilled staff.
- Commercial **distributions** bundled and supported these tools (e.g. Cloudera; Hortonworks merged with Cloudera in 2019).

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

NoSQL databases drop the fixed-table model so they can spread data across many servers and store flexible data. (table ka bandhan nahi, machines badhao aur scale karo)

> **Definition: NoSQL** ("Not only SQL") databases are non-relational, usually schema-less, distributed databases designed to store and retrieve large volumes of structured, semi-structured and unstructured data with horizontal scalability and high availability.

**Fig 1.24 · Vertical scaling (RDBMS) vs horizontal scaling (NoSQL)**

Diagram labels: Bigger server | Server | Scale up | buy a bigger machine | Node | + Node | Scale out | add commodity nodes

Draw it: left, small box with an up-arrow to a bigger box; right, a dashed cluster of equal boxes with one "+ Node".

#### Why NoSQL

- **Scale-out**: RDBMS clusters are hard to shard; NoSQL is built to run on clusters of commodity machines.
- **Flexible schema**: new fields can be added without ALTER TABLE; suits fast-changing apps and semi-structured data.
- **Impedance mismatch**: application objects (nested lists, maps) do not map neatly to flat relational rows; NoSQL stores them closer to their in-memory shape.
- **High availability** through replication across nodes and data centres.
- **Big data volume and velocity** from web, mobile and IoT applications.

#### Features

- **Non-relational**: no joins-based table model (most types).
- **Schema-less / schema-on-read**, sometimes called **dynamic schema**: fields can be reshaped to meet a new requirement without a migration step.
- **Distributed**: **sharding** (split data across nodes) and **replication** (copy data across nodes).
- **BASE** consistency model, often **eventual consistency**, instead of strict ACID (varies by product).
- Usually **open source**, simple APIs, commodity hardware.
- **Global availability**: data replicated across servers, data centres and clouds so users anywhere reach a nearby copy — a different benefit from plain high availability, which is about surviving a node failure rather than cutting latency for distant users.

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

#### Advantages and disadvantages of NoSQL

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

**When to use NoSQL:** huge, fast-growing, varied data with simple access patterns (product catalogues, user sessions, social feeds, IoT readings). **When to stay with RDBMS:** strong consistency and complex joins (banking, accounting, inventory).

#### CAP theorem (Brewer)

**Fig 1.25 · CAP theorem triangle (typical textbook classification)**

Diagram labels: C | A | P | Consistency | Availability | Partition tolerance | CA: RDBMS | CP: HBase, MongoDB | AP: Cassandra, CouchDB

Draw it: triangle, circle C at top, A bottom-left, P bottom-right; write CA, CP, AP along the three sides.

- **Consistency (C)**: every read gets the most recent write (all nodes show the same data).
- **Availability (A)**: every request to a working node gets a response.
- **Partition tolerance (P)**: system keeps working even if network messages between nodes are lost.
- **CAP theorem**: a distributed data store cannot guarantee all three at once; when a network partition happens it must choose between consistency and availability.
- Since partitions cannot be avoided in a cluster, real choice is **CP** or **AP**. The labels on products are a simplification: many systems let you tune consistency per operation.

| ACID (RDBMS) | BASE (many NoSQL) |
|---|---|
| **A**tomicity: all or nothing | **B**asically **A**vailable: system responds even during failures |
| **C**onsistency: data moves from one valid state to another | **S**oft state: state may change over time without input, as replicas sync |
| **I**solation: concurrent transactions do not interfere | **E**ventual consistency: replicas become consistent given time |
| **D**urability: committed data survives crashes | Favours availability and scale over immediate consistency |
| Pessimistic, strong consistency | Optimistic, weak/eventual consistency |

> **Example** Eventual consistency in everyday life:

> You change your profile photo on a social app (written to one replica)

> A friend in another region loads your profile a moment later from another replica → still sees the old photo

> After replication completes, all replicas show the new photo

> Available all the time, consistent eventually (BASE)

> **Mnemonic** ACID vs BASE: in chemistry acid and base are opposites, and so are these models (strict vs relaxed). CAP: "**C**ricket **A**lways **P**lays": pick 2, and P is compulsory.

> **Common mistake:** "C" in CAP (all replicas agree) is not the same as "C" in ACID (database constraints stay valid).

> **Quick recall** NoSQL = non-relational, schema-less, scale-out, BASE; CAP: pick C or A during a partition; ACID strict vs BASE eventual.

### 1.14 Types of NoSQL databases

Four families: a dictionary, a folder of JSON files, a wide sparse table, and a network of dots and lines.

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

- **Key-value store**: simplest; a giant hash table mapping a unique key to a value the database does not look inside. Very fast get/put by key. Uses: session data, shopping carts, caching, user preferences, leaderboards. Examples: Redis, Memcached, Riak, Amazon DynamoDB.
- **Document store**: value is a self-describing document (JSON, BSON, XML); the database understands its fields, so you can query and index inside it. Uses: product catalogues, content management, user profiles. Examples: MongoDB, CouchDB, Cloudant.
- **Column-family (wide-column) store**: rows identified by a row key, columns grouped into column families; rows can have different columns (sparse). Good for very large, write-heavy data. Uses: time-series, event logging, messaging, IoT data. Examples: Apache Cassandra, Apache HBase (both inspired by Google Bigtable).
- **Graph database**: stores entities as nodes and relationships as edges, both with properties; traversing relationships is fast. Uses: social networks, recommendation, fraud rings, route finding. Examples: Neo4j, Amazon Neptune, ArangoDB.

| Point | Key-value | Document | Column-family | Graph |
|---|---|---|---|---|
| Unit stored | Key → opaque value | Key → JSON/BSON document | Row key → column families → columns | Nodes and edges |
| Query by content | No (key only) | Yes (fields, indexes) | By row key, column family / column | Traversals (e.g. Cypher) |
| Strength | Speed, simplicity | Flexible rich records | Huge scale, fast writes | Relationships |
| Typical use | Cache, sessions, cart, leaderboards | Catalogue, CMS | Logs, time-series, IoT | Social network, recommendations |
| Examples | Redis, Memcached, DynamoDB | MongoDB, CouchDB | Cassandra, HBase | Neo4j, ArangoDB |

```java
// Same customer in a document store (MongoDB-style JSON)
{
  "_id": 101,
  "name": "Asha",
  "city": "Pune",
  "orders": [ { "orderId": 9001, "total": 499 }]
}
```

> **Mnemonic K-D-C-G** = "**K**uch **D**in **C**halo **G**oa": Key-value, Document, Column-family, Graph.

> **Common mistake:** A column-family store is not a relational table stored column-wise; each row can have its own set of columns, grouped into families.

> **Quick recall** Key-value (Redis) · Document (MongoDB) · Column-family (Cassandra, HBase) · Graph (Neo4j).

### 1.15 Aggregate data models

Instead of splitting an order across many tables, store the whole order (with its items and address) as one unit. (poora packet ek saath rakho)

> **Definition:** An **aggregate** is a collection of related objects that is treated as a single unit for data manipulation and consistency management. An **aggregate data model** organises data as such units, so that each aggregate is stored, retrieved, updated and distributed as a whole (Sadalage and Fowler, *NoSQL Distilled*; the term comes from Domain-Driven Design).

**Fig 1.29 · Customer and Order aggregates (e-commerce example)**

Diagram labels: Customer aggregate | Customer | id, name | Billing Address | Order aggregate | Order | id, customerId | Order Item | Shipping | Address | Payment | by id

Draw it: two dashed boundaries; left holds Customer → Billing Address; right holds Order with three children (Item, Shipping Address, Payment); a dashed arrow "by id" from Order to Customer.

- **Why aggregates**: applications usually work with a whole order or a whole customer at once; relational models scatter it across many tables and rebuild it with joins.
- Aggregate boundary is a **design choice** driven by how data is accessed: the same data could be one "customer with all orders" aggregate or separate customer and order aggregates. As the notes put it, aggregation is not a logical property of the data itself — it depends entirely on how an application intends to use that data.
- Links **between** aggregates are stored as **references by id** (Order holds `customerId`), not nested copies.
- **Aggregate-oriented** databases: **key-value**, **document** and **column-family** stores; they know (and are built around) the aggregate as their unit.
- **Aggregate-ignorant** databases: **relational** and **graph** databases; they have no notion of aggregate boundaries, which is good when data is accessed in many different ways and relationships matter.

**Fig 1.30 · Aggregate-oriented vs aggregate-ignorant data models**

Diagram labels: Data models | Aggregate-oriented | Key-value | Document | Column-family | Aggregate-ignorant | Relational | Graph

Draw it: root box, two child boxes, three leaves under "oriented" and two under "ignorant".

#### How each NoSQL type treats the aggregate

- **Key-value**: aggregate is an **opaque** value under a key; the DB cannot see inside, so lookup is by key only. Aggregate can hold anything.
- **Document**: aggregate is a **visible** document; DB understands its structure, so you can query fields and retrieve parts, but the document structure limits what can be stored.
- **Column-family**: a **two-level map**: row key → column families → columns. The row is the aggregate; column families group parts of it that are read together (e.g. `profile` and `orders` of one customer).
- **Graph**: breaks data into small nodes and edges and stresses relationships, so there is no aggregate unit (aggregate-ignorant); graph DBs typically support ACID transactions across many nodes.

#### Consequences of aggregate orientation

- **Atomicity per aggregate**: updates to a single aggregate are atomic; transactions spanning several aggregates are generally not supported and must be handled by application code.
- **Natural unit of distribution**: a whole aggregate is kept on one node (sharding) and copied as one unit (replication), so a read needs one node.
- **Fast for the designed access path** (get order by id), but **awkward for other paths** (e.g. "total sales of a product across all orders" needs scanning many aggregates, often via MapReduce).
- **Denormalisation**: some data is duplicated inside aggregates, so updates may need care. A concrete case of exactly this: the same customer address might be copied into the Customer aggregate's billing address, the Order aggregate's shipping address, and again inside the Order's payment details — one real-world value, copied into up to three places instead of referenced once.

> **Common mistake:** some class notes state flatly that "NoSQL databases don't support ACID transactions". This is stated as an absolute and is too strong. Aggregate-oriented databases DO give ACID guarantees *within one aggregate* — the same notes say this a line later ("aggregate-oriented databases support the atomic manipulation of a single aggregate at a time") — and several modern products go further still: MongoDB has supported multi-document ACID transactions since version 4.0 (2018), and graph databases such as Neo4j are fully ACID compliant. The accurate, narrower claim is that NoSQL databases generally do not give cheap ACID transactions spanning *many* aggregates/rows at once (e.g. a banking-style transfer between two accounts) the way an RDBMS does.

```java
// Order aggregate stored as one document
{
  "id": 99,
  "customerId": 1,
  "orderItems": [
    { "productId": 27, "price": 32.45, "productName": "NoSQL Distilled" }
],
  "shippingAddress": { "city": "Chicago" },
  "orderPayment": { "method": "card", "txnId": "abelif879rft" }
}
```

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

Big data by itself is just a heap of bytes; value comes only when analysis gives an insight and someone acts on it. (data se insight, insight se action, action se value)

> **Definition: Data science** is the process of using data (often big data from many sources) with statistics, computing and domain knowledge to produce **insights** that lead to informed **actions**, and therefore to business or scientific **value**.

**Fig 2.1 · Value chain: data becomes value only through insight and action**

Diagram labels: Big data | many sources | Analysis | data science | Insight | Action | Value

Draw it: 5 boxes in a row joined by arrows, last box (Value) shaded.

- **Value is the goal**: of the V's of big data, "value" is the reason we collect the other V's at all. (faayda nahi to data bekaar)
- **Integration creates value**: combining diverse data (sales + weather + social media) reveals patterns no single source shows.
- **Insight** = a new, useful understanding (e.g. "customers in rain order more hot food").
- **Action** = a decision taken on the insight (e.g. push soup offers on rainy evenings).
- **Common value areas**: personalised recommendations, sentiment analysis, fraud detection, predictive maintenance, better operations and planning.
- **Data science is a team activity**: it needs domain experts, analysts and engineers together, guided by a clear question.

| Data | Information / Insight |
|---|---|
| Raw facts, unprocessed | Processed, meaningful result |
| No decision possible directly | Supports a decision |
| Example: 10 lakh UPI transactions | Example: "these 40 accounts look fraudulent" |

> **Example**

> Data: card transactions (amount, place, time) from a bank.

> Analysis: model learns each customer's normal spending pattern.

> Insight: a Rs 90,000 purchase in another country 10 minutes after a Delhi purchase is unusual.

> Action: block card and send OTP / call to customer.

> Value = fraud loss prevented + customer trust.

#### Why data science creates value

- **Better decisions**: analysing data lets a business understand trends and pick choices that cut risk and raise profit.
- **Efficiency**: shows exactly where time and resources are being wasted.
- **Personalisation**: builds customised recommendations and offers, which raises customer satisfaction. (sabko apni pasand ki cheez)
- **Prediction**: forecasts demand, trend and other business factors ahead of time.
- **Innovation**: new products and ideas often come from an insight found inside data.
- **Benefits society**: helps public services (healthcare, education, transport) allocate resources more effectively.

> **Everyday examples of the same value chain**

> Social media: apps analyse your likes, comments and watch time to recommend Reels / videos matching your interest.

> Healthcare: analysing a patient's medical records and lifestyle habits can flag early risk of diabetes or heart disease, so doctors act sooner.

> E-commerce: sites analyse browsing and purchase history to recommend products, and study past sales + seasonal patterns to forecast demand.

> Every case is still Data → Analysis → Insight → Action → Value (Fig 2.1) — only the domain changes.

> **Mnemonic D-A-I-A-V**: "Data Analysis Is Actually Valuable" = Data → Analysis → Insight → Action → Value.

> **Common mistake:** writing "more data = more value". Value comes from insight + action, not from size alone.

> **Quick recall** Data → Analysis → Insight → Action → Value; integrating diverse sources is where big data gives new value.

### 2.2 Building a Big Data Strategy

A strategy is the plan that says why the organisation uses big data, who does it and how it spreads through the company. (pehle goal, phir team, phir tools)

> **Definition:** A **big data strategy** is an organisation's plan for using big data and analytics to meet clearly defined business objectives, covering the team, leadership buy-in, data sharing and policies, and an analytics-driven culture. The first step is always the **business objective**.

**Fig 2.2 · Steps in building a big data strategy (iterative)**

Diagram labels: Start | Set business objectives | Build diverse team | Get organisational buy-in | Build in-house expertise | Try small, then deploy | Share data + define policies | Analytics-driven culture | Review and adapt

Draw it: oval, 7 boxes top to bottom with arrows, oval "Review and adapt"; shade the first box.

- **Business objectives**: short-term and long-term goals, decided with all stakeholders and communicated to everyone. (kya paana hai, pehle likho)
- **Diverse team**: domain experts + statisticians / ML people + data engineers + programmers; no single "unicorn" knows all.
- **Organisational buy-in**: commitment and sponsorship from top leadership; without it projects die.
- **In-house expertise**: constant training on new tools; an internal "idea lab" to try things.
- **Start small**: pilot analytics on a small scale, prove value, then deploy widely.
- **Share data, remove silos**: departments should not hide data from each other.
- **Policies**: rules for privacy, data quality, security, ownership and legal regulation.
- **Culture**: decisions based on data, not gut feeling; strategy is revised as business grows.

> **Example**

> Objective: an online grocery app wants to cut vegetable wastage.

> Team: supply-chain expert + data analyst + data engineer; CEO sponsors it.

> Pilot: demand forecasting in one city's warehouses first.

> Share: sales, stock and weather data joined; policy: customer data anonymised.

> If pilot reduces wastage, roll out to all cities and make forecasting part of daily planning.

#### Before building a strategy: four things to settle first

- **Clear objectives**: a general understanding of what the project must achieve and which problem it solves.
- **Budget**: a realistic estimate that also leaves room for contingencies.
- **Time frame**: planned around resource availability and task dependencies; keep it flexible and avoid parallel changes.
- **Existing documentation**: gathering what is already known about the current data and systems speeds up the start of the project.

#### Key components of a big data strategy (the document's own 5 parts — different from the 5 P's of data science in 2.4)

**Fig 2.3 · Five components of a big data strategy document**

Diagram labels: Business goals | objectives the data must serve | Prioritisation | rank use cases by ROI | Governance policy | ownership, quality rules, access | Privacy & security | compliance + encryption + audits | Data architecture | lake / warehouse / hybrid design

Draw it: 5 small boxes side by side, title + 3-word meaning in each; shade Business goals.

- **Business goals and objectives**: specific, measurable targets (cut cost, raise satisfaction, find new revenue) that guide every later decision.
- **Prioritisation of use cases**: a strategy can cover many use cases (predictive maintenance, sales forecasting, segmentation); tackle the ones with quick wins or the most pressing need first.
- **Data governance policy**: who owns the data, what quality it must meet, and the rules for access and sharing — this is what stops data silos.
- **Data privacy and security needs**: legal compliance (e.g. India's Digital Personal Data Protection Act, or GDPR/HIPAA abroad) is only the starting point; a full plan adds encryption, technical audits and an incident-response plan.
- **Data architecture**: the choice between a data lake, a data warehouse or a hybrid, plus how data flows and scales.

> **Mnemonic "Big Plates Get Pretty Aloo"** = Business goals, Prioritisation, Governance, Privacy & security, Architecture.

#### A detailed 7-step roadmap (as named in the class notes)

Fig 2.2 above gives the general idea; the notes also name a more detailed, numbered 7-step roadmap for building the strategy document itself.

**Fig 2.4 · The class notes' 7-step roadmap to build a big data strategy**

Diagram labels: Start | 1. Understand business objectives | 2. Initial assessment and scoping | 3. Connect strategy to business goals | 4. Identify big data sources | 5. Create a data strategy roadmap | 6. Set up monitoring and iteration | 7. Plan intelligent, data-driven decisions | Review and adapt

Draw it: oval, 7 numbered boxes top to bottom with arrows, oval "Review and adapt"; shade step 1.

- **1. Understand business objectives**: SWOT analysis, market needs, KPIs, short/long-term goals, stakeholder alignment, risk assessment.
- **2. Initial assessment and scoping**: study the current data landscape and tools, fix the project's scope, review compliance needs, set milestones.
- **3. Connect the data strategy with the business strategy**: align data metrics with business KPIs so every department stays in agreement.
- **4. Identify big data sources**: list internal and external sources and web/app analytics, and decide real-time vs batch.
- **5. Create a data strategy roadmap**: a guiding document (executive summary, situational analysis, strategic objectives, tactical plans, implementation timeline, monitoring/evaluation, next steps) usually spanning 1-5 years.
- **6. Set up monitoring and iteration**: define analytical objectives, build analytical pipelines, add quality checks, plan regular review.
- **7. Plan intelligent, data-driven decisions**: define a decision framework, use predictive analytics, choose visualisation tools, automate decisions.

> **Mnemonic "Odd Aunts Cook Idli, Relish Mango Dosa"** = Objectives, Assessment, Connect, Identify (sources), Roadmap, Monitor, Decide.

#### Factors affecting how long it takes

- **Team size**
- **Volume and complexity of data**
- **Potential data issues and technical debt**
- **Infrastructure specificities**
- **Regulatory / compliance requirements**
- **Typical duration**: the source notes report that such a project "may take 3-6 months or more" when run by specialised scientists and engineers — this is the case study's own estimate, not a universal rule.

#### Real-world proof: a real-estate case study

> **Case study (as reported in the source notes)**

> Challenge: predict which homeowners are about to sell their house, before the property is even listed.

> Data: the company tracked over 1,400 property and demographic attributes across a dataset of more than 60 million records.

> Solution: raw data re-uploaded to Amazon S3 storage, then transformed and processed with AWS Glue.

> Reported result: the model could predict at least about 70% of the homeowners who were going to sell — the case study describes this as well above the industry average.

**Fig 2.5 · Real-estate case study pipeline (as reported in the source notes)**

Diagram labels: Property + demographic data | 1400+ attributes | Amazon S3 | storage | AWS Glue | transform | Prediction model | Likely-sellers list

Draw it: 5 boxes in a row joined by arrows, last box (Likely-sellers list) shaded.

> **Mnemonic "Only Tall Boys Enjoy Tasty Samosa Cutlets"** = Objectives, Team, Buy-in, Expertise, Try small, Share + policies, Culture.

> **Common mistake:** starting with "buy Hadoop" (technology first). Strategy is business-first; tools come after the objective.

> **Quick recall** Objectives → Team → Buy-in → Expertise → Try small → Share/Policies → Culture, and keep revising. Strategy's 5 components: goals, prioritisation, governance, privacy/security, architecture.

### 2.3 Five Components of Data Science

Big data science happens only when five things come together: a purpose, people, a process, platforms and programmability. (paanch cheezein milein tabhi data science hota hai)

> **Definition:** The **five components of data science** are the essential ingredients of any data science activity: **Purpose**, **People**, **Process**, **Platforms** and **Programmability**. In the UC San Diego "Introduction to Big Data" framing these are called the **five P's** (details in 2.4).

**Fig 2.6 · Five components of data science as five cards**

Diagram labels: Purpose | the question / challenge | People | the team with skills | Process | steps from data to action | Platforms | hardware + software systems | Programmability | languages and tools

Draw it: 5 small boxes side by side, title + 3-word meaning in each; shade Purpose.

- **Why "components"**: remove any one and the activity fails (no purpose = aimless; no people = no one to interpret; no platform = cannot store / compute).
- **Purpose drives the rest**: the purpose comes from the big data strategy (2.2).
- **People + Process** = the human and method side; **Platforms + Programmability** = the technology side.
- **Product**: the course slides also add a sixth P, the **product** (the result: report, model, app) that the five P's produce.
- **Skill view**: some books instead list skill components: domain knowledge, mathematics / statistics, computer science / programming, machine learning, and communication / visualisation.

| Framing | Five components |
|---|---|
| Coursera / UCSD (Altintas) | Purpose, People, Process, Platforms, Programmability |
| Skill-based (many textbooks) | Domain knowledge, Statistics / maths, Programming, Machine learning, Communication |
| Process-based (some class notes) | Data collection, Data cleaning, EDA & visualisation, Data modeling, Model evaluation & deployment |

> **Example**

> Purpose: predict which students may drop out of an online course.

> People: teacher (domain), analyst, data engineer.

> Process: acquire LMS logs → prepare → analyse → report → act.

> Platforms: cloud storage + Spark cluster. Programmability: Python, SQL.

> Product: an early-warning dashboard for teachers.

#### The process-based framing, in full

Some sources answer "list the five components of data science" with the data science PROCESS itself (2.5) relabelled as five components — worth knowing as an alternate correct answer, not instead of the 5 P's.

**Fig 2.7 · Five components of data science, process-based framing**

Diagram labels: Data collection | Data cleaning | EDA & visualisation | Data modeling | Evaluation & deployment

Draw it: 5 boxes in a row joined by arrows, last box shaded.

- **Data collection**: gathering raw data from databases, web scraping, APIs, questionnaires or real-time sensors; it can be structured, semi-structured or unstructured.
- **Data cleaning** (data wrangling): correcting or removing inaccurate records, handling missing values, removing duplicates, standardising formats.
- **EDA and visualisation**: summarising the data (mean, median, mode) and charting it to find patterns.
- **Data modeling**: building statistical / machine-learning models (supervised, unsupervised, deep learning) to predict or classify.
- **Model evaluation and deployment**: testing performance, then putting the model into production and monitoring it.

> **Mnemonic 5 P** = **P**urpose **P**eople **P**rocess **P**latforms **P**rogrammability ("Pehle Purpose, Phir People, Process, Platform, Programming").

> **Common mistake:** textbooks frame "five components" differently. Write the 5 P's, then add one line naming the skill-based version for full marks.

> **Quick recall** Five components = 5 P's: Purpose, People, Process, Platforms, Programmability (+ Product as output).

### 2.4 Five P's of Data Science

The 5 P's answer: why (Purpose), who (People), how (Process), on what (Platforms) and with what code (Programmability). (kyun, kaun, kaise, kis par, kis se)

> **Definition:** The **five P's of data science** are **Purpose, People, Process, Platforms and Programmability**: the interdependent parts that together turn big data into a data product and value.

**Fig 2.8 · 5P wheel: five P's around data science**

Diagram labels: Data | Science | Purpose | People | Process | Platforms | Programmability

Draw it: centre circle "Data Science", 5 ellipses around it like a star, one spoke line to each.

- **Purpose**: the challenge or set of challenges defined by the big data strategy; a scientific hypothesis or a business metric to improve. (sawaal kya hai)
- **People**: data scientists, domain experts, engineers, managers; data science is teamwork because it needs varied expertise.
- **Process**: the organised steps: acquire, prepare, analyse, report, act (2.5). Also covers how the team works and reviews.
- **Platforms**: the computing and storage systems: Hadoop / HDFS, Spark, NoSQL databases, cloud, clusters. (kis machine / system par)
- **Programmability**: the ability to program the analysis: languages (Python, R, SQL, Java), MapReduce jobs, scripts and workflow tools that make steps repeatable and scalable.
- **Interdependence**: purpose chooses people; process decides which platform; platform decides which programming tools.

| P | Question it answers | Example (food-delivery app) |
|---|---|---|
| Purpose | Why? | Predict delivery time accurately |
| People | Who? | Operations expert, ML engineer, data engineer |
| Process | How (steps)? | Acquire GPS + order data → prepare → model → report → act |
| Platforms | On what systems? | Cloud storage, Spark cluster, streaming system |
| Programmability | With what code/tools? | Python, SQL, scheduled workflows |

**Three kinds of elements**: the 5 P's mix a business element (**Purpose**), a human element (**People**), and technological elements (**Platforms** + **Programmability**) — with **Process** as the repeatable workflow that bridges all three.

> **Worked example: a retail company predicting customer churn**

> Purpose: identify and predict which customers are most likely to churn (stop buying) in the next three months.

> People: data scientists (analysis + models), a domain expert from marketing (business context), data engineers (pipelines), and a business stakeholder (defines the problem, uses the result).

> Process: acquire customer data → clean it → EDA to find correlations → build a churn-prediction model → deploy it to a dashboard for the marketing team.

> Platforms: a cloud platform (e.g. AWS / Azure / GCP) to store data, plus a big-data framework (e.g. Spark / Hadoop) to process it at scale.

> Programmability: Python with a machine-learning library (e.g. scikit-learn) scripts, automates and makes the churn model reproducible.

> **Mnemonic "Pooja's People Prefer Paneer Pakoda"** = Purpose, People, Process, Platforms, Programmability (same order as the wheel, clockwise from top).

> **Common mistake:** writing "Product" or "Price" (marketing 4P) in place of Programmability. Product is the output of the 5 P's, not one of the five.

> **Quick recall** Why-Purpose, Who-People, How-Process, On what-Platforms, With what code-Programmability.

### 2.5 Steps in the Data Science Process

Every data science project follows five steps: Acquire, Prepare, Analyze, Report, Act, and then loops back with new questions. (lao, saaf karo, samjho, batao, karo)

> **Definition:** The **data science process** is an iterative sequence of five steps: **Acquire** data, **Prepare** it (explore + pre-process), **Analyze** it (build and evaluate models), **Report** the insights, and **Act** on them.

**Fig 2.9 · Data science process loop (5 steps, iterative)**

Diagram labels: find, retrieve | explore, clean | model, evaluate | communicate | apply insight | Acquire | Prepare | Analyze | Report | Act | iterate with new questions

Draw it: 5 boxes in a row with arrows, a return arrow under them from Act back to Acquire; write 2-word hints above.

- **1. Acquire**: identify suitable data sets and retrieve / query them. Four main source categories: **traditional databases** (SQL), **text files** (CSV, logs), **remote data** (web services / APIs), **NoSQL storage**. (data lao)

**2. Prepare** has two parts:

  - **Explore**: understand the nature of data, preliminary analysis: summary statistics (mean, median, range), correlations, trends, outliers, plots.
  - **Pre-process**: **clean** (missing, invalid, duplicate values, outliers) and **wrangle / munge** (scaling, transformation, feature selection, dimensionality reduction, data manipulation such as merging).
- **3. Analyze**: select technique → build model → evaluate. Techniques: classification, regression, clustering, association analysis, graph analytics.
- **4. Report**: communicate results with visualisations; state main findings, their value and limits, to non-technical decision makers.
- **5. Act**: turn insight into action (deploy model, change business process), monitor results; new questions start the loop again.

| Step | Input | Output |
|---|---|---|
| Acquire | Question + data sources | Raw data set |
| Prepare | Raw data | Clean, understood data |
| Analyze | Clean data | Evaluated model / result |
| Report | Model results | Insights, charts |
| Act | Insights | Decision, deployment, value |

> **Example** (IPL team picking bowlers)

> Acquire: ball-by-ball data of past seasons from files and a stats API.

> Prepare: explore economy rates; remove rain-shortened duplicates, fill missing venue names.

> Analyze: regression to predict runs conceded per over at each venue; evaluate on last season.

> Report: chart of best death-over bowlers by venue for the coach.

> Act: choose bowlers per ground; check results after matches and refine.

#### An alternative framing: the 6-stage cycle (CRISP-DM)

Many sources (and a well-known data-mining standard, **CRISP-DM**) draw the same idea as a 6-stage circle instead of 5 boxes in a row, by splitting Prepare and Analyze each into two.

**Fig 2.10 · Data science process as a 6-stage cycle (CRISP-DM style)**

Diagram labels: Start | Business / problem understanding | Data understanding | Data preparation | Modeling | Evaluation | Deployment | Cycle repeats

Draw it: oval, 6 boxes top to bottom with arrows, oval "Cycle repeats"; shade the first box.

- **Business / problem understanding** = part of our Acquire: fixing the goal before touching data.
- **Data understanding** = the "Explore" half of our Prepare step.
- **Data preparation** = the "Pre-process" half of our Prepare step (clean + wrangle).
- **Modeling** and **Evaluation** = our Analyze step, split into building and testing.
- **Deployment** = our Act step (put the model to work, then monitor it).

> **Mnemonic "All Players Are Really Active"** = Acquire, Prepare, Analyze, Report, Act. Prepare = **E**xplore + **P**re-process ("EP").

> **Common mistake:** treating the steps as one-way. The process is iterative; Report / Act often send you back to Acquire or Prepare. Also, the 5-step (Acquire-Prepare-Analyze-Report-Act) and 6-stage (CRISP-DM) versions are the SAME underlying process at different granularity, not two processes to memorise separately — use whichever the question names.

> **Quick recall** A-P-A-R-A; Prepare = explore + pre-process; Analyze = select technique, build model, evaluate. Same idea, 6-stage version: Business understanding → Data understanding → Data preparation → Modeling → Evaluation → Deployment.

### 2.6 Big Data Modeling and Management: Overview

Before analysis, big data must be brought in, stored, kept clean, operated on, scaled and protected. (data ko sambhalna hi management hai)

> **Definition: Big data management** is the set of activities and systems for ingesting, storing, ensuring quality of, operating on, scaling and securing very large and varied data so it stays usable. A **data model** describes the data by three parts: **structure**, **operations** and **constraints**.

**Fig 2.11 · Six concerns of big data management**

Diagram labels: Big data management | Ingestion | Storage | Quality | Operations | Scalability | Security

Draw it: one root box, 6 child boxes in a row joined by tree lines.

- **Data model: structure**: how data is organised (table rows/columns, JSON document, graph nodes/edges).
- **Data model: operations**: what you can do with it (select, join, aggregate).
- **Data model: constraints**: rules data must obey (age ≥ 0, roll number unique).
- **Management questions**: how does data get in (ingestion), where does it live (storage), is it correct (quality), how do we use it (operations), how does it grow (scalability), who may see it (security).

> **Mnemonic "I Saw Queen Oprah Speak Secretly"** = Ingestion, Storage, Quality, Operations, Scalability, Security. Data model = **SOC**: Structure, Operations, Constraints.

> **Quick recall** Six concerns I-S-Q-O-S-S; data model = structure + operations + constraints.

### 2.7 Data Ingestion

Ingestion is the front door: getting data from its sources into your data system, ideally automatically. (data ko system ke andar laana)

> **Definition: Data ingestion** is the process of getting data from its sources into the data system being built or used (for storage and processing), either in **batches** or as a continuous **stream**, according to an **ingestion policy**.

**Fig 2.12 · Data ingestion pipeline**

Diagram labels: Sources | DB, files, sensors, APIs | collect | Ingestion layer | batch / stream | validate | Staging | clean, convert | load | Storage

Draw it: 4 boxes in order, label arrows collect, validate, load; shade Storage.

- **Batch ingestion**: data collected and loaded at intervals (e.g. nightly load of the day's sales). (ikattha karke ek saath)
- **Streaming (real-time) ingestion**: each record flows in as it is produced (sensor readings, tweets, clicks). (lagatar behta hua)
- **Automation**: at big data scale, ingestion must be automated, not manual uploads.

**Infrastructure questions** to ask before designing ingestion:

  - How many data sources are there, and will the number grow?
  - How large is each data item, and at what rate does data arrive?
  - What to do with bad data (reject, repair, or flag and keep)?
  - What to do when data arrives too fast / too much, or too little?
- **Ingestion policy / error policy**: e.g. hospital medical records are never discarded; errors are flagged but data retained. For a high-volume social-media stream, bad records may simply be dropped.
- **Typical tools**: Apache Kafka / Flume (streams, logs), Sqoop (relational DB to Hadoop).

| Point | Batch ingestion | Streaming ingestion |
|---|---|---|
| Timing | Periodic (hourly, daily) | Continuous, as generated |
| Latency | High (wait for next batch) | Low (seconds or less) |
| Data size per load | Large chunks | Small records, many per second |
| Use case | Payroll, monthly reports | Fraud alerts, live traffic |
| Example tools | Sqoop, scheduled ETL jobs | Kafka, Flume |

> **Example** (ingestion rate of smart meters)

> 10,00,000 meters, 1 reading every 15 min → readings/day per meter = 24 × 60 / 15 = 96

> Total readings/day = 10,00,000 × 96 = 9,60,00,000 (96 million)

> Size at 200 bytes each = 96,000,000 × 200 = 19,200,000,000 B = 19.2 GB/day (1 GB = 10^9 B)

> Rate = 96,000,000 / 86,400 s = 1111.1 readings per second (1 decimal)

> ≈ 1111 readings/s and 19.2 GB/day, so a streaming ingestion system is needed.

#### More Ingestion Tools

- **Apache NiFi**: automates and manages data flows between systems (drag-and-drop pipeline routing).
- **AWS Kinesis / Azure Event Hubs**: managed cloud services for ingesting real-time streams at scale.

#### Data Ingestion Techniques: ETL, ELT and CDC

**Fig 2.13 · ETL (top row) vs ELT (bottom row): same 3 steps, different order**

Diagram labels: Extract | Transform | Load

Draw it: two rows of 3 boxes with arrows; top row shade the 3rd box (Load), bottom row shade the 2nd box (Load).

- **Choice of technique depends on**: the business requirement, the complexity of the data, and the infrastructure already in place.
- **ETL (Extract, Transform, Load)**: data is extracted, cleaned/transformed into a consistent format, then loaded into storage such as a data warehouse. Best when structured, ready-to-analyse data is the priority (reports, strict quality rules, relational databases).
- **ELT (Extract, Load, Transform)**: data is extracted and loaded into the target (a data lake / cloud platform) in raw form first, and transformed later, on demand, inside that system. Best for large volumes of unstructured / semi-structured data where transformation can wait.
- **CDC (Change Data Capture)**: detects and captures only the changes (insert / update / delete) made at a source and replicates just those changes to the target in real time, instead of reloading the whole dataset. Used for high-frequency trading, e-commerce, or keeping systems in sync with minimal lag.

| Point | ETL | ELT |
|---|---|---|
| Order | Extract → Transform → Load | Extract → Load → Transform |
| Transform happens | Before loading, in a separate engine | After loading, inside the target system |
| Best for | Structured data, strict schema, reports | Large raw / unstructured / semi-structured data |
| Target system | Data warehouse | Data lake / cloud platform |

#### Data Sources for Ingestion: Structured, Semi-structured, Unstructured

- **Structured data**: highly organised, fixed schema, rows and columns (relational databases). Easiest to ingest — the schema itself rejects bad values.
- **Semi-structured data**: some organisation via tags/markers (JSON, CSV, NoSQL records) but no rigid schema; flexible; needs parsing/transformation.
- **Unstructured data**: no defined structure at all (images, video, audio, documents); hardest to process; usually stored raw in a data lake and analysed with ML / NLP.

| Feature | Structured | Semi-structured | Unstructured |
|---|---|---|---|
| Definition | Highly organised, predefined schema (rows and columns) | Partially organised with tags/markers for flexibility (JSON, CSV) | No predefined structure or organisation |
| Examples | Relational databases (MySQL, PostgreSQL) | JSON files, NoSQL databases, CSV logs | Images, videos, audio files, text documents |
| Ease of processing | Easiest — strict schema | Moderate — needs parsing and transformation | Most challenging — no structure |
| Storage | Relational databases / data warehouses | Data lakes, NoSQL databases, cloud storage | Data lakes / specialised raw-file storage |
| Ingestion approach | Typically batch | Flexible — real-time or batch | Ingested raw, processed later |
| Tools used | SQL tools: MySQL, PostgreSQL | MongoDB, Google BigQuery (flexible-schema tools) | Hadoop, Apache Spark, AI/ML processing tools |
| Use case examples | Reports, transactional systems | API responses, web/app logs | Image recognition, speech / sentiment analysis |

#### Challenges in Data Ingestion

- **Handling large volumes**: data keeps growing (especially real-time IoT / social-media streams), so the pipeline must scale continuously.
- **Data quality and consistency**: multiple sources arrive in different formats or with conflicts; validation is needed at ingestion time, not only later.
- **Security and compliance**: personal data (name, address, payment details) must be encrypted and access-controlled during ingestion to meet regulations such as GDPR or HIPAA.
- **Latency requirements**: when a use case needs instant insight, the pipeline must process and expose data with very little delay.

> **Mnemonic** Ingestion technique choice = **"B-C-I"**: Business need, data Complexity, existing Infrastructure. Ingestion challenges = **"V-Q-S-L"**: Volume, Quality, Security, Latency.

> **Mnemonic** Ingestion questions **"S-S-R-B-T"**: Sources (how many, growing?), Size, Rate, Bad data, Too much / too little.

> **Common mistake:** confusing ingestion with storage. Ingestion moves data in; storage is where it rests.

> **Quick recall** Ingestion = bringing data in; batch vs stream; ETL transforms before loading, ELT after, CDC replicates only the changes; sources are structured/semi-structured/unstructured; plan for volume, quality, security and latency.

### 2.8 Data Storage

Storage decides where data lives: fast but small memory near the CPU, or slow but huge disks and archives. (tez aur chhota, ya dheema aur bada)

> **Definition: Data storage** in big data management is the choice of devices and systems that hold data so that it can be retrieved efficiently, considering **capacity**, **speed** (memory hierarchy), **cost** and how storage **scales**.

**Fig 2.14 · Storage (memory) hierarchy: speed falls and capacity rises going down**

Diagram labels: CPU cache | fastest, smallest, costliest per GB | Main memory (RAM) | fast, volatile | SSD / flash | non-volatile, faster than HDD | Hard disk (HDD) | large, cheap, slower | Archive: tape / cold cloud | slowest, largest, cheapest

Draw it: 5 stacked boxes top to bottom; write "faster" arrow up on the side, "bigger, cheaper" arrow down.

- **Memory hierarchy**: moving up = faster access, higher cost per GB, smaller size; moving down = the reverse.
- **Capacity**: how much data now and how much after growth (estimate from ingestion rate, 2.7).
- **Volatile vs non-volatile**: RAM loses data on power off; SSD, HDD, tape keep it.
- **Hot vs cold data**: frequently used data on fast storage / in memory (in-memory systems like Spark cache); old data on cheap archive.
- **Scale up vs scale out**: bigger storage in one machine vs more machines (distributed storage like HDFS). Detail in 2.11.
- **Storage choices**: relational DB (structured), NoSQL (key-value, document, column, graph), distributed file system (HDFS), cloud object storage, data warehouse vs data lake.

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

#### Storage Models

**Fig 2.15 · Three big-data storage models**

Diagram labels: File-based | NoSQL databases | Cloud storage

Draw it: 3 boxes side by side, title + one line in each.

- **File-based storage**: HDFS is the backbone of Hadoop storage — large files are split into blocks spread across many nodes, replicated so no data is lost if a node fails.
- **NoSQL databases**: built for scale and flexibility with semi-structured / unstructured data. Four types: **key-value** (Redis, DynamoDB), **document** (MongoDB), **column-family** (Cassandra, HBase) and **graph** (Neo4j) — for connected data such as social networks.
- **Cloud (object) storage**: managed services that store petabytes with elasticity, paying only for what is used — e.g. AWS S3, Azure Data Lake, Google Cloud Storage.
- **Key features to check** in any big data storage system: **scalability** (expands easily), **fault tolerance** (replication so failures don't lose data), **high availability** (data always reachable).

> **Mnemonic** Hierarchy top to bottom **"Clever Rats Steal Hot Tea"** = Cache, RAM, SSD, HDD, Tape. Storage models = **"F-N-C"**: File-based, NoSQL, Cloud.

> **Common mistake:** saying SSD is volatile. SSD is non-volatile; only RAM (and cache) are volatile.

> **Common mistake:** the notes list only 3 NoSQL types under storage (key-value, column-based, document) — missing the 4th, standard type: **graph databases** (e.g. Neo4j), used for highly connected data such as social graphs or recommendation networks.

> **Quick recall** Cache → RAM → SSD → HDD → Tape: speed down, capacity up, cost per GB down; choose by capacity, speed, cost, scale. Storage models: file-based (HDFS), NoSQL (4 types), cloud object storage — checked for scalability, fault tolerance, high availability.

### 2.9 Data Quality

Garbage in, garbage out: a perfect model on dirty data still gives wrong answers. (ganda data, galat faisla)

> **Definition: Data quality** is the degree to which data is accurate, complete, consistent, valid and timely for its intended use. **Data cleaning** is the process of detecting and fixing or removing dirty data (missing, invalid, duplicate, inconsistent values and outliers).

**Fig 2.16 · Data quality / cleaning flow**

Diagram labels: Raw data | Profile / explore | Detect issues | missing, invalid, duplicate | Fix: remove, estimate, merge | Validate against rules | Clean data

Draw it: parallelogram "Raw data", 4 process boxes downward, parallelogram "Clean data".

- **Why quality matters**: better decisions and analytics, regulatory compliance (finance, health), avoids cost of wrong actions, builds trust in reports.
- **Big data makes it harder**: many sources, fast arrival and variety mean more inconsistency (veracity problem).

**Dirty data issues**:

  - **Missing values**: empty field (no phone number).
  - **Invalid values**: impossible data (age = 250).
  - **Duplicate records**: same customer entered twice.
  - **Inconsistent values**: "Delhi", "New Delhi", "DEL"; different units (°C vs °F).
  - **Outliers / noise**: extreme values far from the rest.
- **Ways to address**: remove records with missing values, generate best estimates (mean / median) for invalid or missing values, merge duplicate records, remove outliers, standardise formats and units.
- **Dimensions**: accuracy, completeness, consistency, validity, timeliness, uniqueness.

> **Example** (body temperature readings, °C)

> R1 = 36.6, R2 = 37.2, R3 = missing, R4 = 98.4, R5 = 36.9, R6 = duplicate of R2

> R4 = 98.4 is invalid in °C (entered in °F) → remove (or convert); R6 → merge with R2

> Valid values = 36.6, 37.2, 36.9 → mean = (36.6 + 37.2 + 36.9) / 3 = 110.7 / 3 = 36.9

> Missing R3 ← estimate with mean 36.9 (1 decimal)

> Clean set: R1 36.6, R2 37.2, R3 36.9 (estimated), R5 36.9

#### Data Quality Assessment Framework (DQAF)

**Fig 2.17 · The 6 DQAF dimensions**

Diagram labels: Completeness | % of data that is not missing | Timeliness | how current the data is for its use | Validity | follows the required format / rule | Integrity | facts are dependable, trustworthy | Uniqueness | each entity recorded only once | Consistency | same fact agrees everywhere it is stored

Draw it: 6 boxes in a 3×2 grid, one-word title + 3-word meaning in each.

- **DQAF** (Data Quality Assessment Framework) rates a dataset on 6 dimensions, each typically scored 0-100: **Completeness**, **Timeliness**, **Validity**, **Integrity**, **Uniqueness**, **Consistency**.
- **Completeness**: the percentage of the dataset that is missing.
- **Timeliness**: whether the data is current enough for the decision (old customer data used today is a timeliness problem).
- **Validity**: whether data follows the required policy / procedure / format (e.g. a birthday entered in the wrong format).
- **Integrity**: whether the facts and figures are dependable and trustworthy.
- **Uniqueness**: each real-world entity (e.g. a customer) is recorded only once.
- **Consistency**: the same fact agrees wherever it is recorded, matching the collecting department's own goals.

> **Mnemonic** DQAF = **"C-T-V-I-U-C"**: Completeness, Timeliness, Validity, Integrity, Uniqueness, Consistency.

> **Common mistake:** some data-quality frameworks name the sixth dimension "Accuracy" instead of "Integrity" — both mean the same thing (the facts are correct/dependable). Use the name your own notes give (Integrity, here) but recognise "Accuracy" as the same idea if a question uses that word instead.

#### Good Data Quality, Its Benefits, and Its Challenges

**Good data quality** has 4 aspects:

  - **Accuracy**: error-free, so it can be relied on for decisions.
  - **Completeness**: has everything needed for the task at hand.
  - **Relevance**: fits the current goal — outdated or irrelevant data misleads.
  - **Consolidation**: free of duplicates — each fact stored only once.
- **Benefits of high quality**: lets a business build reliable KPIs and out-perform rivals, and lets teams pinpoint exactly where an operational workflow is failing.

**Challenges in data quality**:

  - **Incomplete data**: hard to collect fully accurate, gap-free data.
  - **Data accuracy issues**: inconsistent sources, input mistakes, system faults.
  - **Data integration complexity**: merging many sources cleanly is hard.
  - **Data governance**: needs clear ownership, policies and stewardship.

**How to improve quality** (6 steps):

  1. **Define standards** — agree what "good" data means.
  2. **Data profiling** — study structure, patterns and anomalies.
  3. **Validation rules at entry** — stop bad data at the source.
  4. **Data governance** — policies and steward roles.
  5. **Regular audits**.
  6. **Automated monitoring** — continuous tracking with alerts.

> **Mnemonic** Good quality = **"ACRC"**: Accuracy, Completeness, Relevance, Consolidation. Improve it = **"D-P-V-G-R-A"**: Define standards, Profile, Validate at entry, Govern, Regular audits, Automate monitoring.

> **Mnemonic** Dirty data **"MIDIO"** = Missing, Invalid, Duplicate, Inconsistent, Outliers.

> **Common mistake:** always deleting outliers. Some outliers are real events (a genuine fraud); check before removing.

> **Quick recall** Quality = accurate, complete, consistent, valid, timely; clean MIDIO by remove / estimate / merge / standardise. DQAF scores 6 dimensions (Completeness, Timeliness, Validity, Integrity, Uniqueness, Consistency); good quality = ACRC; improve with define → profile → validate → govern → audit → automate.

### 2.10 Data Operations

Operations are the actions you perform on data: on one item (crop one photo) or on a whole collection (filter, join, count). (data par kaam: ek par ya poore samooh par)

> **Definition: Data operations** are the procedures a data model allows for retrieving and manipulating data. They act either on a **single data item** or on a **collection** of items (selection/filtering, projection, join, union, aggregation, sorting), and at big data scale they are run in parallel.

**Fig 2.18 · Classification of data operations**

Diagram labels: Data operations | On single item | Read / update | Transform (crop image) | On collection | Selection / filter | Projection | Join / union | Aggregation

Draw it: root box, 2 children (single item, collection), leaves under each (2 and 4).

- **Single-item operations**: work on one record / object: look up a record, update a field, resize or crop one image.
- **Selection (filtering / subsetting)**: keep only items that satisfy a condition (orders with amount ≥ 200). (shart par chhaanto)
- **Projection (substructure extraction)**: keep only some attributes (just name and city columns).
- **Join**: combine two collections on a common key (orders + customers on customer_id).
- **Union**: merge two collections of the same structure (Jan sales ∪ Feb sales).
- **Aggregation**: compute summary values over groups: count, sum, average, min, max.
- **Sorting / ranking**: order results (top 10 products).
- **Big data aspect**: collection operations are split over many machines (e.g. MapReduce: map filters/transforms, reduce aggregates).

> **Example** (orders collection: city, amount in Rs)

> Data: (Delhi,250), (Pune,400), (Delhi,150), (Pune,100), (Delhi,300)

> Selection amount ≥ 200 → (Delhi,250), (Pune,400), (Delhi,300)

> Aggregation SUM by city on all orders → Delhi = 250+150+300 = 700; Pune = 400+100 = 500

> COUNT by city → Delhi 3, Pune 2; AVG → Delhi 700/3 = 233.33, Pune 500/2 = 250.00 (2 decimals)

> Selection gives 3 orders; totals Delhi 700, Pune 500; averages 233.33 and 250.00.

| Selection | Projection |
|---|---|
| Chooses rows (items) | Chooses columns (attributes) |
| Based on a condition | Based on attribute list |
| Reduces number of records | Reduces width of each record |

#### DataOps: Operating the Data Pipeline Itself

The class notes also use "data operations" for a second, different idea: **DataOps**, a DevOps-style way of running the whole data pipeline so it stays fast, tested and trustworthy — not the select/join/aggregate operations above. (pipeline ko bhi DevOps jaisa chalao)

> **Definition: DataOps** is an Agile approach, borrowed from **DevOps**, for building and running the end-to-end data pipeline so that big data reaches business decisions faster, with better quality and predictability.

**Fig 2.19 · DataOps loop for a data pipeline**

Diagram labels: Build pipeline | Automated testing | validate data + logic | Deploy | Monitor | SPC, alerts

Draw it: 4 boxes in a row with arrows, loop the last box back to the first; shade "Automated testing".

- **Why DataOps matters**: rapid experimentation, collaboration across the whole data lifecycle, high quality with low error rates, data transparency, and simpler, continuous delivery of insight.
- **Automated testing**: automated tests validate the data entering the system, and the inputs, outputs and business logic at every transformation step — a bad record is caught right where it is introduced, not after the report is built.
- **Monitoring**: **Statistical Process Control (SPC)** continuously watches the pipeline's data flow and flags it the moment something drifts from normal, so the system is always known to be working as intended.
- **Technology-agnostic**: DataOps is a way of working, not one tool or framework — it can be built with whatever pipeline tools an organisation already has.
- **Benefits**: better cooperation between development, operations and data teams; higher efficiency through automation; better-quality data (errors caught early); better use of resources.
- **Costs**: integrating many different tools can be hard, more automation needs more security care, the change is complex to roll out, and it needs upfront investment in tooling and training.

> **Mnemonic** Collection operations **"SPJUA"**: "Sab Pizza Jaldi Uthao Abhi" = Selection, Projection, Join, Union, Aggregation.

> **Mnemonic** DataOps = Agile + DevOps for data: automated **test** → **deploy** → **monitor**, on repeat.

> **Common mistake:** mixing selection with projection: selection picks rows, projection picks columns.

> **Quick recall** Single item vs collection; collection ops = select, project, join, union, aggregate (run in parallel for big data). DataOps = Agile/DevOps-style pipeline operation: automated testing + SPC monitoring keep the pipeline fast and trustworthy.

### 2.11 Data Scalability and Security

Scalability means the system keeps working as data grows; security means only the right people see and change it. (badhe to sambhale, aur chori na ho)

> **Definition: Data scalability** is the ability of a data system to handle growing data volume and workload by adding resources, either by **scaling up** (a more powerful machine) or **scaling out** (more machines). **Data security** is protecting data from unauthorised access, change or loss through **access control**, **encryption**, **secure transmission** and **privacy** measures.

**Fig 2.20 · Scale up vs scale out**

Diagram labels: Scale up (vertical) | Server | Bigger server | more CPU, RAM, disk | limit: one machine's maximum | Scale out (horizontal) | Node | Node 1 | Node 2 | Node 3 | Node 4 | add more commodity nodes

Draw it: left, small box → big box; right, small box → 2×2 grid of small boxes; label each side.

- **Scale up (vertical)**: add CPU / RAM / disk to one server. Simple, no code change, but costly and has a hardware ceiling and a single point of failure.
- **Scale out (horizontal)**: add more ordinary machines to a cluster (Hadoop, NoSQL). Near-unlimited growth, cheaper hardware, but needs distributed software. (ek bada nahi, kai chhote)
- **Partitioning (sharding)**: split data into parts stored on different nodes so work runs in parallel (HDFS blocks; shards by user_id).
- **Replication**: keep copies of each part on several nodes for fault tolerance and faster reads (HDFS default replication factor = 3).
- **Elasticity**: in the cloud, add or remove nodes as load changes.

| Point | Scale up | Scale out |
|---|---|---|
| How | Stronger single machine | More machines |
| Cost | Expensive high-end hardware | Cheap commodity hardware |
| Limit | Hardware ceiling | Practically very high |
| Failure | Single point of failure | Tolerant (replicas) |
| Software | Unchanged | Must be distributed |
| Example | Upgrade DB server RAM | Hadoop / Cassandra cluster |

> **Example** (partitioning + replication in HDFS)

> File = 1 TB = 1024 × 1024 MB = 1,048,576 MB; block size = 128 MB

> Blocks = 1,048,576 / 128 = 8192 blocks (partitions)

> Replication factor 3 → block copies = 8192 × 3 = 24,576

> 8192 blocks, 24,576 stored copies, 3 TB of raw disk used for 1 TB of data.

**Fig 2.21 · Security layers around big data**

Diagram labels: Access control | authentication + authorisation (who can do what) | Encryption at rest | stored data unreadable without key | Secure transmission | encryption in transit (TLS / HTTPS) | Privacy protection | anonymise, mask personal data | Auditing and monitoring | logs of who accessed what

Draw it: 5 stacked boxes, each with one-line meaning; shade Access control.

- **Access control**: authentication (prove identity: password, OTP) + authorisation (roles/permissions: analyst can read, not delete).
- **Encryption**: convert data to ciphertext so a stolen disk or file is useless without the key; costs extra CPU time for encrypt/decrypt, which matters at big data scale.
- **Secure transmission**: data moving between nodes or to users must travel encrypted (TLS), since big data systems send data across networks constantly.
- **Privacy**: personal data (Aadhaar, health records) must be anonymised or masked and used only with consent / as law allows.
- **More nodes, more risk**: scale out spreads data over many machines, so every node and link must be secured.

#### Scalability: Key Aspects and Enabling Technologies

- **Key aspects**: handling **volume** (ever-growing datasets), **performance** (stay fast and reliable as load rises), **flexibility** (adapt to new data types and demands over time).
- **Enabling technologies**: **cloud computing** (e.g. AWS S3 for elastic storage), **distributed computing** (Hadoop, Spark processing data in parallel across servers), **flexible storage** (mixing relational + NoSQL + object storage for different needs), and **virtualisation / containerisation** (using physical hardware resources more effectively).

#### Security: the CIA Triad and Data Loss Prevention

**Fig 2.22 · CIA triad: the three goals of data security**

Diagram labels: Confidentiality | only authorised people can access it | Integrity | no unauthorised change or tampering | Availability | accessible whenever it is needed

Draw it: 3 boxes in a row, one-word title + short meaning in each.

- **CIA triad**: every security control ultimately protects **Confidentiality**, **Integrity** and **Availability** together — the standard three goals of data security.
- **Data Loss Prevention (DLP)**: systems and policies that stop sensitive data from leaving the organisation's control (e.g. blocking an unauthorised copy or upload of a customer file) — a control alongside access control, encryption and auditing.
- **Scalability vs security trade-off**: encryption and access checks add processing overhead, so both must be designed in from the start, tracked with continuous monitoring, and built with adaptable, modular architectures rather than bolted on afterwards.

> **Mnemonic** Scalability **"UP-OUT-PR"**: scale UP, scale OUT, Partition, Replicate. Security **"AESPA"**: Access control, Encryption, Secure transmission, Privacy, Auditing.

> **Mnemonic** Security goals = **"CIA"**: Confidentiality, Integrity, Availability — DLP is an extra control on top of AESPA that stops sensitive data leaving the organisation.

> **Common mistake:** thinking replication is only for backup. It also allows reads from several nodes, improving speed and availability.

> **Quick recall** Scale up = bigger box, scale out = more boxes (+ partition, replicate); key aspects = volume, performance, flexibility. Security = CIA triad (confidentiality, integrity, availability) delivered by access control, encryption (rest + transit), privacy, auditing and DLP.

### 2.12 Real Big Data Management Applications

Real companies face all six management concerns at once: an energy utility with smart meters and a game-analytics company with millions of player events. (asli duniya mein sab ek saath)

> **Definition:** A **big data management application** is a real system in which an organisation ingests, stores, cleans, processes, scales and secures large, fast, varied data to support its operations and decisions.

**Fig 2.23 · Energy utility (smart meter) data management pipeline**

Diagram labels: Smart meters | usage readings | stream | Ingestion | validate, flag errors | Storage | distributed, time-stamped | Analytics | demand, outages | Actions | billing, load planning

Draw it: 5 boxes in a row: Meters → Ingestion → Storage → Analytics → Actions; label first arrow "stream".

- **Case studies used in the UCSD course**: energy sector (**ConEd**, a New York utility), gaming industry (**Apmetrix**, game analytics), and flight data (**FlightStats**).

**Energy utility**:

  - Ingestion: continuous readings from a very large number of smart meters and grid sensors (high velocity).
  - Storage: time-series style data that keeps growing, so scale-out storage.
  - Quality: missing or faulty meter readings must be detected and estimated for correct bills.
  - Operations: aggregation of usage by area and time to forecast demand and detect outages.
  - Security/privacy: household usage reveals personal routines, so access control and encryption are needed.

**Fig 2.24 · Gaming analytics data management pipeline**

Diagram labels: Players | phones, consoles | events | Stream ingestion | clicks, purchases | Scalable store | NoSQL / cluster | Game analytics | retention, revenue | Game changes | offers, balancing

Draw it: 5 boxes in a row: Players → Stream ingestion → Store → Analytics → Game changes; label first arrow "events".

**Gaming analytics**:

  - Ingestion: every player action (level start, purchase, quit) is an event from many devices and platforms (variety + velocity).
  - Scalability: player numbers spike at launch or weekends, so storage and processing must scale out elastically.
  - Operations: filter and aggregate events to measure retention, session length, in-game purchases.
  - Action: change difficulty, personalise offers, fix levels where players quit.
  - Security: player accounts and payment data must be protected.
- **Flight data**: flight status data from many airlines and airports must be integrated in near real time, cleaned of conflicting reports, and served quickly to apps and travellers.

| Concern | Energy utility | Gaming analytics |
|---|---|---|
| Ingestion | Meter readings at fixed intervals | Bursty player events |
| Storage | Time-stamped, long history | Event logs, NoSQL |
| Quality | Missing / faulty readings | Duplicate or out-of-order events |
| Operations | Aggregate usage by area / hour | Aggregate by player / level |
| Scalability | Grows with number of meters | Spikes at launches |
| Security | Household privacy | Accounts and payments |

#### Real-World Big Data Applications by Sector

**Fig 2.25 · Real big data applications across four sectors**

Diagram labels: Healthcare | Finance | fraud detection, algorithmic trading, credit scoring | Retail / e-commerce | Social media | sentiment analysis, trend detection, targeted ads

Draw it: 4 boxes in a row, sector name + 3 short examples in each.

- **Healthcare**: patient-data analysis for better diagnosis, predictive analytics for disease outbreaks, AI-based medical image analysis.
- **Finance**: fraud detection in transactions, algorithmic trading, risk management and credit scoring.
- **E-commerce and retail**: recommendation systems, predicting customer behaviour for marketing, inventory and supply-chain optimisation.
- **Social media**: sentiment analysis of posts, trend detection (viral content, hashtags), targeted advertising from user activity.
- **Smart cities and IoT**: traffic-flow monitoring, energy-consumption management, predictive maintenance of public infrastructure.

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

Question: a company collects customer information from its website, mobile app and social media. Design a big data management plan covering ingestion, storage, data quality, operations, scalability and security. (teen jagah se customer data, ek saaf plan)

> **Big Data Management Plan:** A documented design that states, for one organisation's data, **how data enters** (ingestion), **where it is kept** (storage), **how it is kept correct** (quality), **what is done with it** (operations), **how the system grows** (scalability) and **how it is protected** (security).

**Fig 2.26 · Big data management plan for customer data from website, app and social media**

Diagram labels: Website | Mobile app | Social media | 1. Ingestion | stream + batch | 2. Storage | data lake + NoSQL | 3. Data quality | clean, dedupe, validate | 4. Operations | 360° customer view | Reports, offers | dashboards, ML models | 5. Scalability + 6. Security wrap every stage

Draw it: three source boxes on the left into Ingestion → Storage → Quality, then down to Operations → Reports; draw one dashed border around the pipeline and write "Scalability + Security" on it.

#### Assumptions (state these in the exam)

- About **5 million events per day** (page views, clicks, app events, orders, social posts), average **2 KB** each.
- Data mix: **structured** (orders, profiles), **semi-structured** (JSON app events, clickstream logs), **unstructured** (social media posts, reviews, images).
- Goal: a single **360° customer view** for personalised offers, churn prediction and customer support.

> **Sizing** (computed in Python; decimal units, 1 GB = 10⁶ KB)

> Per day: 5,000,000 × 2 KB = 10,000,000 KB = 10 GB/day

> Per year: 10 GB × 365 = 3,650 GB ≈ 3.65 TB

> With HDFS replication factor 3: 3.65 TB × 3 ≈ 10.95 TB of disk per year

> Average rate: 5,000,000 / 86,400 s ≈ 58 events/s; assumed sale-day peak of 5× ≈ 290 events/s

> ≈ 10 GB/day, ≈ 11 TB/year of raw disk ⇒ needs a distributed, scale-out design

#### The plan, dimension by dimension

| Dimension | Plan | Example tools |
|---|---|---|
| **1. Ingestion** | Real-time **streaming** for clicks and app events; **batch** (nightly) for order database and social media exports. Validate format at entry; keep a copy of raw data. Handle peaks with a message queue (buffer). | Kafka / Flume (streams), Sqoop (from RDBMS), social media APIs |
| **2. Storage** | **Data lake** (HDFS / cloud object storage) holds raw data of all types. **NoSQL document store** for customer profiles (flexible fields); **column-family store** for high-volume event history; **data warehouse** for clean, structured reporting data. Hot data on fast disks, old data archived. | HDFS, MongoDB, Cassandra / HBase, Hive |
| **3. Data quality** | Remove **duplicates** (same customer from web, app and social), **validate** email and phone formats, standardise dates, city names and currency, fill or flag **missing values**, detect **outliers** (e.g. order value of ₹99 lakh). Link one customer across channels by email or phone (entity resolution). | Spark jobs, validation rules, data profiling |
| **4. Operations** | **Filter** (active customers), **join** (profile + orders + events), **aggregate** (spend per month, visits per week), **sort / top-N** (best customers), sentiment analysis of social posts, build the 360° view and feed ML models. | Spark, Hive SQL, MapReduce |
| **5. Scalability** | **Scale out** by adding commodity nodes; **partition / shard** data by date and customer id; **replicate** (factor 3) for fault tolerance; auto-scale compute on sale days. | Hadoop / YARN cluster, cloud auto-scaling |
| **6. Security** | **Encryption** at rest and in transit (TLS); **authentication** (Kerberos) and **role-based access control** (analyst sees masked data); **masking / anonymisation** of personal data; audit logs; customer consent and data retention rules as required by India's Digital Personal Data Protection Act, 2023. | Kerberos, Apache Ranger, TLS, encryption keys |

- **Outcome**: personalised offers, churn alerts, faster customer support, and marketing measured by real behaviour.
- **Why not a single RDBMS**: variety (JSON, text, images), volume (TBs per year) and velocity (hundreds of events per second at peak) exceed one relational server.

> **Mnemonic "I Saw Queen Operate Scaled Security"** = Ingestion, Storage, Quality, Operations, Scalability, Security.

> **Quick recall** Sources → ingest (stream + batch) → lake + NoSQL → clean and dedupe → join and aggregate into a 360° view → reports and ML; scale out with partitions and replication; secure with encryption, RBAC, masking, audit.

### 2.14 Real-world data science example and advanced techniques

Example: a streaming service (like Netflix) deciding which shows to put in front of each user. (har user ko uski pasand ki film)

> **Definition:** A **recommendation system** is a data science application that predicts which items (movies, products, songs) a user is likely to prefer, using the user's past behaviour and the behaviour of similar users.

**Fig 2.27 · A recommendation system walked through the five data science steps**

Diagram labels: Question: what should each user watch next? | Acquire: viewing history, ratings, searches, device, time | Prepare: clean logs, remove bots, build user × show matrix | Report: A/B test results, watch-time dashboards | Act: personalised home page for every user

Draw it: six boxes top to bottom, ovals at both ends; write the step name first in each box.

- **Well-known fact**: Netflix ran the **Netflix Prize** (2006–2009), a public competition with a US$1 million prize for improving its rating-prediction accuracy by 10%; the winning solutions relied heavily on **matrix factorisation** and ensembles of many models.
- Netflix has described on its technology blog that it also **personalises the artwork** (thumbnail) shown for a title for each user.
- Similar systems: Amazon product suggestions, YouTube videos, Spotify playlists, Flipkart "customers also bought".

#### Advanced techniques used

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

> **Worked example: user-based collaborative filtering** (computed in Python) · ratings for 5 shows, 0 = not watched

> A = (5, 4, 0, 1, 5), B = (4, 5, 0, 1, 4), C = (1, 0, 5, 4, 1)

> Cosine similarity = (A·B) / (|A| × |B|)

> A·B = 20 + 20 + 0 + 1 + 20 = 61; |A| = √67 = 8.185; |B| = √58 = 7.616

> sim(A, B) = 61 / (8.185 × 7.616) = 0.979

> A·C = 5 + 0 + 0 + 4 + 5 = 14; |C| = √43 = 6.557; sim(A, C) = 14 / (8.185 × 6.557) = 0.261

> B is most similar to A (0.979 vs 0.261) ⇒ recommend to A the shows B rated highly that A has not watched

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

**Grouped by domain** (an exam-friendly way to organise these):

  - **Travel** — dynamic pricing, flight-delay prediction.
  - **Marketing** — cross-sell/upsell, churn prediction, sentiment analysis.
  - **Healthcare** — disease prediction, medication effectiveness.
  - **Sales** — discount offers, demand forecasting.
  - **Credit & insurance** — claims prediction, fraud & risk detection.
  - **Automation** — self-driving cars, pilotless drones.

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

Real-time acquisition means the reading, the processing and the response all happen while the event is still going on, not hours later. (jab ho raha hai, usi waqt pakdo)

> **Definition: Real-time data acquisition** is collecting sensor data and processing it within a fixed time limit, called the **deadline**, so that the result is available while the physical process is still running.

**Fig 3.1 · One cycle of a real-time acquisition loop: every step must finish before the next tick**

Diagram labels: Timer tick (fixed interval) | Read sensor (take a sample) | Convert with ADC | Process: scale, filter, check limits | Output: display, alarm or control action | Log the sample to memory | Wait for next tick, then repeat

Draw it: oval at top, 5 process boxes in a column with arrows, a shaded box for the output step, oval at the bottom; arrow back up to the top oval for the loop.

- **Deadline**: the time allowed for one full cycle. With a sampling rate $f_s$ the sample period is $T_s = \frac{1}{f_s}$, and the whole loop must finish within $T_s$. (agla sample kab aayega)
- **Hard real time**: missing a deadline is a failure, for example a patient ventilator alarm or an airbag controller.
- **Soft real time**: an occasional late result is tolerable, for example a live chart on a laptop screen.
- **Latency**: the delay between the event and the output. It must be small enough for the use.
- **Sampling rate**: samples per second. The sampling theorem gives the minimum: $f_s \ge 2 f_{max}$, where $f_{max}$ is the highest frequency in the signal.
- **Steady timing**: the gap between samples must stay the same (small jitter). Uneven gaps distort any frequency measured from the data.
- **Buffer**: data keeps arriving while the processor is busy, so samples wait in memory until they are handled.

| Point | Real-time acquisition | Offline (batch) acquisition |
|---|---|---|
| When the data is used | While the process runs | After the test, or later |
| Deadline | Fixed and must be met | None |
| Response | Can raise an alarm or drive a control output | Analysis only |
| Main design concern | Timing and latency | Storage size and file format |
| Example | ICU patient monitor | Weather readings downloaded next day |

Examples from practice:

- **Patient monitor**: ECG and oxygen readings are drawn live, and an alarm sounds when a limit is crossed.
- **Industrial process**: a furnace temperature loop reads a thermocouple and changes the heater power on every cycle.
- **Weather station**: temperature, humidity and wind are sampled at regular intervals, shown live and also logged for later study.

> **Example: sampling rate for a vibration sensor**

> Highest frequency in the signal: 2 kHz.

> Minimum sampling rate: $f_s \ge 2 \times 2\ \text{kHz} = 4\ \text{kS/s}$.

> Chosen rate: 10 kS/s (a safe margin above the minimum, a design choice).

> Sample period: $T_s = \frac{1}{10\,000} = 100\ \mu\text{s}$.

> Each cycle of read, convert, process and output must take less than 100 µs.

> **Common mistake:** real time does not mean fast. A very fast system that sometimes misses its deadline is not real-time. The test is "on time every time".

> **Quick recall** Real time = result before the deadline; deadline = $1/f_s$; minimum rate $f_s \ge 2 f_{max}$; hard real time = a miss is a failure, soft = a late result is tolerated.

### 3.2 Review of transducers

Every measurement starts with a transducer, the device that touches the physical quantity and turns it into something electrical. (pehli kadi: cheez ko bijli ke signal mein badlo)

> **Definition:** A **transducer** is a device that converts one form of energy into another, usually into an electrical signal, so that a physical quantity (the **measurand**) can be measured, recorded or processed.

**Fig 3.2 · Active and passive transducers, with examples**

Diagram labels: Transducers | Active (generates its own output) | Thermocouple | Piezoelectric | Photovoltaic cell | Passive (needs external excitation) | RTD | Thermistor | Strain gauge | LVDT | Potentiometer

Draw it: root box at top, two boxes below it (Active, Passive), then the examples under each as a row of small boxes.

- **Sensor and transducer**: the class notes treat the two words as the same input device ("a sensor is also called a transducer"). In a DAS, the primary sensing element senses the quantity and gives an electrical output. (dono shabd class mein ek hi cheez ke liye)
- **Active transducer**: its output comes from the measurand itself, with no external supply. The thermocouple produces an emf from a temperature difference (Seebeck effect); a piezoelectric element produces charge under force or pressure; a photovoltaic cell produces a voltage from light.
- **Passive transducer**: its electrical property changes, and an external supply or excitation is needed to read the change. An RTD changes resistance with temperature; a strain gauge changes resistance with strain; an LVDT needs an AC excitation.
- **Analog or digital output**: analog output is a continuous voltage, current or resistance; digital output is a coded or pulsed signal, such as an encoder.
- **Primary or secondary** (textbook split): the primary element senses the measurand and moves or deforms; the secondary element converts that motion or deformation into an electrical signal. In a DAS the two together form the one sensing element described above.
- **By measurand**: the quantities a DAS measures are temperature, voltage, current, strain and pressure, shock and vibration, distance and displacement, RPM, angle and discrete events, and weight. Other measurands include light and images, sound, mass, position and speed.

#### Static characteristics (steady input)

- **Accuracy**: closeness of the reading to the true value.
- **Precision**: closeness of repeated readings to each other.
- **Sensitivity**: change in output for a unit change in input, for example mV per °C.
- **Linearity**: how close the output stays to a straight line through the input range.
- **Resolution**: the smallest change in the input that gives a visible change in the output.
- **Hysteresis**: the output for the same input differs when the input is approached from below and from above.
- **Drift**: slow change of the output at a constant input, over time.

Range (span) is also a static term: the range is the lowest to highest measurable input, and the span is the highest minus the lowest.

> **Mnemonic All Pupils Study Like Really Hard Daily** = Accuracy, Precision, Sensitivity, Linearity, Resolution, Hysteresis, Drift (static characteristics).

#### Dynamic characteristic

- **Response time**: how quickly the output follows a change in the input. A slow sensor smooths out fast changes and can miss them.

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

Selection criteria, in short:

- Range and span of the measurand.
- Accuracy, sensitivity and linearity needed.
- Response time for the fastest change expected.
- Working environment: temperature, humidity, vibration, corrosion.
- Output form, so the signal conditioner can take it directly.
- Size, mounting, cost and calibration effort.

> **Example: sensitivity of an illustrative sensor**

> Output: 0 V at 0 °C and 1.0 V at 100 °C.

> Sensitivity $= \frac{\Delta V}{\Delta T} = \frac{1.0\ \text{V}}{100\ \text{°C}}$.

> $= 0.01\ \text{V/°C} = 10\ \text{mV/°C}$. (Illustrative numbers, not a real device.)

> **Common mistake:** do not write the sensor and the transducer as two separate blocks of the chain. In a DAS they are the same first element.

> **Quick recall** Transducer converts the measurand, usually to electrical; active makes its own output, passive needs excitation; static: accuracy, precision, sensitivity, linearity, resolution, hysteresis, drift; dynamic: response time.

### 3.3 Introduction to instrumentation systems

An instrumentation system is a chain of small jobs: sense, convert, manipulate, transmit, present. Each job has one element, and the chain ends with a reading a person or a machine can use. (naapo, badlo, saaf karo, bhejo, dikhao)

> **Definition:** An **instrumentation system** is an arrangement of functional elements that together sense a physical quantity, convert and condition it, transmit it, and present it in a usable form.

**Fig 3.3 · Functional elements of a temperature instrument, with a Pt100 as the sensor**

Diagram labels: Primary sensing element | Pt100 senses temperature | Variable conversion | bridge: resistance to voltage | Variable manipulation | amplifier and scaling | Data transmission | cable or bus | Data presentation | display, recorder or PC

Draw it: five boxes in a row joined by arrows, each with its name and a small label; shade the last box.

- **Primary sensing element**: the first element, in contact with the measurand. It senses the quantity (a bulb, a diaphragm, a thermocouple junction, a strain gauge). This is the sensor (transducer) of 3.2: it senses the quantity and gives an electrical output. (sabse pehle cheez ko chhoota hai)
- **Variable conversion element**: converts the sensed quantity into a form that is easy to process, usually electrical. A bridge turns a resistance change into a small voltage change.
- **Variable manipulation element**: changes the size or shape of the signal: amplifying, filtering, scaling or linearising. In a DAS this job is done by the signal conditioner (3.6).
- **Data transmission element**: carries the signal to where it is needed, by cable, wireless link, or a bus to a controller.
- **Data presentation element**: shows or records the result: a pointer meter, a digital display, a chart recorder, or a file on a computer.

> **Mnemonic Some Cats Make Tasty Pizza** = Sensing, Conversion, Manipulation, Transmission, Presentation (the five elements in order).

> **Example: Pt100 temperature instrument at 100 °C**

> Sensing: $R_T = R_0(1 + \alpha T) = 100 \times (1 + 0.00385 \times 100)$.

> Sensing result: $R_T = 138.5\ \Omega$.

> Conversion: the bridge turns the change from 100 Ω into a small voltage.

> Manipulation: the amplifier scales that voltage to a standard range.

> Transmission and presentation: the value is sent to a controller and shown as 100 °C.

> Five elements, five jobs, one reading.

#### How the functional elements map to a DAS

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

Instruments differ in two ways: the kind of signal they handle, and how much of the work the operator does by hand. (signal kaisa hai, aur kaam kaun karta hai)

> **Definition:** An **analog instrument** works on a continuous signal and shows its reading on a moving scale or pen; a **digital instrument** works on coded numbers and shows its reading as digits. The class notes use this analog and digital split for data acquisition systems.

**Fig 3.4 · Two ways to classify instrumentation systems**

Diagram labels: Instrumentation systems | By signal | Digital: coded numbers; digital multimeter, digital DAS | By operation | Manual: operator sets range, reads and writes the value | Intelligent: microprocessor with self-check and calibration

Draw it: root box at top, two boxes (By signal, By operation) below, then two or three leaf boxes under each.

#### Analog or digital

- **Analog**: the signal is continuous, so the reading can take any value. A pointer on a scale moves smoothly.
- **Digital**: the signal is a number. The ADC gives a code, and the display shows digits.
- **Resolution**: an analog reading is limited by the scale marks and by reading by eye. A digital reading is limited by the number of bits or digits.
- **Noise**: a digital signal is coded, so small noise on the line does not change the stored value, while analog signals pick up noise directly.
- **Copies**: a digital record can be copied without loss; an analog record (tape, chart) loses quality with each copy.

| Point | Analog instrument | Digital instrument |
|---|---|---|
| Signal | Continuous voltage or current | Coded numbers |
| Display | Pointer and scale | Digits or a screen |
| Limit on reading | Scale marks, reading error | Number of bits or digits |
| Storage and transfer | Chart or magnetic tape | Files, network, computer |
| Example | Analog voltmeter, paper chart recorder | Digital multimeter, digital DAS |

#### Manual, automatic or intelligent

Instruments are also grouped by how much of the work the operator does.

- **Manual**: the operator selects the range, takes each reading and writes it down.
- **Automatic**: the system takes a set of readings in a fixed sequence and records them, with no operator for each sample. A data logger is an example.
- **Intelligent**: a microprocessor inside the instrument adds self-test, self-calibration, linearisation, auto-ranging and digital communication (see 3.5).

> **Common mistake:** "automatic" does not mean "intelligent". An automatic instrument follows a fixed sequence. An intelligent instrument also checks itself and corrects its own readings.

> **Quick recall** Analog = continuous signal, pointer; digital = coded numbers, digits; manual = operator does each step; automatic = fixed sequence, no operator per sample; intelligent = microprocessor with self-check and calibration.

### 3.5 Data acquisition system and its use in intelligent instrumentation

A data acquisition system (DAS) takes many sensor signals, turns them into numbers, and stores, shows and analyses them in a computer. (bahut sensors, ek computer, ek record)

> **Definition:** A **data acquisition system** is the set of hardware and software that measures physical phenomena with sensors, converts the signals to digital form, and performs conversion, storage, transmission and processing of the data.

**Fig 3.5 · Digital DAS: the measurement chain from sensor to computer**

Diagram labels: Transducer | measures | Signal conditioner | amplify, filter | Multiplexer | one channel at a time | Sample and hold | holds the level | ADC | analog to digital | Computer | store, show, analyse

Draw it: six boxes in a row with arrows, the last box shaded; write one short label under each box.

- **Four core parts** (class notes): sensors, signal conditioning, analog-to-digital converter, and a computer with DAQ software for logging and analysis.
- **Compared with tape and paper** (class notes): data acquisition is distinct from earlier recording to tape or paper charts. The signals are converted from analog to digital and then recorded to a digital medium such as ROM, flash media or hard disk drives.
- **Multi-channel signal conditioning**: a typical DAS has several channels of conditioning circuitry between the sensors and the A/D subsystem, one channel per sensor.
- **Multiplexer**: connects one of many channel inputs to the shared path at a time, so one ADC can serve many channels.
- **Sample and hold**: a circuit between the multiplexer and the ADC that keeps the level steady during conversion. Fig 3.5 shows it as a block; its job is set out in 3.6.
- **What the computer does**: stores the stream, scales the codes into engineering units, draws the waveform, and produces reports.

#### Single-channel and multi-channel

- **Single-channel DAS**: one sensor, one conditioner and one converter path. Used when one quantity is measured.
- **Multi-channel DAS**: many sensors share the same ADC through a multiplexer, or each has its own conditioner. Used in testing a vehicle or a machine, where many points are measured together.

> **Example: data rate of an 8-channel DAS**

> 8 channels, each at 1 000 samples per second, each sample 12 bits.

> Bit rate: 8 × 1 000 × 12 = 96 000 bit/s = 96 kbit/s.

> Byte rate: 96 000 ÷ 8 = 12 000 B/s = 12 kB/s.

> In one hour: 12 000 × 3 600 = 43.2 MB (rough; headers and timestamps not counted).

#### Analog DAS and digital DAS

The class notes divide DAS into analog and digital systems. The analog one has no ADC, so its output goes straight to display and recorders.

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

A digital DAS performs three operations (class notes): acquisition of the analog signals, conversion of the analog signals into digital data, and processing of the digital data.

#### What makes an instrument intelligent

- **Self-calibration**: the instrument checks its zero and gain against a reference and corrects them.
- **Linearisation**: the instrument corrects a non-linear sensor output, using a stored table or a formula.
- **Auto-ranging**: the instrument chooses the gain or measurement range by itself.
- **Diagnostics**: the instrument detects faults such as a broken sensor wire.
- **Communication**: the instrument sends its readings over a bus or network.

> **Mnemonic Smart Lines Are Dependable, Connected** = Self-calibration, Linearisation, Auto-ranging, Diagnostics, Communication.

#### Uses

- Product testing: automobiles, aircraft, medical devices, large machinery (class notes). Measured data replaced subjective opinions, such as a test driver's view of a suspension.
- Biomedical and aerospace applications (class notes).
- Six capabilities, present in different proportions: data recording, data storing, real-time visualisation, post-recording review, data analysis, and report generation.

A data logger is a stand-alone DAS with its own memory and battery; the full comparison is in 3.12.

> **Common mistake:** an analog DAS is not "a DAS with no sensor". The analog DAS also has a transducer; only the ADC is missing.

> **Quick recall** DAS = sensors, conditioning, multiplexer, ADC, computer; analog DAS has no ADC; intelligent instrument = self-calibration, linearisation, auto-ranging, diagnostics, communication.

### 3.6 Blocks of a DAS in detail

Each block of a DAS has one job and leaves the signal in a known form for the next block. Learn the job and the output form of each block, and the whole chain can be drawn from memory. (har block ka ek kaam, aur output ka roop yaad rakho)

> **Definition:** The **blocks of a DAS** are the stages that carry a physical signal from the transducer to digital storage or display. Each stage amplifies, selects, holds, converts, stores or shows the signal in one defined way.

#### Stage 1: from the quantity to a clean signal

**Fig 3.7 · Stage 1: transducer and signal conditioner**

Diagram labels: Physical quantity | temperature, force | mV or mA, small | Transducer | converts to electrical | noisy, weak | Signal conditioner | clean, scaled voltage

Draw it: three boxes in a row with two labelled arrows between them; shade the conditioner box.

- **Transducer**: converts the measurand to an electrical signal. Its output may be a few millivolts, a current, or a resistance.

**Signal conditioner**: prepares the sensor output for digitising. Its tasks are:

  - **Amplification**: raises a small signal, for example a few millivolts, to a nominal level such as 0 to 5 V.
  - **Filtering**: removes electrical interference and noise. The four basic filters are low-pass (rolls off above a frequency), high-pass (passes frequencies above a value), band-pass (passes a band) and band-reject (stops a band).
  - **Isolation**: separates the sensor circuit electrically from the rest of the system, for safety and to avoid ground loops.
  - **Linearisation**: corrects a non-linear sensor such as a thermocouple so that the output is proportional to the measurand.
  - **Excitation**: supplies the voltage or current that a bridge or RTD needs.

#### Stage 2: select, hold and convert

**Fig 3.8 · Stage 2: channel select, hold and convert**

Diagram labels: Multiplexer | one channel | one at a time | Sample and hold | freezes the level | held voltage | ADC | n-bit code | digital word | Digital code

Draw it: four boxes in a row with three labelled arrows; shade the last box.

- **Multiplexer**: selects one of the channel inputs and passes it on. It only switches; it does not convert.
- **Sample and hold**: takes a snapshot of the voltage and holds it steady while the ADC works. Its terms (acquisition, hold, droop) are in 3.9.
- **ADC**: converts the held voltage into an n-bit code. Its resolution is set by the number of bits $n$.

> **ADC resolution:** the smallest voltage step, one LSB, is $\text{LSB} = \frac{V_{FS}}{2^{n}}$, where $V_{FS}$ is the full-scale input range and $n$ the number of bits. A rounding converter has a quantization error of $\pm \frac{1}{2}\,\text{LSB}$. A truncating converter has an error between 0 and 1 LSB.

> **Example: 10-bit ADC on a 0 to 5 V input**

> Levels: $2^{10} = 1024$.

> $\text{LSB} = \frac{5}{1024} = 0.0048828125\ \text{V} = 4.883\ \text{mV}$.

> Rounding error limit: $\pm \frac{1}{2} \times 4.883 = \pm 2.441\ \text{mV}$.

> Input 2.5 V: code $= 2.5 / 0.0048828 = 512$, binary 1000000000.

> Input 3.3 V (truncating): $3.3 / 0.0048828 = 675.84$, code 675, binary 1010100011. Decoded value $675 \times 0.0048828\ \text{V} = 3.2959\ \text{V}$, error $3.3 - 3.2959 = 0.0041\ \text{V} = 4.1\ \text{mV}$ (less than one LSB).

> Same input with a rounding converter: code 676, decoded 3.3008 V, error $-0.78$ mV.

> Resolution 4.883 mV per step; the code for 3.3 V is 675 (truncating) or 676 (rounding).

#### Stage 3: the sampling rate

- **Sampling rate** $f_s$ is how often the ADC takes a value. It is not the resolution, which is the number of bits.
- **Minimum**: for a 1 kHz signal, $f_s \ge 2\ \text{kHz}$. At 2 kHz there are 2 samples per cycle, the theoretical minimum with no margin. In practice the signal is sampled several times faster, for example 5 to 10 times the signal frequency (a design choice, not a fixed standard).
- At 8 kHz there are 8 samples per cycle, one every 125 µs. At 10 kHz there are 10 samples per cycle, one every 100 µs (10 kHz is an illustrative choice).

> **Example: multiplexed ADC throughput**

> One ADC at 100 kS/s, shared by 8 channels.

> Per-channel rate: $100\ \text{kS/s} \div 8 = 12.5\ \text{kS/s}$.

> Each channel gets a new sample every 80 µs (8 slots of 10 µs each).

The ADC slots of 10 µs are the same 100 kS/s shared among channels. The sample-and-hold keeps each value steady for the duration of one conversion.

#### Stage 4: process, store, display

**Fig 3.9 · Stage 4: processor feeds storage and display; DAC drives an actuator for control**

Diagram labels: Processor | (MCU or PC) | From ADC | Storage | SSD / HDD | Display | or recorder | DAC | digital to analog | Actuator | valve, motor

Draw it: a central box (Processor) with an input arrow from the left; three arrows from its right side to Storage, Display and DAC stacked on the right; an arrow from DAC to a last box, Actuator.

- **Processor**: a microcontroller or PC that scales codes into engineering units, applies calibration, averages readings, checks alarm limits and computes FFT graphs.
- **Storage**: an SSD or HDD streams the data from the ADC to permanent storage, so it can be analysed after the test. Files are exported as CSV or UNV (class notes).
- **Display**: waveforms are drawn as Y/T graphs against a grid, with numeric readouts, bar-graph meters and FFT frequency graphs (class notes).
- **DAC**: the digital-to-analog converter runs the other way. It turns a digital control value back into an analog voltage or current for a valve, motor or heater.

> **Mnemonic Tom Can Make Some Awesome Pictures Stored Digitally** = Transducer, Conditioner, Multiplexer, Sample-hold, ADC, Processor, Storage, Display (the measurement chain in order; the DAC is the return path for control).

> **Common mistake:** the multiplexer is not a converter, and sampling rate is not resolution. The ADC converts. The sampling rate sets how often; the number of bits sets how finely each value is measured.

> **Quick recall** Transducer, conditioner (amplify, filter, isolate, linearise), multiplexer (select one), sample and hold (freeze), ADC (code), processor, storage and display; DAC goes back to analog for control. LSB = $V_{FS}/2^n$.

### 3.7 Signal conditioners: differential and instrumentation amplifiers

The sensor output is only a few millivolts, noisy and often non-linear. The conditioner fixes it before the ADC sees it. (sensor ka signal kamzor, shor wala aur tedha hota hai)

> **Definition: Signal conditioning** is the set of circuits that take the raw output of a transducer and **amplify, filter, linearise, isolate and excite** it, so that it becomes a clean voltage in the range the ADC can digitise.

**Fig 3.10 · Signal conditioning chain between sensor and ADC**

Diagram labels: Sensor | mV, noisy | Amplify | small to volts | Filter | remove noise | Linearise and isolate | clean signal | ADC | volts to number

Draw it: five boxes in one row with arrows; shade the ADC box at the end.

- **Amplification**: raises the millivolt signal to a usable level, for example 20 mV to 5 V.
- **Filtering**: removes electrical noise and unwanted frequencies. Mains pickup at 50 Hz is the usual case in India. (bijli ki hum)
- **Linearisation**: corrects the non-linear output of sensors such as thermocouples and thermistors.
- **Isolation**: separates the sensor circuit electrically from the computer. It protects the computer and breaks ground loops.
- **Excitation**: supplies a stable voltage or current to passive sensors such as bridges and RTDs. (sensor ko bijli dena)
- **Scaling and offset**: maps the sensor range onto the input range of the ADC.

#### Four basic filter types

A filter is named by the band it passes. (kaunsi frequency pass hogi)

**Fig 3.11 · The four basic filter types**

Diagram labels: Signal filters | Low-pass: passes below cut-off fc, rolls off above | High-pass: passes above fc, blocks below | Band-pass: passes one band between two cut-offs | Band-reject (notch): blocks one band between two cut-offs

Draw it: root box "Signal filters", four leaf boxes below it, one per type.

- Cut-off frequency fc is the point where the output falls to 70.7 percent of the input amplitude (the -3 dB point).
- Low-pass is the usual choice before an ADC: it keeps the signal and removes noise above the signal band.

#### Differential amplifier (DA)

- **Two inputs, one output**: the output is proportional to the difference V2 - V1.
- **Common-mode rejection**: a voltage that appears equally on both inputs (noise, ground shift) is largely cancelled.
- **One op-amp and four matched resistors**: R1 = R3 and R2 = R4. Mismatch spoils the rejection.

> **Output:** $V_o = \frac{R_2}{R_1}\,(V_2 - V_1)$ with R1 = R3 and R2 = R4.

**Fig 3.12 · Differential amplifier: one op-amp, four matched resistors, output (R2/R1)(V2 - V1)**

Diagram labels: R1 | V1 | - | + | Vo | R2 | R3 | V2 | R4 | Matched pairs: R1 = R3, R2 = R4

Draw it: op-amp triangle; V1 to the minus input through R1; V2 to the plus input through R3; feedback R2 from output to minus input; R4 from plus input to ground; write R1 = R3 and R2 = R4.

- **CMRR** (common-mode rejection ratio) = $\frac{A_d}{A_c}$, where Ad is the differential gain and Ac the common-mode gain.
- In decibels: $20\log_{10}\frac{A_d}{A_c}$ dB. A larger value means better rejection.
- **Limits**: the input resistors load the sensor (low input impedance), and any mismatch lowers CMRR.

> **Example**

> R1 = R3 = 10 kΩ, R2 = R4 = 100 kΩ, V1 = 1.00 V, V2 = 1.25 V.

> Gain $\frac{R_2}{R_1} = \frac{100}{10} = 10$, so $V_o = 10 \times (1.25 - 1.00) = 2.5$ V.

> Ad = 10 (the gain R2/R1 = 10) and Ac = 0.01 give CMRR $= \frac{10}{0.01} = 1000$.

> In decibels: $20\log_{10}(1000) = 60$ dB.

> Vo = 2.5 V; CMRR = 1000, which is 60 dB.

#### Instrumentation amplifier (IA)

- **Three op-amps**: two input buffers (A1, A2) joined by a gain resistor Rg, followed by a difference stage (A3).
- **High input impedance**: the inputs go straight into the plus pins of the first stage, so the sensor is not loaded.
- **One resistor sets the gain**: Rg alone changes the gain. R1, R2 and R3 stay fixed, so matching is not disturbed.
- **High CMRR**: used for weak signals from bridges and thermocouples.

> **Output:** $V_o = \left(1 + \frac{2R_1}{R_g}\right)\frac{R_3}{R_2}\,(V_2 - V_1)$

**Fig 3.13 · Three-op-amp instrumentation amplifier: stage 1 sets the gain with Rg, stage 2 is a difference amplifier**

Diagram labels: + | - | V1 | V2 | Rg | R1 | R2 | R3 | Vo | Stage 1: 1 + 2R1/Rg | Stage 2: R3/R2

Draw it: two input triangles with Rg joining their minus inputs, a third triangle on the right; R2 inputs and R3 feedback in stage 2; label stage 1 and stage 2.

> **Example**

> Rg = 1 kΩ, R1 = 12 kΩ, R2 = 10 kΩ, R3 = 100 kΩ.

> Stage 1 gain: $1 + \frac{2 \times 12}{1} = 25$.

> Stage 2 gain: $\frac{R_3}{R_2} = \frac{100}{10} = 10$.

> Total gain: $25 \times 10 = 250$.

> Bridge output 20 mV: $V_o = 250 \times 0.020 = 5.0$ V, the full 0 to 5 V range of the ADC.

> Change only Rg to 2 kΩ: stage 1 gain $1 + \frac{24}{2} = 13$, total gain 130.

> Gain 250 with Rg = 1 kΩ; output 5.0 V for a 20 mV input.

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

An ADC turns a voltage into a number. Resolution is how many steps the input range is split into. (voltage ko number mein badalna)

> **Definition:** An **analog-to-digital converter (ADC)** takes a continuous voltage, **samples** it at regular instants, **quantizes** each sample to the nearest of 2^n levels, and **encodes** the level as an n-bit binary code.

**Fig 3.14 · Sampling and quantization: a 3-bit ADC (8 levels) on a 0 to 5 V sine; each step is one LSB = 0.625 V**

Diagram labels: 5 V | 0 V | time | dashed: analog input solid: 3-bit output | LSB = 0.625 V

Draw it: axes first; dashed sine curve from 2.5 V centre to 0.1 V and 4.9 V peaks; then the solid staircase, flat across each sample, jumping to the nearest level.

#### Three steps: sampling, quantization, encoding

1. **Sampling**: read the input at instants spaced 1/fs apart. fs is the sampling rate in samples per second (Hz).
2. **Quantization**: round each sample to the nearest of 2^n levels. The difference is the quantization error.
3. **Encoding**: write the level number in binary using n bits.
- **Resolution**: n bits give 2^n levels. 8-bit gives 256, 10-bit gives 1024, 12-bit gives 4096.
- **LSB** (least significant bit, one step): LSB = V_FS / 2^n, where V_FS is the full-scale range.
- **Quantization error**: at most ±½ LSB when the ADC rounds to the nearest level.
- **Sampling theorem**: fs ≥ 2 f_max. Below this rate a false, lower frequency appears in the samples (aliasing). Designers usually sample several times above 2 f_max; that margin is a design choice, not part of the theorem.
- **Multiplexed ADC**: one ADC shared by many channels through a multiplexer (see the last heading of this topic).

> **Example: 10-bit ADC on 0 to 5 V**

> Levels = 2^10 = 1024.

> LSB = 5 V / 1024 = 4.8828 mV.

> Maximum quantization error = ±½ LSB = ±2.44 mV.

> Input 3.3 V: code = round(3.3 V / 4.8828 mV) = round(675.84) = 676.

> 676 in binary = 1010100100.

> Quantized voltage = 676 × 4.8828 mV = 3.3008 V. Error = 3.3000 - 3.3008 = -0.78 mV, inside ±2.44 mV.

> Code 676 (1010100100); LSB 4.8828 mV; error -0.78 mV (rounded to 2 decimals).

> **Example: sampling a 1 kHz tone**

> Minimum rate = 2 × 1 kHz = 2 kHz (sampling theorem).

> Chosen rate fs = 10 kHz gives 10 samples per cycle, one sample every 100 µs.

> fs = 10 kHz is five times the minimum of 2 kHz.

#### Flash ADC (parallel)

- Input is compared with 2^n - 1 reference levels at the same time.
- 3-bit flash needs 7 comparators; 8-bit flash needs 255.
- Fastest type (one comparison step), but the hardware and power grow quickly with n.

**Fig 3.15 · Flash ADC: all comparators work in parallel, then an encoder gives the binary code**

Diagram labels: Analog input Vin | Resistor ladder gives 2^n - 1 reference levels | 2^n - 1 comparators compare all at once | Priority encoder | n-bit binary output

Draw it: input at top, reference ladder and comparator bank as one box, encoder box, binary output at bottom.

#### Successive approximation (SAR)

- A binary search: the SAR sets one bit at a time, starting from the MSB (most significant bit).
- Each trial value from the DAC is compared with Vin; the bit is kept if the trial is less than or equal to Vin, otherwise cleared.
- Takes n clock cycles per conversion. Uses one comparator, one DAC and a SAR register. Common in data acquisition.

**Fig 3.16 · Successive approximation ADC: the DAC output is compared with Vin, one bit at a time**

Diagram labels: Vin | comparator | + | - | SAR logic | SAR register | DAC | n-bit output code

Draw it: comparator triangle at top left; DAC box bottom left; SAR register and SAR logic on the right; arrows: comparator to logic, logic to register, register to DAC, DAC back to comparator.

> **Example: 4-bit SAR, Vfs = 5 V, Vin = 3.3 V**

> Bit weights for 5 V: 2.5 V, 1.25 V, 0.625 V, 0.3125 V (MSB first).

| Step | Code tried | Trial voltage | Trial at most Vin? | Bit kept |
|---|---|---|---|---|
| 1 | 1000 | 2.5000 V | yes | 1 |
| 2 | 1100 | 3.7500 V | no | 0 |
| 3 | 1010 | 3.1250 V | yes | 1 |
| 4 | 1011 | 3.4375 V | no | 0 |

> Output 1010 = 10, which is 3.125 V. Four clock cycles for a 4-bit conversion.

#### Dual-slope (integrating) ADC

- Phase 1: the input is integrated for a fixed time t1.
- Phase 2: a reference of opposite polarity is integrated until the integrator output returns to zero. The time t2 is counted.
- Slow, because it has two phases. Integration averages out noise: if t1 is a whole number of 20 ms periods (one cycle of 50 Hz mains), mains hum is rejected.

> **Result:** $V_{in} = V_{ref}\,\frac{t_2}{t_1}$

**Fig 3.17 · Dual-slope ADC: the integrator output rises for the fixed time t1, then falls until it reaches zero after t2**

Diagram labels: output | phase 1: input, time t1 = 1000 counts | phase 2: reference, t2 = 360 | peak

Draw it: time axis; one rising ramp to a peak; then a falling ramp to zero; mark t1 under the first ramp and t2 under the second.

> **Example**

> Vref = 2.5 V, t1 = 1000 clock counts, t2 = 360 clock counts measured.

> Vin = Vref × t2/t1 = 2.5 × 360/1000 = 0.9 V.

> Vin = 0.9 V.

#### Counter (ramp) ADC

- A counter drives a DAC. The count rises by one each clock cycle until the DAC output reaches Vin; the count is the output code.
- Simple and cheap, but slow: up to 2^n - 1 clock cycles per conversion.

**Fig 3.18 · Counter ADC: increase and compare repeat until the DAC output reaches Vin**

Diagram labels: Start | Reset counter to 0 | Increase counter by 1 (repeat the compare) | DAC output at least Vin? | Stop: count = digital output

Draw it: oval Start, four process or decision boxes top to bottom, oval Stop; draw a loop arrow from the decision "No" back to the increase box.

> **Example: 8-bit counter ADC, Vfs = 5 V, Vin = 3.3 V**

> LSB = 5 V / 256 = 19.53 mV.

> Count 168: DAC = 168 × 19.53 mV = 3.2813 V, less than 3.3 V, so continue.

> Count 169: DAC = 169 × 19.53 mV = 3.3008 V, at least 3.3 V, so stop.

> Output 169 (10101001). Worst case is 255 clock cycles.

#### Comparison of the four ADC types

| Type | Method | Clock cycles per conversion | Speed | Hardware | Typical use |
|---|---|---|---|---|---|
| Flash | All comparators at once | About 1 | Fastest | 2^n - 1 comparators | Very high-speed sampling |
| SAR | Binary search with a DAC | n | Medium to fast | One comparator, DAC, register | General data acquisition |
| Dual-slope | Integrate, then de-integrate | Two phases, count depends on input | Slow | Integrator, counter | Digital multimeters, noisy places |
| Counter (ramp) | Count until DAC matches Vin | Up to 2^n - 1 | Slow | Counter, DAC, comparator | Simple low-cost systems |

#### DAC in brief

- A DAC turns a digital code D into a voltage: $V_{out} = V_{ref}\,\frac{D}{2^n}$ (unipolar form).
- Used for control outputs such as set-points and actuator drive, and inside SAR and counter ADCs.

#### Multiplexed ADC

- A multiplexer connects one of many analog inputs to the single ADC at a time. One ADC then serves N channels, which is cheaper than one ADC per channel.
- The class notes give two options: a single converter per channel, or one multiplexed ADC shared by several channels (the notes say both are used).
- The notes' analog block diagram feeds the multiplexer output to three devices: visual display, graphic recorder and magnetic recorder. The digital recorder is the last block of the digital chain, not a fourth multiplexer output.
- Cost: the channels are sampled one after another. With R conversions per second and N channels, each channel gets R/N samples per second.
- Example (assumed rate): 100,000 conversions per second shared by 8 channels gives 12,500 samples per second per channel.
- Chain in the class notes (digital DAS): transducer, signal conditioner, multiplexer, signal converter, A/D converter, digital recorder. A programmer sends timing to the multiplexer, converter and ADC.

> **Mnemonic F-S-D-C**: Flash (all at once, 2^n - 1 comparators), SAR (Steps: n trials), Dual slope (two slopes), Counter (Count up to 2^n - 1).

> **Common mistake:** the class notes say the multiplexer "acts as a parallel to serial converter". That wording is loose. A multiplexer is a many-to-one selector: it selects one channel at a time and does not convert analog to digital. Write it as: many inputs, one output, one selected at a time.

> **Quick recall** Levels = 2^n; LSB = V_FS / 2^n; error at most ±½ LSB; fs ≥ 2 f_max. SAR takes n steps; flash uses 2^n - 1 comparators; counter takes up to 2^n - 1 cycles.

### 3.9 Sample and hold

The ADC needs a steady voltage while it converts. A sample-and-hold freezes the input for that time. (conversion ke time input ko sthir rakhna)

> **Definition:** A **sample-and-hold (S/H)** circuit **samples** the analog input (switch closed, the hold capacitor follows the input), then **holds** the captured voltage (switch open) while the ADC converts.

**Fig 3.19 · Sample-and-hold: input buffer, switch, hold capacitor, output buffer. Switch closed = sample; switch open = hold**

Diagram labels: Vin | buffer | switch | sample / hold | C (hold) | Vout

Draw it: Vin into a buffer triangle, then a switch box, a node with a capacitor (two plates) to ground, then a second buffer triangle and Vout. Label the switch "sample / hold".

#### Why it is needed

- A successive-approximation ADC takes several clock cycles. If the input moves during that time, the result is wrong.
- Example: a 1 kHz sine of 5 V peak has a maximum slope of 2πfA = 2π × 1000 × 5 = 31,416 V/s.
- In 12 µs (12 cycles of a 1 MHz clock) the input changes by 31,416 × 12 × 10⁻⁶ = 0.377 V, which is about 309 LSB of a 12-bit, 5 V ADC.

**Fig 3.20 · S/H output follows the input while sampling and stays flat while holding**

Diagram labels: 5 V | 0 V | time | dashed: input solid: S/H output (droop exaggerated)

Draw it: dashed sine; the solid line follows the sine in a short track part at each sample instant, then runs flat (a hold step) until the next sample.

#### Terms to define

- **Acquisition time**: the time the capacitor needs to charge to the new input value within the required accuracy (½ LSB).
- **Aperture time**: the delay between the hold command and the switch actually opening. Its variation is the aperture jitter.
- **Droop rate**: the slow fall of the held voltage, caused by leakage current. $\frac{dV}{dt} = \frac{I_{leak}}{C}$
- **Hold step (pedestal)**: a small jump in the output when the switch opens, because of the charge the switch injects.
- **Feedthrough**: a part of the changing input leaks through the switch capacitance to the output while the circuit is in hold.

> **Example: droop check for a 12-bit, 5 V ADC**

> C = 0.1 µF, I_leak = 2 nA: dV/dt = 2 × 10⁻⁹ / (0.1 × 10⁻⁶) = 0.02 V/s = 20 mV/s.

> Droop during a 10 ms hold = 20 mV/s × 0.010 s = 0.2 mV.

> LSB = 5 V / 4096 = 1.2207 mV, so ½ LSB = 0.6104 mV. Droop 0.2 mV is below ½ LSB, so it is acceptable.

> Longest hold that keeps droop within ½ LSB: t = (½ LSB) × C / I_leak = 0.6104 mV × 0.1 µF / 2 nA = 30.5 ms.

> Conversion takes 12 cycles × 1 µs = 12 µs, much less than 30.5 ms.

> With I_leak = 10 nA the droop in 10 ms is 1.0 mV, which is above ½ LSB, so the error would be larger than the quantization error.

> With 2 nA leakage the hold is good. With 10 nA it is not.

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

A pressure reading is a chain: diaphragm strain, then millivolts from a bridge, then gain, then an ADC code, then bar on the screen. (strain se mV, mV se gain, gain se code, code se bar)

> **Definition:** A **pressure measurement DAS** uses a pressure sensor to turn pressure into a small voltage, conditions that voltage (bridge, instrumentation amplifier, filter), digitises it (sample-and-hold and ADC), and lets a processor convert the code to pressure, then display and log it.

#### Step 1: choose the sensor

- **Strain-gauge diaphragm (metal foil)**: gauges bonded to a diaphragm. Pressure bends the diaphragm, the gauges strain, and their resistance changes. Gauge factor about 2 for metal foil.
- **Piezoresistive (semiconductor) gauges**: diffused into a silicon diaphragm. Much larger gauge factor than metal foil (the exact value depends on the device), but more temperature-sensitive, so it needs compensation.
- Choose by pressure range, accuracy, temperature range, size and cost.

#### Step 2: the bridge

- A full bridge uses four active gauges, one in each arm. Gauges on one diagonal stretch together; gauges on the other diagonal compress together.
- Output: $V_o = V_{ex} \cdot GF \cdot \varepsilon$ for a full bridge, which is four times the quarter-bridge output $\frac{V_{ex}}{4} GF \varepsilon$.

**Fig 3.21 · Full bridge: G1 and G3 on one diagonal, G2 and G4 on the other; Vo = Vex × GF × strain**

Diagram labels: G1 | G2 | G3 | G4 | Vo+ | Vo- | +Vex | 0 V

Draw it: a diamond with corners top (+Vex), right (Vo+), bottom (0 V), left (Vo-); put one resistor box on each side; label G1 top-right, G2 bottom-right, G3 bottom-left, G4 top-left.

#### Step 3: the complete chain

**Fig 3.22 · Pressure DAS: sensor, conditioning, digitising, processing**

Diagram labels: Pressure | Diaphragm with strain gauges (strain, change in R) | Full bridge: mV output, Vex = 5 V | Instrumentation amplifier: gain 250 | Low-pass filter (anti-alias) | Sample-and-hold and 12-bit ADC | Processor: code to bar, display, log

Draw it: pressure input oval, seven boxes top to bottom with arrows; shade the processor box.

#### Step 4: design numbers

- **Assumed specification** (for this exercise only): range 0 to 10 bar, full-scale strain 2000 µε, gauge factor 2, excitation Vex = 5 V.
- **Bridge output at full scale**: 5 × 2 × 0.002 = 0.020 V = 20 mV.
- **Gain needed**: 5 V / 20 mV = 250.
- **Amplifier resistors**: Rg = 1 kΩ, R1 = 12 kΩ, R2 = 10 kΩ, R3 = 100 kΩ. Gain = (1 + 2 × 12 / 1) × (100 / 10) = 25 × 10 = 250.
- **Sampling**: pressure assumed to change up to 20 Hz, so fs ≥ 40 Hz. Choose 200 Hz. The anti-alias filter cut-off sits above 20 Hz and well below fs/2 = 100 Hz.

> **Example: 12-bit ADC, 0 to 5 V, 10 bar full scale**

> LSB = 5 V / 4096 = 1.2207 mV.

> Pressure per LSB = 10 bar / 4096 = 0.00244 bar = 2.44 mbar.

> Bridge output = 2 mV per bar × pressure. Output after gain = 250 × bridge output. Code = round(output / LSB).

| Pressure | Bridge output | Amplifier output | ADC code | Code back to bar (code × 10 / 4096) |
|---|---|---|---|---|
| 3 bar | 6 mV | 1.500 V | 1229 | 3.000 bar |
| 5 bar | 10 mV | 2.500 V | 2048 | 5.000 bar |
| 8 bar | 16 mV | 4.000 V | 3277 | 8.000 bar |

> Processor rule: pressure (bar) = code × 10 / 4096.

> **Common mistake:** a 12-bit ADC has codes 0 to 4095, so 10 bar (code 4096) is outside the converter. Treat the top of the range as code 4095, or scale the range to 9.99 bar.

- **Calibration**: the processor applies an offset and a gain correction (from a known-pressure test) before showing bar.
- **Logging**: each code is stored with a time stamp, so the record can be checked later.

> **Quick recall** Strain gauges on a diaphragm, full bridge (20 mV at full scale), instrumentation amplifier (gain 250, 5 V), low-pass filter, S/H and 12-bit ADC, processor: bar = code × 10 / 4096.

### 3.11 Designing a temperature measurement system using DAS

Temperature sensors give very different signals: microvolts, millivolts, ohms or a ready voltage. The conditioning changes with the sensor. (har sensor ka output alag hai)

> **Definition:** A temperature DAS converts temperature into an electrical signal with a sensor, conditions it (bridge, amplifier, cold-junction compensation or linearisation, filter), digitises it with a sample-and-hold and ADC, and lets a processor convert the code to °C for display and logging.

#### Step 1: choose the sensor

| Sensor | Electrical output | Linearity | Conditioning needed | Typical use |
|---|---|---|---|---|
| Thermocouple | Voltage, about 41 µV/°C for type K near room temperature | Non-linear | Amplifier, cold-junction compensation, linearisation | Wide temperature range, furnaces, engines |
| RTD (Pt100) | Resistance: 100 Ω at 0 °C, α = 0.00385 /°C | Close to linear over a moderate range | Bridge or current excitation, IA, lead compensation | Accurate lab and process measurement |
| Thermistor (NTC) | Resistance, falls sharply as temperature rises | Strongly non-linear | Bridge, linearisation | Narrow to moderate range, high sensitivity |
| LM35 | Voltage, 10 mV per °C | Linear | Amplifier or direct to ADC, no cold junction | Simple low-cost monitoring, limited range |

> **Mnemonic T-R-T-L**: Thermocouple (microvolts, needs cold junction), RTD (ohms, linear-ish), Thermistor (ohms, steep, non-linear), LM35 (10 mV per °C).

#### Step 2: the chain

**Fig 3.23 · Temperature DAS chain: sensor, conditioning, digitising, processing**

Diagram labels: Temperature | Sensor (TC, RTD, thermistor or LM35) | Bridge (RTD) or cold-junction sensor (TC) | Instrumentation amplifier | Linearise (table or formula), filter | ADC (10 or 12 bit) | Processor: counts to °C, display, log

Draw it: temperature oval, six boxes top to bottom with arrows; the TC branch goes through a cold-junction sensor box.

#### Cold-junction compensation (thermocouple)

- A thermocouple gives a voltage that depends on the difference between the hot junction (measured) and the cold (reference) junction.
- Measure the cold-junction temperature with a separate sensor (for example an IC sensor), convert it to an equivalent voltage, and add it to the thermocouple voltage.
- Without compensation: a cold junction at 25 °C makes the reading about 25 °C too low. Check: 25 °C × 41 µV/°C = 1.03 mV, which the system reads as 25 °C of temperature.

#### Step 3: the design examples

> **Example 1: Pt100 at 100 °C**

> R_T = R_0 (1 + αT) = 100 × (1 + 0.00385 × 100).

> R_T = 100 × 1.385 = 138.5 Ω.

> Near 0 °C the change is 0.385 Ω per °C, so the bridge and amplifier must resolve small resistance changes.

> Pt100 = 138.5 Ω at 100 °C (50 °C gives 119.25 Ω).

> **Example 2: LM35 at 25 °C and 100 °C, 10-bit ADC on 0 to 5 V**

> LSB = 5 V / 1024 = 4.8828 mV. One LSB = 4.8828 mV / 10 mV per °C = 0.4883 °C.

> At 25 °C: output = 10 mV × 25 = 250 mV. Code = round(250 / 4.8828) = round(51.2) = 51.

> Back-calculation: 51 × 4.8828 mV = 249.02 mV, which the processor reads as 249.02 / 10 = 24.90 °C.

> At 100 °C: output = 1000 mV. Code = round(1000 / 4.8828) = round(204.8) = 205. Reading: 205 × 4.8828 / 10 = 100.10 °C.

> Codes 51 (25 °C, reads 24.90 °C) and 205 (100 °C, reads 100.10 °C). Rule: °C = code × 0.4883.

- **Sensor selection** also depends on response time, accuracy, cost, the environment and the size of the sensor.
- **Processor**: stores the conversion (for example a table for the thermistor) and corrects the reading before display.

> **Common mistake:** reading the LM35 output as a temperature. The output is a voltage (10 mV per °C). The processor must scale it to °C; the ADC only gives counts.

> **Quick recall** TC: microvolts plus cold-junction compensation. RTD: R = R0(1 + αT), Pt100 gives 138.5 Ω at 100 °C. LM35: 10 mV per °C. Always convert counts to °C in the processor.

### 3.12 Data logger

A data logger is a DAS that runs on its own. It records on a timer and you collect the file later. (akela chalta hai, time par record karta hai, file baad mein nikalte hain)

> **Definition:** A **data logger** is a stand-alone, usually battery-powered data acquisition device. It measures one or more sensor channels at set intervals, time-stamps each reading and stores it in internal memory for later download and analysis.

**Fig 3.24 · Data logger blocks: the data path (top row) and the support blocks (below)**

Diagram labels: Sensors | channels | Signal conditioning | amplify, filter | MUX + ADC | one channel at a time | Microprocessor | time stamp, record | Memory | internal store | Real-time clock | gives the time stamp for each record | Battery and power | runs the logger without mains | Communication | USB, serial or network download | Display (optional) | shows the latest reading

Draw it: five boxes in a row with arrows (sensors to memory); below it four cards, each joined to the microprocessor box above.

#### Working steps

**Fig 3.25 · Working cycle of a data logger, repeated at each sampling interval**

Diagram labels: Clock signal at each sampling interval | Multiplexer selects channel 1; conditioning; ADC converts | Repeat for each channel in turn | Microprocessor adds time stamp and channel number | Record written to memory | Sleep until next interval, then repeat

Draw it: oval at the top, five process boxes, oval at the bottom; write "repeat" beside the arrow back to the top.

- **Channels**: the number of sensor inputs. The multiplexer and one ADC serve them in turn.
- **Sampling interval**: the time between two records, set by the real-time clock (for example every 60 s).
- **Storage**: records = memory size / bytes per record. The memory limits how long data can be kept before download.
- **Power**: battery operation lets the device stand alone in the field. Between records the processor can sleep to save power.
- **Communication**: data is downloaded by USB, serial or network, then exported (for example to CSV) for analysis.

> **Example: how long a 1 MB memory lasts (assumed record layout)**

> Record = 4 channels × 2 bytes + 4-byte time stamp = 12 bytes.

> Records per day at one record per 60 s = 24 × 60 = 1440. Bytes per day = 1440 × 12 = 17,280 bytes (about 17.3 kB).

> Records in 1 MB (1,048,576 bytes) = 1,048,576 / 12 = 87,381 (rounded down).

> Days = 87,381 / 1440 = 60.7 days.

> About 60 days of data before the memory is full, with this layout.

#### Data logger and DAS compared

| Point | DAS (computer-based) | Data logger |
|---|---|---|
| Operation | Usually connected to a computer | Stand-alone, runs without a PC |
| Display and analysis | Real-time display and analysis on the PC | Little or no real-time display; analysis after download |
| Storage | Hard disk or large storage on the PC | Internal memory, limited in size |
| Power | Mains, with the computer | Battery, portable |
| Processing | Full PC software | Small microprocessor with basic functions |
| Typical use | Lab tests and process monitoring with an operator | Long-term or remote monitoring |

- Applications of data loggers: weather stations, cold-chain monitoring (temperature of stored food or medicine), industrial and laboratory monitoring over long periods.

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

Data analysis answers a question with data. The first decision is the type of question, because the type of question picks the technique. (sawaal kis tarah ka hai, usi se technique chuni jaati hai)

> **Definition: Data analysis** is the process of inspecting, cleaning, transforming and modelling data to find useful information, to answer a question and to support a decision.

**Steps of the analysis** (the same five steps as the data science process in Unit II, section 2.5):

1. **Acquire**: collect the data from its sources.
2. **Prepare**: remove duplicates, fill or drop missing values, correct invalid values.
3. **Analyse**: explore the data (summary statistics, plots), choose a technique, build the model and test it.
4. **Report**: show the results in a form the decision maker can read.
5. **Act**: take the decision and measure its effect.

**Fig 4.1 · Map of the techniques in this unit, grouped by what kind of data they use**

Diagram labels: Data analysis techniques | Supervised learning | (labelled data) | Classification | (output is a category) | Decision tree | Naive Bayes | Regression | (output is a number) | Linear regression | Unsupervised learning | (no labels) | Clustering | k-means | Hierarchical | Association rules | Apriori | Recommendation | Collaborative filtering | Graph analysis | PageRank | Shortest path

Draw it: one root box at top, four boxes under it (supervised, unsupervised, recommendation, graph). Under supervised, two boxes (classification, regression). Under unsupervised, two boxes (clustering, association). Add the leaf names in small text.

- **Supervised learning**: every training example has a label, the correct answer. The algorithm learns the mapping from input to label. The notes split it into **classification** (categorical output) and **regression** (numerical output).
- **Unsupervised learning**: no labels. The algorithm looks for structure in the data, such as groups (clustering) or items that occur together (association rules).
- **Reinforcement learning**: the algorithm learns by taking actions in an environment and getting feedback. It is named in the notes but is not a technique of this unit.
- **Semi-supervised learning**: a few labels are used together with many unlabelled points. The notes call it useful for novelty detection.

| Point of comparison | Supervised | Unsupervised |
|---|---|---|
| Input data | Labelled (input and correct output) | Unlabelled (input only) |
| Goal | Predict the output for new inputs | Find structure in the data |
| Examples | Decision tree, linear regression | k-means, Apriori |
| Evaluation | Compare predictions with known labels (accuracy, RMSE) | No labels to compare with; judge the groups or rules by their meaning and measures such as support |

**Four types of analytics**: the same data can be analysed to answer four different questions. Each type needs more work than the one before it.

**Fig 4.2 · The four types of analytics in order of effort**

Diagram labels: Descriptive | What happened? | Summary of past sales by city. | Diagnostic | Why did it happen? | Sales fell where stock ran out. | Predictive | What will happen? | Forecast of next month's demand. | Prescriptive | What should we do? | Restock plan for each city.

Draw it: four boxes in a row, each with its name on top and the question below it. Shade the last box.

| Type | Question it answers | Typical technique |
|---|---|---|
| Descriptive | What happened? | Averages, counts, charts |
| Diagnostic | Why did it happen? | Drill-down, correlation, comparison of groups |
| Predictive | What will happen? | Classification, regression |
| Prescriptive | What should be done? | Optimisation and rules built on a predictive model |

> **Example: the 5 bills of the notes (section 4.5)**

> Descriptive: diapers are in 4 of the 5 bills, beer in 3.

> Predictive: of the bills with diapers, 3 of 4 also contain beer, so the rule Diapers gives Beer has confidence 0.75.

> Prescriptive: place beer near diapers and offer a bundle.

> Each step uses the output of the one before it. Only the last step changes what the shop does.

> **Mnemonic Category, Number, Group, Basket**: classification predicts a category, regression predicts a number, clustering forms groups, association finds the items in a basket that go together.

> **Common mistake:** calling clustering a classification. Classification needs labelled examples. Clustering works on unlabelled data and creates the groups itself.

> **Quick recall** Labels given: supervised (classification, regression). No labels: unsupervised (clustering, association). Four analytics: descriptive, diagnostic, predictive, prescriptive.

### 4.2 Classification

A classifier learns from records whose class is already known, then names the class of a new record. (purane labelled records se naya record ka class batana)

> **Definition: Classification** is a supervised learning task in which a model learned from labelled records assigns each new record to one of a fixed set of **classes** (categories). The output is categorical.

**Steps of building and testing a classifier**:

**Fig 4.3 · Train and test flow of a classifier**

Diagram labels: Labelled records | input with known class | Split: 80% train, 20% test | Train the model on the 80% | Predict the class of each test record | Compare with the known classes | Accuracy and confusion matrix

Draw it: six boxes down the page with arrows between them. Put the test records on their own side so they never reach the training step.

- **Training set**: the part of the labelled data used to build the model (80% in the notes' example).
- **Test set**: the part held back. It is used only to measure the model on records it has not seen.
- **Validation set**: a third part used to tune the model. The notes use a plain train and test split.

**k-fold cross-validation** is used when the data set is small. The notes give these steps:

1. Split the data randomly into k subsets (for example 5).
2. Keep one subset aside and train the model on the other k minus 1 subsets.
3. Test the model on the subset kept aside and record the error.
4. Repeat until every subset has been the test set once.
5. Average the k recorded errors. This average is the cross-validation error.

#### Decision tree

A decision tree asks one question at each node and follows the answer down to a leaf that gives the class. (har node par ek sawal, jawab ke hisaab se aage)

> **Definition:** A **decision tree** is a tree-like model in which each internal node tests one variable, each branch is one outcome of the test, and each leaf (terminal node) gives a class. It can perform classification or regression.

**Fig 4.4 · Decision tree from the class notes: the day is a go day only if the shampoo is finished and it is not raining**

Diagram labels: Out of shampoo? | Is it raining? | Do not go | Go | Yes | No

Draw it: root box at top, a Yes branch to the left and a No branch to the right. Under "Is it raining?" draw Yes to a Do not go box and No to a Go box. Label each arrow.

**Parts of a tree**: the **root node** is the first test at the top. **Internal nodes** are the later tests. **Branches** are the outcomes of a test. **Leaf nodes** (terminal nodes) hold the final class. A tree with at most two children at each node is a binary tree.

**Steps to build a decision tree** (notes):

1. **Choose a variable** for the node. Pick the variable that separates the classes best, measured by information gain (below).
2. **Assign the data to nodes**. Each branch gets the records that have that outcome. Repeat the choice on each child node until no useful split is left.
3. **Prune the tree**. Remove branches that do not improve accuracy on new data. A pruned tree is smaller and overfits less.

**Measures for choosing a variable**:

- **Entropy**: $H(S) = -\sum p_i \log_2 p_i$, where $p_i$ is the share of records in class $i$. Entropy is 0 for a pure node and 1 for a 50-50 split of two classes.
- **Information gain**: $IG(S,A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$, the drop in entropy when the data is split on variable $A$.

> **Worked example: 9 days, class = go to market**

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

> Entropy of all 9 days: 3 Yes and 6 No. $H(S) = -\frac{3}{9}\log_2\frac{3}{9} - \frac{6}{9}\log_2\frac{6}{9} = 0.9183$

> Split on Out of shampoo. Yes: 5 days (3 Yes, 2 No), entropy $0.9710$. No: 4 days (all No), entropy 0. $IG(S,\text{Shampoo}) = 0.9183 - \frac{5}{9}(0.9710) - \frac{4}{9}(0) = 0.3789$

> Split on Raining. Yes: 3 days (all No), entropy 0. No: 6 days (3 Yes, 3 No), entropy 1. $IG(S,\text{Raining}) = 0.9183 - \frac{3}{9}(0) - \frac{6}{9}(1) = 0.2516$

> Shampoo has the higher gain (0.3789 against 0.2516), so it becomes the root.

> Under Shampoo = Yes, the 5 days split on Raining. Raining = Yes gives days 1 and 6 (both No). Raining = No gives days 2, 5 and 8 (all Yes). Both are pure leaves, so the tree stops. This is the tree in Fig 4.4.

> New day with shampoo finished and no rain: follow Yes, then No, to the leaf "Go". Answer: go to the market.

> **Common mistake:** reading the notes' algorithm list. The third algorithm is written as "Zero (developed by J.R. Quinlan)". The name is garbled. Quinlan developed ID3, C4.5 and C5.0, and the description (maximise information gain) fits those. CHAID stands for Chi-squared Automatic Interaction Detection; the notes print "Automation".

**Decision tree algorithms** (notes): CART (investigates all kinds of variables, classification and regression); the Quinlan family (maximises information gain); CHAID (for discrete, qualitative variables only).

#### Naive Bayes classifier

Naive Bayes counts how often each attribute value appears in each class, then picks the class with the largest product. (har class ka score nikaalo, sabse bada jeeta)

1. Prior of each class: $P(c) = \frac{\text{count of class } c}{N}$.
2. For each attribute value $x_i$ of the new record, find $P(x_i \mid c)$ from the counts inside class $c$.
3. Score each class: $P(c) \prod_i P(x_i \mid c)$. The "naive" assumption is that the attributes are independent given the class.
4. Pick the class with the largest score. Dividing by the sum of the scores gives probabilities.

> **Example on the 9-day table: new day has shampoo finished (Yes) and no rain (No)**

> Class Yes (3 days): $P(\text{Yes}) = \frac{3}{9}$, $P(\text{Shampoo}=\text{Yes} \mid \text{Yes}) = \frac{3}{3}$, $P(\text{Raining}=\text{No} \mid \text{Yes}) = \frac{3}{3}$. Score $= \frac{3}{9} \cdot 1 \cdot 1 = 0.3333$

> Class No (6 days): $P(\text{No}) = \frac{6}{9}$, $P(\text{Shampoo}=\text{Yes} \mid \text{No}) = \frac{2}{6}$, $P(\text{Raining}=\text{No} \mid \text{No}) = \frac{3}{6}$. Score $= \frac{6}{9} \cdot \frac{2}{6} \cdot \frac{3}{6} = 0.1111$

> Normalise: $P(\text{Yes} \mid x) = \frac{0.3333}{0.3333 + 0.1111} = 0.75$ and $P(\text{No} \mid x) = 0.25$.

> Predicted class: Yes (go to the market), with probability 0.75.

If a count is 0, the product becomes 0 for that class. Two fixes: add 1 to every count (Laplace smoothing), or use the m-estimate $\frac{n_c + m p}{n + m}$.

#### Other classifiers (one line each)

- **k-nearest neighbours**: the class is the majority class among the k closest training records.
- **Support vector machine**: finds the boundary between classes that keeps the largest margin from the nearest records.
- **Random forest**: many decision trees vote on the class.
- **Logistic regression**: a classifier with a linear score passed through a sigmoid (see 4.3).

#### Confusion matrix and accuracy

A confusion matrix counts right and wrong predictions for each class, so the errors are visible and not hidden inside one accuracy number.

> **Example (illustrative counts, 100 test records, class Yes = positive)**

|  | Predicted Yes | Predicted No |
|---|---|---|
| Actual Yes | TP = 40 | FN = 10 |
| Actual No | FP = 5 | TN = 45 |

> Accuracy $= \frac{TP + TN}{TP + TN + FP + FN} = \frac{40 + 45}{100} = 0.85$ (85%)

> Precision $= \frac{TP}{TP + FP} = \frac{40}{45} = 0.889$

> Recall $= \frac{TP}{TP + FN} = \frac{40}{50} = 0.80$

> F1 score $= \frac{2 \cdot \text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}} = 0.842$

> Accuracy 85%, error rate 15%, precision 88.9%, recall 80%.

> **Common mistake:** measuring accuracy on the training records. The model has seen them, so the score is too high. Measure on the test set or with cross-validation.

> **Mnemonic Split, Train, Predict, Compare, Measure** = the five steps of the train and test flow.

> **Quick recall** Classifier = labelled data, test set, class output. Tree: root, branches, leaves; choose variable by information gain, assign data, prune. Naive Bayes: prior times likelihoods, largest score wins.

### 4.3 Regression

Regression predicts a number. It draws the straight line through the points that makes the total squared error as small as possible. (number predict karna, sabse kam galti wali line)

> **Definition: Regression** is a supervised learning task whose output is a continuous numerical value. **Linear regression** models the output as a straight-line function of the input: $\hat{y} = \beta_0 + \beta_1 x$, where $\beta_0$ is the intercept and $\beta_1$ the coefficient (slope) of the predictor $x$.

The notes write the same model as $y = b_0 + b x + e$, where $e$ is the residual error. This unit uses $\beta$ for the coefficients, as in the ML notes.

- **Residual**: $e_i = y_i - \hat{y}_i$, the observed value minus the predicted value.
- **Ordinary least squares (OLS)**: the coefficients are chosen to minimise the sum of squared residuals, $SSE = \sum e_i^2$.
- Coefficients of the least squares line:

$\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2} \qquad \beta_0 = \bar{y} - \beta_1 \bar{x}$

**Fig 4.5 · Five points and the least squares line (computed in the worked example below)**

Diagram labels: 1 | 2 | 3 | 4 | 5 | 6 | hours studied (x) | test score (y) | fitted: y = 2.2 + 0.6x

Draw it: two axes with arrows, five dots, one straight line that passes near all of them. Mark the line with its equation.

> **Worked example: hours studied (x) and test score (y), 5 students**

| $x$ | $y$ | $x-\bar{x}$ | $y-\bar{y}$ | $(x-\bar{x})(y-\bar{y})$ | $(x-\bar{x})^2$ | $\hat{y} = 2.2 + 0.6x$ | $e = y-\hat{y}$ | $e^2$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | -2 | -2 | 4 | 4 | 2.8 | -0.8 | 0.64 |
| 2 | 4 | -1 | 0 | 0 | 1 | 3.4 | 0.6 | 0.36 |
| 3 | 5 | 0 | 1 | 0 | 0 | 4.0 | 1.0 | 1.00 |
| 4 | 4 | 1 | 0 | 0 | 1 | 4.6 | -0.6 | 0.36 |
| 5 | 5 | 2 | 1 | 2 | 4 | 5.2 | -0.2 | 0.04 |
| Sum |  |  |  | 6 | 10 |  |  | 2.40 |

> Means: $\bar{x} = 3$, $\bar{y} = 4$.

> $\beta_1 = \frac{6}{10} = 0.6$ and $\beta_0 = 4 - 0.6 \times 3 = 2.2$. Line: $\hat{y} = 2.2 + 0.6x$.

> Sum of squared errors $SSE = 2.40$. Total sum of squares $SST = \sum (y_i - \bar{y})^2 = 6$.

> $R^2 = 1 - \frac{SSE}{SST} = 1 - \frac{2.40}{6} = 0.60$

> $RMSE = \sqrt{\frac{1}{n}\sum e_i^2} = \sqrt{\frac{2.40}{5}} = 0.69$

> Adjusted $R^2 = 1 - (1 - R^2)\frac{n-1}{n-p-1} = 1 - 0.40 \times \frac{4}{3} = 0.47$ (n = 5 records, p = 1 predictor)

> Prediction for x = 6: $\hat{y} = 2.2 + 0.6 \times 6 = 5.8$

> Line: $\hat{y} = 2.2 + 0.6x$. R² = 0.60, RMSE = 0.69, adjusted R² = 0.47. Prediction for 6 hours: 5.8.

**Reading the metrics**: RMSE is in the same unit as y, so 0.69 means the typical error is about 0.7 marks. A lower RMSE is better. Adjusted R² is the share of the variation explained, corrected for the number of predictors; a higher value is better. The notes say both must be computed on new test data, not on the data used to fit the line.

#### Types of regression

**Fig 4.6 · Types of regression named in the class notes**

Diagram labels: Regression | Simple linear | one predictor x | Multiple linear | x1, x2,... predictors | Non-linear | polynomial, spline | Penalised | ridge, lasso | Logistic | output is a class, not a number

Draw it: a root box "Regression" with five child boxes in a row. Put the small grey text under each child.

- **Simple linear**: one predictor. The worked example above is this type.
- **Multiple linear**: $\hat{y} = \beta_0 + \beta_1 x_1 + \beta_2 x_2$. An **interaction effect** means the effect of $x_1$ depends on the value of $x_2$; the notes give the example of one predictor making another more effective.
- **Non-linear** (polynomial, spline): used when the points follow a curve. Check the fit before using a straight line (diagnostics).
- **Model selection**: compare models with different predictor sets, using best subsets or stepwise selection, and keep the one with the lowest prediction error.
- **Penalised regression**: ridge and lasso add a penalty for large coefficients, which keeps the model simple when there are many predictors.
- **Component-based**: principal component regression and partial least squares first summarise correlated predictors into a few new variables, then fit the line on those.
- **Logistic regression**: the score $z = \beta_0 + \beta_1 x$ is passed through the sigmoid $\sigma(z) = \frac{1}{1+e^{-z}}$, which gives a value between 0 and 1. Read the value as a probability and assign a class with a cut-off, usually 0.5.

#### Linear and logistic regression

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

Clustering groups records that are similar to each other, with no labels given in advance. The algorithm decides the groups. (bina label ke similar records ko ek group mein rakhna)

> **Definition: Clustering** (cluster analysis) is an unsupervised learning task that divides an unlabelled data set into groups, called **clusters**, so that points in the same cluster are similar and points in different clusters are not. Each cluster gets a cluster ID.

**Fig 4.7 · Clustering methods named in the class notes**

Diagram labels: Clustering methods | Partitioning | non-overlapping groups, centroid based | k-means | mean-shift | Hierarchical | tree of merges | Agglomerative (bottom-up) | Density-based | dense regions, any shape | DBSCAN | Distribution model-based | Gaussian distributions | EM with GMM | Fuzzy | soft: membership in several clusters | Fuzzy c-means

Draw it: root "Clustering methods" with five child boxes. Under partitioning write k-means and mean-shift, under hierarchical write agglomerative, under the others one algorithm each.

- **Hard clustering**: each point belongs to exactly one cluster.
- **Soft clustering**: a point can belong to more than one cluster, with a membership degree for each.
- Typical uses named in the notes: market segmentation, social network analysis, image segmentation, anomaly detection, document grouping by topic, identifying cancer cells, grouping species from images, and land use in GIS data. The notes also say that Amazon and Netflix use clustering for recommendations.

#### k-means

k-means chooses k centres, assigns each point to its nearest centre, moves each centre to the mean of its points, and repeats. (k centre, paas ka centre, mean par shift, repeat)

> **Definition: k-means** is a partitioning method. It divides the data into exactly k clusters, where k is given in advance, so that the total squared distance from each point to its cluster centroid is as small as possible.

**Fig 4.8 · k-means flowchart**

Diagram labels: Start | Input: data, k, initial centres | Assign each point to the nearest centre | Move each centre to the mean of its points | Did any point change cluster? | Yes: go back to the assign step. No: stop | Stop: clusters and centres

Draw it: oval Start, parallelogram Input, boxes for assign and move, diamond for the test, then the loop arrow back to assign, and an oval Stop.

- Distance (Euclidean): $d = \sqrt{\sum (x_i - y_i)^2}$.
- Centre of cluster $j$: $\mu_j = \frac{1}{|C_j|}\sum_{x_i \in C_j} x_i$, the mean of its points.
- Objective (within-cluster sum of squares, WCSS): $J = \sum_{j=1}^{k} \sum_{x_i \in C_j} \lVert x_i - \mu_j \rVert^2$. Each iteration lowers or keeps J.
- Complexity: each iteration computes n times k distances. The notes quote the cost as linear in n.
- Advantages: simple, fast, works on large data.
- Limitations: k must be given; the result depends on the initial centres; outliers pull the centres; it finds round, similar-sized groups only.

> **Worked example (2 iterations, the Q6(b) data of the May 2025 paper)**

> Seven records: R1 (1, 1), R2 (1.5, 2), R3 (3, 4), R4 (5, 7), R5 (3.5, 5), R6 (4.5, 5), R7 (3.5, 4.5). k = 2. Initial centres C1 = (1, 1) and C2 = (5, 7).

> **Iteration 1: distances** (Euclidean, to C1 and to C2)

| Record | to C1 | to C2 | Cluster |
|---|---|---|---|
| R1 (1, 1) | 0 | 7.211 | C1 |
| R2 (1.5, 2) | 1.118 | 6.103 | C1 |
| R3 (3, 4) | 3.606 | 3.606 | C1 (tie, see note) |
| R4 (5, 7) | 7.211 | 0 | C2 |
| R5 (3.5, 5) | 4.717 | 2.500 | C2 |
| R6 (4.5, 5) | 5.315 | 2.062 | C2 |
| R7 (3.5, 4.5) | 4.301 | 2.915 | C2 |

> New centres: C1 = mean of R1, R2, R3 = (11/6, 7/3) = (1.83, 2.33). C2 = mean of R4 to R7 = (4.125, 5.375).

> **Iteration 2: distances to the new centres**

| Record | to C1 (1.83, 2.33) | to C2 (4.125, 5.375) | Cluster |
|---|---|---|---|
| R1 | 1.572 | 5.376 | C1 |
| R2 | 0.471 | 4.276 | C1 |
| R3 | 2.034 | 1.777 | C2 (moved) |
| R4 | 5.640 | 1.846 | C2 |
| R5 | 3.145 | 0.729 | C2 |
| R6 | 3.771 | 0.530 | C2 |
| R7 | 2.734 | 1.075 | C2 |

> New centres: C1 = mean of R1, R2 = (1.25, 1.5). C2 = mean of R3 to R7 = (3.9, 5.1).

> After two iterations: C1 = {R1, R2}, C2 = {R3, R4, R5, R6, R7}, centres (1.25, 1.5) and (3.9, 5.1). A third pass gives the same assignment, so the algorithm stops. WCSS = 0.625 + 7.900 = 8.525.

> Two iterations give clusters {R1, R2} and {R3... R7}. Final centres (1.25, 1.5) and (3.9, 5.1).

**Fig 4.9 · The seven records after two iterations: clusters and final centres**

Diagram labels: R1 | R2 | R3 | R4 | R5 | R6 | R7 | C1 | C2 | filled dot = cluster 1 · plain dot = cluster 2 | cross = final centre | 2 | 4 | 6 | 8 | 1 | 3 | 5 | Records R1 to R7 after two iterations

Draw it: two axes, seven dots at the coordinates in the table, two dots filled for cluster 1, two crosses for the centres (1.25, 1.5) and (3.9, 5.1).

> **Common mistake:** R3 is exactly the same distance (√13 = 3.606) from both starting centres. Any rule works for a tie; this answer puts R3 in C1 because it is the first centre. Write the rule you used in the exam.

> **Common mistake:** stopping after one iteration. The question asks for two; the centres change again in the second pass.

**k-means finds k groups that you choose**. It does not discover the true number of groups. The choice of k is a separate question (elbow method, domain knowledge).

#### Hierarchical clustering

Hierarchical clustering starts with every point as its own cluster and merges the two closest clusters again and again, which builds a tree of merges. (har point alag cluster, phir paas wale merge)

> **Definition: Agglomerative hierarchical clustering** is a bottom-up method. Each data point starts as a single cluster, the two closest clusters are merged at each step, and the result is a tree (dendrogram) of merges. The number of clusters is chosen by cutting the tree at a level.

**Fig 4.10 · Agglomerative clustering: merge steps, then cut the tree**

Diagram labels: Each point is one cluster | Merge the two closest clusters | Update the distances to the new cluster | One cluster left or k reached? | Cut the tree at the level wanted

Draw it: five boxes in a row with arrows; the diamond box has the question inside; the last box is shaded.

- No need to fix k before the run. The tree shows the groups at every level.
- Cost: the distance matrix grows with the square of the number of points, so it suits small and medium data.
- Divisive clustering is the top-down opposite: start with one cluster and split it.

#### Other methods (one line each, from the notes)

- **Mean-shift**: moves candidate centres towards the dense areas of the data; no k is needed, but the window size (bandwidth) must be chosen.
- **DBSCAN**: dense regions form clusters, sparse points are noise; clusters can have any shape. Struggles with varying densities and high dimensions.
- **EM with GMM**: each cluster is a Gaussian distribution; each point gets a probability for each cluster. Can work where k-means fails.
- **Fuzzy c-means**: soft clustering; each point has a membership coefficient for each cluster.
- **Affinity propagation**: no k needed; points send messages to each other until convergence. Its time complexity is O(N²T), the main drawback in the notes.

#### Clustering and classification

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

Association analysis finds the items that customers buy together, and writes them as rules of the form "if this, then that". (jo cheezein saath kharidi jaati hain)

> **Definition: Association rule mining** finds frequent patterns in a transaction database and expresses them as rules $A \Rightarrow B$, read "if a customer buys $A$ then the customer also buys $B$ ". $A$ is the **antecedent** (if part), $B$ the **consequent** (then part), and $A$ and $B$ are disjoint sets of items.

**Market basket**: each transaction is the set of items in one bill. The notes use this 5-transaction table, which is also used in the examples below.

| ID | Items |
|---|---|
| 1 | {Bread, Milk} |
| 2 | {Bread, Diapers, Beer, Eggs} |
| 3 | {Milk, Diapers, Beer, Cola} |
| 4 | {Bread, Milk, Diapers, Beer} |
| 5 | {Bread, Milk, Diapers, Cola} |

#### Measures

- **Itemset**: a set of one or more items. A k-itemset has k items.
- **Support count**: the number of transactions that contain the itemset.
- **Support**: $support(X) = \frac{\text{transactions containing } X}{N}$, where N is the number of transactions.
- **Confidence**: $confidence(X \Rightarrow Y) = \frac{support(X \cup Y)}{support(X)}$, the share of transactions with X that also contain Y.
- **Lift**: $lift(X \Rightarrow Y) = \frac{confidence(X \Rightarrow Y)}{support(Y)} = \frac{support(X \cup Y)}{support(X) \times support(Y)}$. Lift above 1 means X and Y occur together more often than by chance; 1 means independent; below 1 means X lowers the chance of Y.
- **Frequent itemset**: support at or above the minimum support (min_sup).
- **Strong rule**: a rule whose support and confidence are both at or above the thresholds.

> **Worked example on the 5 transactions (N = 5)**

> Counts: Bread 4, Milk 4, Diapers 4, Beer 3. Bread and Milk together: transactions 1, 4, 5, so count 3.

> Rule Bread gives Milk: support $= \frac{3}{5} = 0.60$. Confidence $= \frac{3/5}{4/5} = \frac{3}{4} = 0.75$. Lift $= \frac{0.60}{0.80 \times 0.80} = 0.9375$.

> Rule Diapers gives Beer: support $= \frac{3}{5} = 0.60$. Confidence $= \frac{3}{4} = 0.75$. Lift $= \frac{0.60}{0.80 \times 0.60} = 1.25$.

> Rule Milk gives Diapers (the notes' exercise): support $0.60$, confidence $0.75$, lift $0.9375$.

> Diapers gives Beer has lift 1.25, so buying diapers raises the chance of buying beer. Bread gives Milk has lift below 1 (0.94), so it gives no positive association.

> **Common mistake:** the notes print the lift of Bread gives Milk as 0.6/(0.8 x 0.8) = 0.9. The product is 0.64, so the lift is 0.6/0.64 = 0.9375, about 0.94. Write 0.9375 in the exam.

> **Common mistake:** reversing the antecedent in words. For the notes' rule Computer gives Anti-virus Software, [support 20%, confidence 60%], the second explanation in the notes talks about customers who buy anti-virus software. Confidence is read from the antecedent: 60% of customers who buy a computer also buy anti-virus software.

#### Apriori algorithm

Apriori counts small itemsets first and throws away any itemset with a small subset, so the large candidate sets are never counted. (chhote set pehle, kamzor set ko aage nahi le jaana)

> **Apriori property:** every subset of a frequent itemset is also frequent. Equivalently, if an itemset is infrequent, every superset of it is infrequent and can be dropped without counting.

**Fig 4.11 · Apriori: frequent itemsets first, then rules**

Diagram labels: Start: transactions, min_sup, min_conf | Count 1-itemsets; keep those with count at least min_sup | Make candidate k-itemsets from frequent (k-1)-itemsets | Drop candidates with an infrequent subset; count the rest | Any frequent itemset of size k? | Keep rules with confidence at least min_conf

Draw it: oval Start, then boxes for count, candidates, drop-and-count, a diamond for the test with a loop arrow back, then the rule step and a shaded last box.

The notes call frequent itemset generation the most costly step, because it needs a full scan of the data. Real retail data can run to gigabytes, so the pruning matters.

> **Worked example: exam question (May 2025, Q4(a)), min support 50%, min confidence 50%**

| Transaction | Items |
|---|---|
| T100 | A, C, D |
| T200 | B, C, E |
| T300 | A, B, C, E |
| T400 | B, E |

> N = 4. min_sup 50% means a count of at least 2. min_conf 50%.

> Step 1, 1-itemsets: A 2, B 3, C 3, D 1 (dropped), E 3.

> Step 2, 2-itemsets from A, B, C, E: AB 1 (drop), AC 2, AE 1 (drop), BC 2, BE 3, CE 2.

> Step 3, 3-itemsets of A, B, C, E: ABC, ABE, ACE, BCE. Prune before counting any candidate that has an infrequent 2-itemset inside it: ABC (AB infrequent), ABE (AB and AE infrequent), ACE (AE infrequent). Only BCE is left. Its 2-itemsets BC, BE and CE are all frequent, so count it: 2, keep. Four items: none.

> Frequent itemsets: A, B, C, E, AC, BC, BE, CE, BCE.

> Step 4, rules from each frequent itemset. Confidence = support of the whole set divided by support of the antecedent.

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

> Frequent itemsets: A, B, C, E, AC, BC, BE, CE, BCE. Fourteen rules, all strong at min_conf 50%. At min_conf 80%, only A gives C, B gives E, E gives B, B and C give E, and C and E give B remain.

> **Common mistake:** counting D as frequent. D appears in one transaction only (count 1 is below 2) and is dropped at step 1.

#### Collaborative filtering

Collaborative filtering predicts what a person will like from what similar people or similar items were liked. (jinke pasand milte hain, unki pasand)

> **Definition: Collaborative filtering** is a recommendation technique that predicts a user's preference for an item from the preferences of other users (user-based) or from the preferences for similar items (item-based).

**Fig 4.12 · The two kinds of collaborative filtering named in the notes**

Diagram labels: User-based | Item-based

Draw it: two boxes side by side, one for user-based and one for item-based, each with its one-line rule inside.

- The idea (notes): person A likes oranges, and person B likes oranges. A also likes apples, so B is more likely to like apples than a random person.
- User-based filtering compares the consumption history of users. Item-based filtering compares the history of items.
- Association rules and collaborative filtering both use co-occurrence. Association rules give rules with support and confidence; collaborative filtering gives a predicted preference.

#### Uses of association rules (notes)

- Changing the store layout according to trends.
- Customer behaviour analysis and catalogue design.
- Cross marketing on online stores, and customised emails with add-on sales.

> **Mnemonic S, C, L**: Support says how common, Confidence says how reliable, Lift says whether the link is real (above 1).

> **Quick recall** support(X) = count(X)/N; confidence(X gives Y) = support(X and Y)/support(X); lift = confidence/support(Y); Apriori prunes any itemset with an infrequent subset.

### 4.6 Graph analysis

Graph analysis studies data as nodes and the links between them, such as people and their friendships, or web pages and their links. (log aur unke rishte, network ka structure)

> **Definition:** A **graph** G = (V, E) is a set of **nodes** (vertices) V joined by **edges** (links) E. **Graph analysis** uses the structure of these links, such as how many edges a node has, how far apart two nodes are, and which nodes form tight groups, to answer questions about the network.

**Graph terms**:

- **Directed** edges have a direction (A to B). **Undirected** edges do not.
- **Degree** of a node: the number of edges at the node. In a directed graph: in-degree (edges coming in) and out-degree (edges going out).
- **Path**: a sequence of edges from one node to another. **Shortest path**: the path with the fewest edges (or the least total weight in a weighted graph).

Graph analysis answers questions such as: which nodes are most linked, how far apart two nodes are, and which nodes form tight groups. The tasks covered here are degree centrality, shortest path, PageRank and community detection.

#### Example graph

**Fig 4.13 · Directed graph with 3 nodes and 4 edges (A to B, A to C, B to C, C to A), used for the degree and PageRank examples**

Diagram labels: A | B | C

Draw it: three circles, A at the top, B bottom left, C bottom right. Four arrows: A to B, A to C, B to C, and a curved arrow from C back up to A.

| Node | Out-edges to | Out-degree C(node) | In-edges from | In-degree |
|---|---|---|---|---|
| A | B, C | 2 | C | 1 |
| B | C | 1 | A | 1 |
| C | A | 1 | A, B | 2 |

#### Degree centrality and shortest path

- **Degree centrality**: a node with many links is well connected. For a simple undirected graph, $C_D(v) = \frac{\deg(v)}{n-1}$, where n is the number of nodes. In the example, C has the highest in-degree (2), so it is the most linked-to node.
- **Shortest path**: the fewest edges between two nodes. From A to C the shortest path is the single edge A to C (1 edge). The path A to B to C also works but has 2 edges.
- Applications: finding the closest route in a network, the social distance between two people, and the spread of a message in a social network.

#### PageRank

PageRank gives a node a higher score when higher-scored nodes link to it, and splits each node's score among its outgoing links. (achhe log jo link karein, unka vote zyada)

> **Definition: PageRank** is the score of a node computed from the scores of the nodes that link to it. The simple form used here is $PR(A) = (1-d) + d \sum_{T_i} \frac{PR(T_i)}{C(T_i)}$, where the sum runs over the nodes $T_i$ that link to A, $C(T_i)$ is the out-degree of $T_i$, and the damping factor $d$ is usually 0.85.

> **Worked example: the graph of Fig 4.13, d = 0.85, start with PR = 1 for every node**

> Links into each node: A is linked from C (out-degree 1). B is linked from A (out-degree 2). C is linked from A (out-degree 2) and B (out-degree 1).

> **Iteration 1** (every node uses the starting values):

> $PR(A) = 0.15 + 0.85 \times \frac{1}{1} = 1.000$

> $PR(B) = 0.15 + 0.85 \times \frac{1}{2} = 0.575$

> $PR(C) = 0.15 + 0.85 \times \left(\frac{1}{2} + \frac{1}{1}\right) = 1.425$

> **Iteration 2** (every node uses the iteration 1 values):

> $PR(A) = 0.15 + 0.85 \times \frac{1.425}{1} = 1.361$

> $PR(B) = 0.15 + 0.85 \times \frac{1.000}{2} = 0.575$

> $PR(C) = 0.15 + 0.85 \times \left(\frac{1.000}{2} + \frac{0.575}{1}\right) = 1.064$

> After 2 iterations: PR(A) = 1.361, PR(B) = 0.575, PR(C) = 1.064. A has the highest score because C, which has a high score, links only to A.

> **Common mistake:** using a new value inside the same iteration. Iteration 2 must use the values from iteration 1 for all nodes, as above.

> **Common mistake:** mixing forms of PageRank. The simple form above starts with PR = 1 and the scores sum to N (here 3). The textbook form with a 1/N term starts from 1/N and the scores sum to 1. Use the form your course uses and state it.

#### Community detection

**Fig 4.14 · Three questions that graph analysis answers**

Diagram labels: Degree centrality | Which nodes have the most links? Those are the hubs. | Shortest path | What is the fewest-hop route between two nodes? | Community detection

Draw it: three boxes side by side, each with its name in bold and its question below.

- A community is a set of nodes with many edges inside it and few edges to the rest. Community detection finds such sets (for example groups of friends in a social network).
- No single community detection algorithm is named here. In the exam, state the idea (dense groups with few links outside them) and do not invent a method name.

#### Tools

- Google Pregel (2010): a large-scale graph processing system.
- Apache Giraph, Spark GraphX, and Neo4j: graph processing and graph database tools.

> **Mnemonic Degree, Distance, Dense groups, Ranking** = degree centrality, shortest path, community detection, PageRank.

> **Common mistake:** reading "degree" as the number of nodes. Degree is the number of edges at one node.

> **Quick recall** Node = vertex, edge = link. Degree = edges at a node. Shortest path = fewest edges. PR(A) = (1 - d) + d times the sum of PR(Ti)/C(Ti), d = 0.85, all nodes updated from the previous iteration.

### 4.7 MapReduce for data analysis

An analysis question becomes a MapReduce job once you decide two things: what the key is and what the value is. (key kya hai, value kya hai, yahi design hai)

> **Definition:** To run a data analysis in MapReduce, the programmer writes a **mapper** that emits (key, value) pairs for each record, an optional **combiner** that pre-aggregates those pairs on the mapper's node, a **partitioner** that decides which reducer gets each key, and a **reducer** that aggregates all values of one key. The framework does the shuffle and sort between them.

**Fig 4.15 · Word count with a combiner: the same three lines as Fig 1.18, with real keys and values at every stage (9 pairs from the mappers, 8 after the combiner)**

Diagram labels: Split | Map | Combiner | Shuffle and sort | Reduce | deer bear river | car car river | deer car bear | (deer,1) | (bear,1) | (river,1) | (car,1) | (car,2) | bear → [1,1] | car → [2,1] | deer → [1,1] | river → [1,1] | partition: hash(key) mod r | (bear, 2) | (car, 3) | (deer, 2) | (river, 2)

Draw it: five columns left to right (Split, Map, Combiner, Shuffle and sort, Reduce). Three small boxes in the first three columns, one tall box for shuffle and sort, four small boxes for reduce. Arrows between columns; label the tall box "partition: hash(key) mod r".

- **Mapper**: runs once per input record. It emits zero, one or many (key, value) pairs. In word count it emits (word, 1) for every word, so the three lines give 9 pairs.
- **Mapper rule**: avoid calling an external database for each record. Many mappers run in parallel, so they all hit that database at once and it becomes the bottleneck.
- **Combiner**: a "mini-reducer" that runs on one mapper's output before the shuffle. In Fig 4.15 it cuts 9 pairs to 8 (the mapper for "car car river" sends (car,2) and (river,1) instead of three pairs). (network par kam data jaata hai)
- **Combiner rule**: the framework may run it zero, one or many times. The job must give the same answer with or without it.
- **Reducer as combiner**: a reducer can be reused as the combiner only when the operation is associative and commutative, such as sum or maximum. A mean is not (see the worked example).
- **Partitioner**: decides the reducer for each key. The default is hash(key) mod r, where r is the number of reduce tasks. It looks at the key only and ignores the value.
- **Uneven load**: some keys have far more values than others (word frequencies are very skewed), so reducers get unequal work even when the key hash is fair.
- **Shuffle and sort**: all values of one key are brought to one reducer, and keys arrive sorted. The order of the values for one key is not guaranteed.
- **Reducer**: called once per key with the key and an iterator over its values. It emits zero or more pairs, and the output key may differ from the input key in Hadoop.
- **Output**: each reducer writes one file to HDFS, so r reducers give r output files.

#### How common analysis tasks map to MapReduce

| Analysis task | Mapper emits | Reducer does | Reducers needed? |
|---|---|---|---|
| Counting or summing (word count, sales per store) | (item, 1) or (item, amount) | Sum the values of each key | Yes |
| Searching or filtering (find the log lines with an error code) | Only the matching records | Nothing; output goes straight to HDFS | No (map-only job) |
| Sorting records by a field | (field value, whole record) | Identity: write each value out | Yes (the shuffle does the sort) |
| Join of two tables on a column | (join column, record tagged with its table) | Pair records of the two tables that share a key | Yes (reduce-side join) |

- **Secondary sort**: Hadoop sorts by key only. To get the values of one key in order (for example, sensor readings by time), move part of the value into a composite key (sensor id, time). Sort by both parts, partition by the sensor id only, and group by the sensor id only. (value ko key mein daalo)
- **Compression**: it trades CPU time for less disk and network traffic. In an inverted index, the document ids in a posting list are stored as d-gaps (differences between neighbouring ids), and Golomb or gamma codes store those small numbers in few bits.

> **Example** Average of values per key, with and without a combiner. Key "A" has values 2 and 4 in one mapper, and key "A" has value 6 in another mapper.

> Wrong: combiner averages each mapper. Mapper 1 gives mean (2 + 4) / 2 = 3. Mapper 2 gives mean 6 / 1 = 6.

> Reducer averages the two means: (3 + 6) / 2 = 4.5.

> True mean of all three values: (2 + 4 + 6) / 3 = 4.

> Right: the combiner emits (sum, count) pairs. Mapper 1 gives (6, 2), mapper 2 gives (6, 1). Reducer computes (6 + 6) / (2 + 1) = 4.

> Mean with a combiner = 4.0 only when the combiner passes on (sum, count), not the mean.

> **Mnemonic M C P S R** = "**M**y **C**ute **P**et **S**leeps **R**ight": Map, Combine, Partition, Shuffle and sort, Reduce.

> **Common mistake:** A combiner that outputs averages gives a wrong answer (4.5 instead of 4 above). Pass (sum, count) and divide once in the reducer.

> **Quick recall** Mapper emits pairs; combiner is an optional local reducer; partitioner = hash(key) mod r; shuffle and sort groups by key; reducer gets (key, values); counting needs a reducer, filtering does not.

### 4.8 MapReduce workflows

One MapReduce job makes one pass over the data. Many analysis tasks need several passes, so the output of one job becomes the input of the next. (ek job kaafi nahi, jobs ki line lagao)

> **Definition:** A **MapReduce workflow** is a set of MapReduce jobs in which the output directory of one job is the input directory of another. The jobs form a **chain** (one after another) or a **directed acyclic graph (DAG)** (some jobs depend on several earlier jobs), and each job starts only after the jobs it depends on have finished.

**Fig 4.16 · A linear workflow: three jobs in a chain, each reading the HDFS output of the one before**

Diagram labels: Job 1 | word count (Fig 1.18) | HDFS dir | Job 2 | invert, sort by count | Job 3 | map-only filter, more than 2 | Final output

Draw it: four boxes in a row joined by arrows; label each arrow "HDFS dir"; shade the last box.

- **Why chain jobs**: each job reads its whole input from HDFS and writes its whole output back to HDFS. A pipeline of several steps, or an iterative algorithm, needs one job per step.
- **Linear chain**: job 2 starts when job 1 finishes. Fig 4.16 is a chain.
- **DAG**: jobs that do not depend on each other run in parallel. A job waits for all of its parents. Fig 4.17 has two parallel jobs and one job that waits for both.
- **Driver program**: an ordinary Java program (not a MapReduce job) that submits the jobs, reads a result, decides whether to run again, and repeats. Iterative graph algorithms such as parallel breadth-first search use this pattern.
- **Counters**: a Hadoop counter counts events during a job, for example the number of nodes whose distance is still unknown. The driver reads the final value and stops the loop when it is zero.
- **JobControl**: a Hadoop library class that holds a group of jobs with their dependencies and submits each job once its dependencies have succeeded.
- **ChainMapper and ChainReducer**: let one map task run several mapper functions one after another (ChainMapper), or one reducer followed by mapper functions (ChainReducer). The intermediate data stays inside the task, so no extra HDFS write is needed between the steps.
- **Apache Oozie**: a workflow scheduler for Hadoop jobs. A **workflow** is a DAG of **action nodes** (a MapReduce job, a Hive or Pig job, a shell step) and **control nodes** (start, end, fork, join, decision, kill). A **coordinator** starts a workflow on a time schedule or when its input data arrives.

**Fig 4.17 · A DAG workflow: jobs A and B have no dependency and can run in parallel; job C starts only after both finish**

Diagram labels: Job A: visits per page | Job B: read page names | Job C: join the two

Draw it: two boxes on top side by side, one box centred below, arrows from both top boxes down into the bottom box.

**Fig 4.18 · Oozie layers: the coordinator decides when, the workflow decides what runs in which order**

Diagram labels: Coordinator | when to run: daily time or data arrival | starts | Workflow | DAG of action and control nodes | runs | Action | MapReduce, Hive, Pig or shell

Draw it: three boxes in a row, labelled arrows between them; the middle box is the workflow.

> **Example** Three-job workflow on the three lines of Fig 1.18 ("deer bear river", "car car river", "deer car bear").

> Job 1 (word count): output bear 2, car 3, deer 2, river 2.

> Job 2 (invert): the mapper emits (count, word), for example (2, bear). Shuffle and sort uses the count as key, in ascending order. Key 2 gets the values [bear, deer, river] (order not guaranteed), key 3 gets [car]. Output: (2, bear), (2, deer), (2, river), (3, car).

> Job 3 (map-only filter): the mapper keeps only lines whose count is more than 2. There is no reducer, so each mapper writes its output directly.

> Final output: 3 car. Job 2 sorts ascending by default; a descending sort needs a custom sort comparator.

> **Common mistake:** A MapReduce workflow is a DAG, never a loop. An iterative algorithm runs the same jobs again from the driver program; the jobs themselves do not form a cycle.

> **Mnemonic W** = **What** runs and in which order (workflow). **C** = **When** it runs (coordinator).

> **Quick recall** Chain = one job after another; DAG = parallel jobs joined by dependencies; JobControl submits dependent jobs; ChainMapper keeps several map steps in one task; Oozie: workflow (DAG of actions and control nodes) plus coordinator (schedule or data trigger).

### 4.9 Anatomy of a MapReduce job run

One call, `waitForCompletion()` or `submit()`, starts a long chain of steps on the cluster. Five parties do the work. (client, ResourceManager, NodeManagers, application master, HDFS)

> **Definition:** The **anatomy of a MapReduce job run** is the sequence of steps, on YARN (MapReduce 2), from job submission to job completion. The steps are carried out by the **client**, the YARN **ResourceManager**, the **NodeManagers**, the **MapReduce application master** and the distributed file system (HDFS).

**Fig 4.19 · The five independent entities in a MapReduce job run on YARN**

Diagram labels: Client | submits the job | ResourceManager | allocates containers | NodeManagers | launch and watch containers | MRAppMaster | runs one job | HDFS | shared job files

Draw it: five boxes (three in the top row, two below), each with a one-line role; the ResourceManager box shaded.

- **Client**: calls submit(), which creates the JobSubmitter and runs the submission steps.
- **ResourceManager**: the YARN master. Its scheduler allocates containers across the cluster.
- **NodeManagers**: one per worker node. They launch the containers they are given and watch them.
- **MRAppMaster**: the MapReduce application master. It runs inside a container and coordinates the tasks of one job.
- **HDFS**: holds the job JAR, the configuration, the input splits and the final output.

**Fig 4.20 · Anatomy of a job run on YARN with the numbered steps. Steps 5b, 6 and 7 happen inside NodeManager 1 and the application master; step 8 is shown on the ResourceManager box.**

Diagram labels: Client | 1 call submit() | ResourceManager | 8 allocates containers | HDFS | shared files | MRAppMaster | in NodeManager 1 | YarnChild (task JVM) | 9b launch, 11 run task | 2 get new application ID | 4 submit application | 3 copy job resources | 5a start container | 9a start container | 10 retrieve job resources

Draw it: five boxes (Client top left, ResourceManager top right, MRAppMaster in the middle, YarnChild bottom right, HDFS bottom left). Number the arrows in order: 2, 4 and 3 from the client, 5a from the ResourceManager, 9a to YarnChild, 10 back to HDFS.

#### The numbered steps

1. **Job submission** (client side). `submit()` creates a JobSubmitter. It asks the ResourceManager for a new application ID (used as the job ID), checks the output specification (the output directory must not exist, or the job is refused), computes the input splits (a missing input path refuses the job), copies the job JAR, the configuration and the splits to a directory in HDFS named after the job ID, and then calls submitApplication().
2. **Job initialisation**. The scheduler allocates a container for the application master. The NodeManager launches the MRAppMaster there. The application master creates bookkeeping objects to track progress, reads the input splits from HDFS, creates one map task per split, and creates the number of reduce tasks set by `mapreduce.job.reduces`. A small job may run as an **uber task**, inside the application master's own JVM, with no containers for its tasks.
3. **Task assignment**. For a job that is not an uber task, the application master asks the ResourceManager for containers. Map requests come first and have higher priority, because every map must finish before the reduce sort can complete. Reduce requests are made only after 5 percent of the map tasks have finished. With 200 map tasks, the reduce requests start after 10 maps finish.
4. **Task execution**. The application master starts a container through the NodeManager. The task runs in a Java program whose main class is YarnChild, in its own JVM. Before it runs the task, YarnChild localises the job configuration, the JAR and any distributed-cache files, and then runs the map or the reduce task.
5. **Progress and status**. The task sends its progress to the application master. `waitForCompletion()` polls the job once per second and prints the progress if it has changed.
6. **Completion**. When the last task reports success, the application master marks the job successful and cleans up its working state. The client prints the job counters.

#### Shuffle and sort inside the job run

**Fig 4.21 · Shuffle and sort in a job run: map side (spill, merge) and reduce side (copy, merge)**

Diagram labels: Map function emits pairs | Spill to local disk | Merge on the map node | spill files into one sorted, partitioned output | Copy to reducers | each reducer fetches its partition from every map | Merge on the reduce node | sorted segments merged in key order | Reduce function runs once per key

Draw it: six boxes top to bottom with arrows; ovals for the first and last; the copy box shaded.

- **Map side**: the map output goes into a memory buffer. When the buffer fills, it is written to disk as a spill. Each spill is partitioned by reducer and sorted by key. The spills are then merged into one sorted output file on the map node's local disk.
- **Reduce side**: each reducer copies its own partition from the output of every map task. Copying starts as each map finishes. The copied pieces are merged so that keys are in sorted order, and the reduce function is called once for each key.

#### Failures in a job run

**Fig 4.22 · What happens when a task fails: retry up to 4 attempts, then the job fails**

Diagram labels: A task attempt fails | Framework starts a new attempt | on another node, same input split | Has the attempt count reached 4? | Yes: the job is marked failed | no: the next attempt runs | Client sees the error

Draw it: an oval, a box, a diamond, a shaded box, an oval, with arrows; write "no" beside the arrow that goes back to the box.

- **Task failure**: the task is retried. The default maximum is 4 attempts for one task; if the last attempt fails, the job fails.
- **NodeManager failure**: the ResourceManager stops getting heartbeats from it, and its containers are treated as lost. Map output lives on the failed node's local disk, so completed maps whose output is still needed must run again.
- **Application master or ResourceManager failure**: the framework recovers from both.

> **Example** Reduce start rule for a job with 200 map tasks.

> Threshold: 5 percent of 200 = 0.05 x 200 = 10.

> The reduce requests are made after 10 map tasks have completed.

> Reduce requests start after 10 of the 200 maps finish.

> **Common mistake:** A common wrong fix for a failed task is "checkpointing". A MapReduce task is not checkpointed. A failed task is rerun from its input split, and HDFS replication protects the input data.

> **Mnemonic CRNAH** = "**C**ricket **R**ing **N**eeds **A**djusted **H**elmets": Client, ResourceManager, NodeManagers, Application master, HDFS.

> **Quick recall** Submit: application ID, checks, splits, copy to HDFS, submitApplication. Initialise: AM creates tasks. Assign: maps first, reduces after 5 percent of maps. Execute: YarnChild in its own JVM. Failure: 4 attempts, then the job fails.

### 4.10 Classic MapReduce (MapReduce 1)

In Hadoop 1 one daemon, the JobTracker, managed the cluster's resources and every job on it. YARN later split that work. (pehle ek boss sab sambhalta tha)

> **Definition: Classic MapReduce** (MapReduce 1) is the Hadoop 1 architecture in which one **JobTracker** schedules and monitors all MapReduce jobs, and **TaskTrackers** on the worker nodes run the map and reduce tasks in fixed **slots**, reporting to the JobTracker through periodic **heartbeats**.

**Fig 4.23 · Classic MapReduce architecture: one JobTracker, worker TaskTrackers, and a child JVM for each running task**

Diagram labels: JobTracker (one per cluster) | TaskTracker 1 (map and reduce slots) | child JVM: map task | child JVM: reduce task | TaskTracker 2 (map and reduce slots)

Draw it: one root box at the top, two worker boxes below it, each worker with two child boxes (one map, one reduce).

- **JobTracker**: the single master. It accepts jobs, splits each job into tasks, chooses which task goes to which free slot, and tracks progress.
- **TaskTracker**: a worker daemon on each node. It has a fixed number of map slots and reduce slots set by configuration. It runs each task in a separate child JVM.
- **Heartbeat**: each TaskTracker sends the JobTracker a message at regular intervals. The message reports the TaskTracker is alive and its free slots, and the reply can carry new tasks. The JobTracker learns about free slots only through heartbeats.
- **Slot limit**: a node with 2 map slots runs at most 2 map tasks at once, even if its CPU is idle. This is the main weakness of the slot model.
- **Client**: the job client submits the job, copies the job JAR and configuration to HDFS, and polls the JobTracker for progress.

**Fig 4.24 · Classic job run: submission, initialisation, task assignment by heartbeat, task execution, progress and completion**

Diagram labels: Client submits the job to the JobTracker | JobTracker creates the job | splits it into map and reduce tasks; queues it | TaskTracker sends a heartbeat | says it has free map or reduce slots | JobTracker replies with a task | a map task near its input block is preferred | TaskTracker starts the task | copies job JAR and config, starts a child JVM | Progress goes up the chain | child to TaskTracker to JobTracker, by heartbeat | JobTracker marks the job complete

Draw it: seven boxes top to bottom with arrows; ovals for the first and last; the reply box shaded.

> **Example** A hypothetical cluster of 10 nodes, each with 2 map slots. A job has 100 input splits.

> Concurrent map slots = 10 x 2 = 20.

> Number of waves = 100 / 20 = 5. Each wave runs 20 map tasks, and the job needs 5 waves.

> With 20 map slots, 100 splits need 5 waves of map tasks.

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
