# End-semester notes, Units III + IV for Java and DAAV — writer contract

Read `BUILD\ENDSEM.md` first: its sections "Paths", "Also obey", "Reader and exam", "Output protocol",
"Size and depth", "Self-check" and "Final reply" apply to you unchanged (BUILD, PY, folder layout, NN-slug files,
short.html, long.html, figure ranges A = N.1-N.39 / B = N.40-N.79, no ids except the topic id, no emoji).
Ignore ENDSEM.md's ML/Speech scopes, notation tables and fact sheets. This file adds the Java and DAAV rules.

## Rules from the student (do not bend)
1. Every syllabus topic of your scope is covered well enough for a 15-mark answer.
2. Everything in-syllabus that the class notes contain must be in your files (definitions, lists, tables,
   diagrams, programs, numericals). Class-note material outside the syllabus is skipped.
3. Where there are no class notes, write it correct and easy, from the syllabus textbooks.
4. Writing quality (the student's "unslop" rule): plain, specific words; no hype words (seamless, robust solution,
   powerful, revolutionize, game-changing, unlock, leverage, cutting-edge, plays a vital role, in today's world,
   delve); no exclamation marks; no emoji; no all-caps labels; no italics for emphasis; no filler opening or closing
   lines; no claim that cannot be checked. Each sentence carries one fact the student can write in the exam.
5. Past papers: open the past-paper PNGs listed in your scope. Every question in them that belongs to YOUR topics
   must be answerable from your files (a long frame or a short pair, in the examiner's wording). List them in your
   final reply.

## Java (BCG-301-V) — program rules (from CONTRACT.md, adapted)
- Markup reference: `BUILD\frag\java-u2-full.html` (code blocks, `<span class="c">// comment</span>`, output blocks).
- Every program: `<pre class="code" data-file="Name.java">` with exactly ONE public class `Name`, then right after it
  `<pre class="out">` with the REAL output. <= 25 lines, beginner style, comments as `<span class="c">// ...</span>`,
  HTML-escape `<`, `>`, `&` in code. No LaTeX and no `$` outside code (Java notes have no maths rendering).
- Class names must be unique across the whole subject: before naming a class, check it is not already a
  `data-file` in `BUILD\frag\java-u1.html` or `BUILD\frag\java-u2-full.html` or in another file of yours.
- Keyboard input: add `data-stdin="Amit|20"` to the code block (| = new line). The captured output shows the prompts
  but not the typed text, so add one line above the output: `<p>Input typed: Amit, 20</p>`.
- Files: a program that reads a file must first create it itself (it runs in an empty folder).
- Threads: output MUST be deterministic (the checker compares it exactly). Use `join()`, a single-slot
  wait()/notify() buffer that forces strict alternation, `getState()` read at fixed points, `getPriority()` printed
  from main. Never print from two threads that can interleave freely. Describe a race condition in words or show
  only its synchronized, deterministic version. Run each thread program 3 times; output must be identical.
- `System.console()` is null when the program is not run from a terminal (it is in the checker): print a fallback
  line and explain that in a real terminal `readLine()` / `readPassword()` work.
- Compile and run with the JDK: `C:\Users\ankit\AppData\Local\Temp\claude\e42864bb4af34f1d\bc58aadb-6b23-47d4-a9f3-65e2388c01fb\scratchpad\jdk\jdk-21.0.13+9\bin\javac.exe`
  / `java.exe` in a temp folder under your `calc\`. The self-check also compiles and runs every program in your
  topic files and reports COMPILE FAIL / OUTPUT MISMATCH / TIMEOUT as HARD.

### Java verified facts (textbook: Balagurusamy, Schildt; use these)
- Throwable has two subclasses: Error (serious JVM problems, e.g. OutOfMemoryError, StackOverflowError; not caught
  normally) and Exception. RuntimeException and its subclasses are UNCHECKED (ArithmeticException,
  ArrayIndexOutOfBoundsException, NullPointerException, NumberFormatException, ClassCastException); other Exception
  subclasses are CHECKED and must be caught or declared with `throws` (IOException, FileNotFoundException,
  ClassNotFoundException, InterruptedException). `finally` runs whether or not an exception occurs (only System.exit
  or a JVM crash skips it). Catch blocks for a subclass must come before its superclass, otherwise compile error
  "exception ... has already been caught". Multi-catch `catch (A | B e)` since Java 7; try-with-resources since Java 7.
  User-defined checked exception: `class X extends Exception { X(String m) { super(m); } }`.
- Thread life cycle (Balagurusamy): newborn → runnable → running → blocked → dead. Java's own `Thread.State` enum:
  NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED. Show both and how they map.
- Two ways to create a thread: extend `Thread` and override `run()`, or implement `Runnable` and pass it to
  `new Thread(r)`. Always call `start()` (calling `run()` directly runs it in the current thread). Priorities:
  `MIN_PRIORITY` = 1, `NORM_PRIORITY` = 5 (default), `MAX_PRIORITY` = 10; scheduling by priority is a hint to the OS,
  not a guarantee. `synchronized` methods/blocks use the object's monitor (lock); `wait()`, `notify()`,
  `notifyAll()` are Object methods, called only inside synchronized code.
- Byte streams: InputStream / OutputStream (8-bit), e.g. FileInputStream, FileOutputStream, BufferedInputStream,
  DataInputStream, ObjectInputStream. Character streams: Reader / Writer (16-bit Unicode), e.g. FileReader,
  FileWriter, BufferedReader, BufferedWriter, InputStreamReader (bridge from bytes to characters), PrintWriter.
  Predefined streams: System.in (InputStream), System.out and System.err (PrintStream). Serialization: class
  implements the marker interface `Serializable`; `ObjectOutputStream.writeObject`, `ObjectInputStream.readObject`;
  `transient` and `static` fields are not serialized; `serialVersionUID` identifies the class version.

### Scope java-u3-A (key java, N 3, group A) — exception handling
No class notes for Unit III (the file the student named "U3_NOTES.pdf" is the Unit II notes). Past papers:
`BUILD\classnotes\pyq\pyq-java-2024\p01-p03.png`, `pyq-may-2023\p01-p02.png`, `bca-g-25\p01-p02.png`.
- `01-exc.html` id `u3-exc`, `3.1 Exceptions and exception handling`: error vs exception, what happens without a
  handler (default handler, stack trace, program stops: show it), why handle, hierarchy figure (Throwable, Error,
  Exception, RuntimeException, examples), checked vs unchecked table, keywords overview (try, catch, finally, throw, throws).
- `02-trycatch.html` id `u3-trycatch`, `3.2 try, catch and finally`: syntax, control-flow figure, rules, programs
  (ArithmeticException caught; finally always runs, with and without an exception).
- `03-multicatch.html` id `u3-multicatch`, `3.3 Multiple catch blocks and nested try`: why, order rule, multi-catch,
  nested try, programs, the "multiple throw and catch blocks" syllabus wording covered.
- `04-throw.html` id `u3-throw`, `3.4 throw, throws and throwing objects`: `throw new X(...)` (throwing an exception
  object), rethrowing, `throws` in a method header for checked exceptions, throw vs throws table, programs.
- `05-excclasses.html` id `u3-excclasses`, `3.5 Exception classes`: table of the common built-in classes (cause,
  checked or not, one-line example), the Throwable methods getMessage(), toString(), printStackTrace(), one program
  triggering three of them.
- `06-userexc.html` id `u3-userexc`, `3.6 User-defined exceptions`: why, steps (extend Exception, constructor with
  super(msg), throw, catch), checked vs unchecked custom exception, programs (e.g. InvalidAgeException,
  InsufficientBalanceException).

### Scope java-u3-B (key java, N 3, group B) — multithreading
No class notes. Same past papers as java-u3-A.
- `07-procthread.html` id `u3-procthread`, `3.7 Process, thread and multithreading`: definitions, process vs thread
  table, multitasking (process-based vs thread-based), advantages, the main thread (Thread.currentThread()).
- `08-lifecycle.html` id `u3-lifecycle`, `3.8 Life cycle of a thread`: state diagram (SVG with arrows and method
  labels: start, run ends, sleep, wait, notify, I/O), both naming schemes, a deterministic getState() program.
- `09-create.html` id `u3-create`, `3.9 Creating threads: Thread class and Runnable interface`: both ways with
  programs (deterministic via join), Thread vs Runnable table, start() vs run(), common Thread methods table.
- `10-priority.html` id `u3-priority`, `3.10 Thread priority`: range and constants, setPriority/getPriority program,
  why priority is not a guarantee.
- `11-sync.html` id `u3-sync`, `3.11 Synchronization`: race condition in words + figure, synchronized method and
  synchronized block, monitor/lock, a deterministic synchronized counter program (two threads, join, final count).
- `12-prodcons.html` id `u3-prodcons`, `3.12 Producer-consumer problem`: the problem, inter-thread communication
  (wait / notify / notifyAll), single-slot buffer figure, a deterministic program (5 items, strict alternation),
  wait() vs sleep() table.

### Scope java-u4-A (key java, N 4, group A) — streams and console
Class notes: `BUILD\classnotes\java-u4\u4-java-input-outputpdf\text.txt` sections 1-8 (pages 1-29): introduction,
basic concepts, classification, InputStream/OutputStream/Reader/Writer, hierarchies, important classes, System class,
console reading (System.in.read, BufferedReader, Scanner, Console), console output (print, println, printf).
The notes draw diagrams as ASCII text: redraw each as a real figure (tree / chain / SVG).
Past papers: the same Java PNGs as java-u3-A.
- `01-iobasics.html` id `u4-iobasics`, `4.1 I/O basics and streams`: what I/O and a stream are, input vs output
  stream figure, java.io package, why I/O is needed (notes' list), buffer.
- `02-streams.html` id `u4-streams`, `4.2 Types of streams and stream classes`: byte vs character streams (table),
  the four abstract classes with their important methods (tables), class hierarchy trees, the important concrete
  classes from the notes with one line each.
- `03-predef.html` id `u4-predef`, `4.3 The predefined streams`: System.in, System.out, System.err (type, default
  device), figure, a program writing to out and err.
- `04-console.html` id `u4-console`, `4.4 Reading from and writing to the console`: System.in.read(), BufferedReader
  with InputStreamReader (readLine + Integer.parseInt), Scanner (next / nextLine / nextInt and the leftover-newline
  problem from the notes), Console (readLine, readPassword), print / println / printf with format-specifier table,
  programs using data-stdin, comparison table of the input methods.

### Scope java-u4-B (key java, N 4, group B) — files and serialization
Class notes: same text.txt, sections 9 onward (pages 30-50): reading files (File class, FileInputStream, FileReader,
BufferedReader, Scanner on a file), writing files (FileOutputStream, FileWriter, append, BufferedWriter,
PrintWriter), serialization, important exam questions, quick revision. Past papers: same Java PNGs.
- `05-file.html` id `u4-file`, `4.5 The File class`: constructor, methods table (exists, canRead, canWrite, length,
  isFile, isDirectory, getName, createNewFile, delete, list), program.
- `06-bytefile.html` id `u4-bytefile`, `4.6 Reading and writing files with byte streams`: FileOutputStream write +
  FileInputStream read, file copy, DataOutputStream / DataInputStream, programs, flow figure.
- `07-charfile.html` id `u4-charfile`, `4.7 Reading and writing files with character streams`: FileWriter /
  FileReader, BufferedWriter / BufferedReader (readLine loop), PrintWriter, append mode, try-with-resources, a
  program that counts lines, words and characters of a file it writes first.
- `08-serial.html` id `u4-serial`, `4.8 Object serialization`: definition, why, steps, Serializable, writeObject /
  readObject program (write then read back), transient and static fields shown in output, serialVersionUID,
  serialization vs deserialization figure and table.

## DAAV (BCD-301-V) — rules
- Markup reference: `BUILD\frag\daav-u2.html`. Maths IS rendered for Units III/IV: use `$...$` / `$$...$$` as in
  `BUILD\LATEX.md` (`\lt` `\gt` inside maths, easy forms). Never a bare `$` (write "USD", "Rs.").
- Regression notation (same as the student's ML notes): `\hat{y} = \beta_0 + \beta_1 x`,
  `\beta_1 = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2}`, `\beta_0 = \bar{y} - \beta_1 \bar{x}`.
- Association rules: `support(X) = \frac{\text{transactions containing } X}{N}`,
  `confidence(X \Rightarrow Y) = \frac{support(X \cup Y)}{support(X)}`, `lift = \frac{confidence(X \Rightarrow Y)}{support(Y)}`.

### DAAV verified facts (use these; leave out other numbers)
- Transducer: converts one form of energy into another (usually into an electrical signal). Active
  (self-generating: thermocouple, piezoelectric, photovoltaic cell) vs passive (needs external excitation: RTD,
  thermistor, strain gauge, LVDT, potentiometer). Static characteristics: accuracy, precision, sensitivity,
  linearity, range/span, resolution, hysteresis, drift; dynamic: response time.
- Generalised instrumentation system (functional elements): primary sensing element → variable conversion →
  variable manipulation → data transmission → data presentation (Doebelin).
- DAS chain: transducer → signal conditioning (amplify, filter, isolate, excite) → multiplexer (many channels) →
  sample and hold → ADC → computer / microcontroller (process, store, display, transmit); DAC for control outputs.
- Differential amplifier (matched resistors): $V_o = \frac{R_2}{R_1}(V_2 - V_1)$; CMRR = $\frac{A_d}{A_c}$, in dB
  $20\log_{10}\frac{A_d}{A_c}$. Three-op-amp instrumentation amplifier: $V_o = \left(1 + \frac{2R_1}{R_g}\right)\frac{R_3}{R_2}(V_2 - V_1)$;
  high input impedance, high CMRR, gain set by one resistor $R_g$.
- ADC: resolution (1 LSB) $= \frac{V_{FS}}{2^n}$; quantization error $\pm\frac{1}{2}$ LSB; sampling theorem
  $f_s \ge 2 f_{max}$. Flash: $2^n - 1$ comparators, fastest. Successive approximation: n clock cycles per conversion.
  Dual-slope (integrating): slow, rejects noise, $V_{in} = V_{ref}\frac{t_2}{t_1}$. Counter (ramp) type: up to
  $2^n - 1$ clock cycles.
- Sample and hold: switch + hold capacitor + buffer amplifier; keeps the input constant while the ADC converts.
  Terms: acquisition time, aperture time, droop rate $\frac{dV}{dt} = \frac{I_{leak}}{C}$, hold step (pedestal), feedthrough.
- Strain gauge: gauge factor $GF = \frac{\Delta R / R}{\varepsilon}$ (about 2 for metal foil); quarter-bridge
  output $V_o \approx \frac{V_{ex}}{4}\,GF\,\varepsilon$. RTD: $R_T = R_0(1 + \alpha T)$, Pt100: $R_0$ = 100 Ω,
  α = 0.00385 /°C. Thermocouple: Seebeck effect, needs cold-junction compensation; type K about 41 µV/°C near room
  temperature. Thermistor: NTC, large non-linear change. LM35: 10 mV/°C.
- Data logger: a stand-alone DAS that records readings over time; blocks: sensor inputs, signal conditioning,
  multiplexer, ADC, microprocessor, memory, real-time clock, battery/power, communication (USB / serial / network),
  display. Uses: weather stations, cold-chain monitoring, industrial and lab monitoring.
- Analytics types: descriptive, diagnostic, predictive, prescriptive. Graph analysis: nodes, edges, degree
  centrality, shortest path, PageRank (simple form $PR(A) = (1-d) + d\sum \frac{PR(T_i)}{C(T_i)}$, d usually 0.85),
  community detection; tools: Google Pregel (2010), Apache Giraph, Spark GraphX, Neo4j.
- MapReduce (Tom White, "Hadoop: The Definitive Guide", on the syllabus): map → (combiner) → partition (default hash
  partitioner) → shuffle and sort → reduce; InputFormat / RecordReader / OutputFormat. Workflows: a complex task is a
  chain or DAG of MapReduce jobs; JobControl; Apache Oozie (workflow = DAG of action and control nodes; coordinator
  jobs triggered by time or data); ChainMapper / ChainReducer.
- Job run on YARN (MapReduce 2): five entities: client, YARN ResourceManager, YARN NodeManagers, MapReduce
  application master, HDFS. Steps: job submission (new application ID, output spec checked, input splits computed,
  job JAR + configuration + splits copied to HDFS, submitApplication), job initialization (scheduler allocates a
  container, NodeManager launches the application master, one map task per split, reduce tasks as configured; small
  jobs may run as an "uber" task in the master's JVM), task assignment (container requests, data locality for maps;
  reduce requests only after 5% of map tasks finish), task execution (YarnChild in its own JVM, localises resources),
  progress and status updates, job completion. Failures: a failed task is retried, by default up to 4 attempts;
  NodeManager failure detected by missing heartbeats; application master and ResourceManager failures recovered.
- Classic MapReduce (MapReduce 1): client (JobClient), JobTracker (schedules and monitors all jobs), TaskTrackers
  (run tasks in fixed map/reduce slots, send heartbeats), HDFS. Steps: submission, initialization (JobTracker
  queue), task assignment through heartbeats, task execution in a child JVM, progress updates, completion. The
  JobTracker is a single point of failure and a scalability limit; YARN splits its work into ResourceManager
  (resources) and per-job application masters (job lifecycle).

### Scope daav-u3-A (key daav, N 3, group A) — data acquisition, transducers, instrumentation, DAS
Class notes: `BUILD\classnotes\daav-u3\u3-notes\p01-p09.png` (scanned; read every page; both DAAV-U3 groups read
all 9 and each covers its own topics). Past paper: `BUILD\classnotes\pyq\btechmay25\p01-p02.png`.
- `01-rtda.html` id `u3-rtda`, `3.1 Real-time data acquisition`: definition, real-time vs offline (batch)
  acquisition table, steps, examples (patient monitor, industrial process, weather station), requirements (sampling
  rate, latency).
- `02-transducer.html` id `u3-transducer`, `3.2 Review of transducers`: sensor vs transducer, classification tree
  (active/passive, analog/digital, primary/secondary, by measurand), characteristics, selection criteria, common
  transducers table (measurand, principle, output).
- `03-instr.html` id `u3-instr`, `3.3 Introduction to instrumentation systems`: definition, functional elements
  block figure with an example (e.g. a pressure gauge or thermometer), each element explained.
- `04-instrtypes.html` id `u3-instrtypes`, `3.4 Types of instrumentation systems`: as the notes classify them
  (analog vs digital; manual vs automatic; also intelligent instrumentation), comparison tables.
- `05-das.html` id `u3-das`, `3.5 Data acquisition system and its use in intelligent instrumentation`: definition,
  DAS block figure, single-channel vs multi-channel, analog vs digital DAS, what makes an instrument "intelligent"
  (self-calibration, linearisation, auto-ranging, diagnostics, communication), uses.
- `06-dasblocks.html` id `u3-dasblocks`, `3.6 Blocks of a DAS in detail`: each block of the chain (transducer,
  signal conditioning, multiplexer, S/H, ADC, processor, storage, display, DAC) with its job, one figure per stage
  group, a small worked example (e.g. ADC resolution for a 0-5 V, 10-bit input; sampling rate for a 1 kHz signal).

### Scope daav-u3-B (key daav, N 3, group B) — conditioners, converters, designs, data logger
Class notes and past paper: same as daav-u3-A.
- `07-conditioners.html` id `u3-conditioners`, `3.7 Signal conditioners: differential and instrumentation amplifiers`:
  signal conditioning tasks, differential amplifier circuit (SVG) + formula + CMRR, three-op-amp IA circuit (SVG) +
  gain formula + computed example, DA vs IA table.
- `08-adc.html` id `u3-adc`, `3.8 Signal converters: ADC`: sampling, quantization, encoding; resolution and
  quantization error worked example; flash, successive approximation, dual-slope, counter types with figures; ADC
  types comparison table; (DAC in 2-3 points).
- `09-sh.html` id `u3-sh`, `3.9 Sample and hold`: why, circuit figure, sample/hold waveform SVG, terms, droop
  worked example.
- `10-pressure.html` id `u3-pressure`, `3.10 Designing a pressure measurement system using DAS`: sensor choice
  (strain-gauge diaphragm / piezoresistive), bridge, IA, filter, ADC, processor, display/logging; block figure;
  computed design example (bridge output for a given strain, IA gain needed for the ADC range).
- `11-temp.html` id `u3-temp`, `3.11 Designing a temperature measurement system using DAS`: sensor choice table
  (thermocouple, RTD, thermistor, LM35), block figure, cold-junction compensation, computed design example
  (Pt100 resistance at a temperature, or LM35 output scaled to ADC counts).
- `12-logger.html` id `u3-logger`, `3.12 Data logger`: definition, block figure, working steps, features
  (channels, sampling interval, storage), data logger vs DAS table, applications.

### Scope daav-u4-A (key daav, N 4, group A) — data analysis techniques
Class notes: `BUILD\classnotes\daav-u4\u4-r17a0528-big-data-analytics-digital-notes\text.txt` pages 100-119 (the
notes' "Introduction to data analytics" unit: supervised / unsupervised learning, regression, clustering,
collaborative filtering, association rules, decision tree) and the PNGs of those pages. Skip the R/BigR code.
Past paper: `BUILD\classnotes\pyq\btechmay25\p01-p02.png`.
- `01-analysis.html` id `u4-analysis`, `4.1 Data analysis: introduction`: definition, steps, the four analytics
  types (table with question asked and example), supervised vs unsupervised, technique map tree.
- `02-classify.html` id `u4-classify`, `4.2 Classification`: idea, steps (train / test), decision tree (from the
  notes) with a small worked entropy / information-gain example, other classifiers in one line each, confusion
  matrix and accuracy example.
- `03-regress.html` id `u4-regress`, `4.3 Regression`: linear regression with a computed least-squares example
  (5 points), multiple and logistic regression in 2-3 points, regression vs classification table.
- `04-cluster.html` id `u4-cluster`, `4.4 Clustering`: k-means steps with a small computed example, hierarchical
  clustering idea, applications, clustering vs classification table.
- `05-assoc.html` id `u4-assoc`, `4.5 Association analysis`: market-basket idea, support / confidence / lift, Apriori
  steps, a computed example on 5 transactions, collaborative filtering (from the notes) in a short subsection.
- `06-graph.html` id `u4-graph`, `4.6 Graph analysis`: graph terms, degree centrality, shortest path, PageRank with a
  computed 3-node example (2 iterations), community detection, applications, tools.

### Scope daav-u4-B (key daav, N 4, group B) — MapReduce workflows and job runs
Class notes: `BUILD\classnotes\daav-u4\u4-bda-map-reduce\text.txt` (+ PNGs) and
`BUILD\classnotes\daav-u4\u4-r17a0528-big-data-analytics-digital-notes\text.txt` pages 40-55 (MapReduce: mapper,
reducer, combiner, partitioner, searching, sorting, compression). Unit I already introduced MapReduce
(`BUILD\frag\daav-u1.html`, section id `u1-mapreduce`): build on it, do not repeat it. Past paper: as daav-u4-A.
- `07-mrdata.html` id `u4-mrdata`, `4.7 MapReduce for data analysis`: mapper, combiner, partitioner, shuffle and
  sort, reducer (each with its job), the word-count data flow figure with real keys/values, how analysis tasks map to
  MapReduce (counting, searching, sorting, joins), compression in one point.
- `08-workflow.html` id `u4-workflow`, `4.8 MapReduce workflows`: why one job is not enough, decomposing a problem
  into jobs (linear chain, DAG), JobControl, ChainMapper / ChainReducer, Apache Oozie (workflow and coordinator),
  figure of a 3-job workflow.
- `09-anatomy.html` id `u4-anatomy`, `4.9 Anatomy of a MapReduce job run`: the five entities, the numbered steps of
  submission, initialization, task assignment, task execution, progress / status updates, completion (figure with
  numbered arrows), shuffle and sort detail (map-side spill / sort / merge, reduce-side copy / merge), failures.
- `10-classic.html` id `u4-classic`, `4.10 Classic MapReduce (MapReduce 1)`: JobTracker / TaskTracker architecture
  figure, the classic job-run steps, heartbeats and slots, failures (task, TaskTracker, JobTracker), limitations, a
  classic MapReduce vs YARN table.
