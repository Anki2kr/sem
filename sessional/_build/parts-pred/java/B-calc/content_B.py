# Prose for parts-pred/java/B.html (iq9-iq16 + 1.5-mark bank). [[FIG n]] / [[PROG n]] / [[NEW n]] expand in make_B.py.
TOP = '<a class="top" href="#top">↑ top</a></section>'

SEC9 = """<section class="topic" id="iq9"><h3>Q9. Define polymorphism. Differentiate between compile-time polymorphism and run-time polymorphism. Write a program that demonstrates both method overloading and method overriding.</h3>
<p class="hook">Unit 2 · 15 marks · Very likely · Dec 2025 BCA (General) 311508, Q4, same question (15 marks). Dec 2025 B.Sc (MAC) 326507 Q4 asks the Shape, Circle and Rectangle program (run-time polymorphism). Polymorphism, overloading vs overriding is asked in 6 of the 8 papers.</p>
<div class="def"><b>Definition:</b> <mark>Polymorphism</mark> is the ability of one name (a method name or a reference) to take many forms. Java has two kinds: <mark>compile-time polymorphism</mark>, achieved by method overloading, and <mark>run-time polymorphism</mark>, achieved by method overriding.</div>
[[FIG 2.29]]
<ul>
<li><mark>Compile-time polymorphism (method overloading)</mark>:
<ul>
<li>Same method name with a <b>different parameter list</b> (number, type or order) in the same class.</li>
<li>The compiler matches each call to the right version from the arguments, before the program runs.</li>
<li>Return type alone cannot overload: <code>int f()</code> and <code>double f()</code> in one class is a compile error.</li>
</ul></li>
<li><mark>Run-time polymorphism (method overriding)</mark>:
<ul>
<li>A child class gives its own body to a method with the <b>same signature</b> as the parent's.</li>
<li><mark>Dynamic method dispatch</mark>: <code>Shape s = new Circle(2);</code>. The reference type is Shape, but the JVM calls the method of the actual object (Circle) while the program runs.</li>
<li>Needs inheritance (IS-A). The <code>@Override</code> annotation makes the compiler check the override.</li>
</ul></li>
</ul>
[[FIG 2.30]]
<div class="tw"><table>
<tr><th>Basis</th><th>Compile-time polymorphism</th><th>Run-time polymorphism</th></tr>
<tr><td>Achieved by</td><td>Method overloading</td><td>Method overriding</td></tr>
<tr><td>Method signature</td><td>Same name, different parameters</td><td>Same name, same parameters</td></tr>
<tr><td>Where</td><td>Usually the same class</td><td>Parent and child classes</td></tr>
<tr><td>Resolved by</td><td>Compiler (static or early binding)</td><td>JVM (dynamic or late binding)</td></tr>
<tr><td>Resolved when</td><td>Compile time</td><td>Run time, from the actual object</td></tr>
<tr><td>Inheritance needed</td><td>No</td><td>Yes</td></tr>
</table></div>
<p><b>Rules of method overriding</b></p>
<ul>
<li>Same name and same parameter list as the parent method.</li>
<li>Return type the same, or a subclass of it (covariant return).</li>
<li>Access not more restrictive than the parent's: a public method cannot become private.</li>
<li><code>static</code>, <code>private</code> and <code>final</code> methods cannot be overridden. A static method with the same signature in the child only hides the parent's.</li>
</ul>
<p>Program: base class ShapeB with area(). CircleB and RectangleB override area() (run-time polymorphism). ShapeAreaB also has two overloaded area() methods (compile-time polymorphism). Input is 2, 3, 4: radius, length, breadth.</p>
[[NEW ShapeAreaB]]
<div class="mn"><b>Mnemonic</b> overLOADing = LOAD more parameters (different list); overRIDing = RIDE over the parent's method (same signature).</div>
<div class="note"><b>Common mistake:</b> expecting a child-only method to be callable through a parent reference. Only members of the reference type (Shape here) are visible through s1 or s2.</div>
<div class="note"><b>If asked for fewer marks:</b> 8 marks = definition, the overloading and overriding bullets and the comparison table. 5 marks = definition, Fig 2.29 and the table. The program can be cut to Shape, Circle and Rectangle with area().</div>
<div class="recall"><b>Quick recall</b> Overloading = compile time, different parameters, same class. Overriding = run time, same signature, a parent reference runs the child's method.</div>
""" + TOP

SEC10 = """<section class="topic" id="iq10"><h3>Q10. Differentiate between checked and unchecked exceptions. Create a custom exception called InvalidAgeException that is thrown when the age is less than 18. Write a program to take the age input and throw and handle the custom exception.</h3>
<p class="hook">Unit 3 · 15 marks · Likely · Dec 2025 BCA (General) 311508, Q6(a), the same task (10 marks). Checked vs unchecked, with user-defined exceptions, is in 4 of the 8 papers, for example Dec 2025 B.Sc (MAC) 326507 Part A (f).</p>
<div class="def"><b>Definition:</b> A <mark>checked exception</mark> is checked by the compiler: the code must catch it or declare it with <code>throws</code>. An <mark>unchecked exception</mark> is a RuntimeException or one of its subclasses; the compiler does not force handling.</div>
<div class="tw"><table>
<tr><th>Basis</th><th>Checked exception</th><th>Unchecked exception</th></tr>
<tr><td>Checked by</td><td>Compiler, at compile time</td><td>Not checked by the compiler</td></tr>
<tr><td>Must catch or declare</td><td>Yes</td><td>No</td></tr>
<tr><td>Parent class</td><td>Exception (not RuntimeException)</td><td>RuntimeException</td></tr>
<tr><td>Usual cause</td><td>Outside problems: a missing file, a failed input or output, a missing class, an interrupted thread</td><td>Programming errors: divide by zero, bad index, method call on null, text that is not a number</td></tr>
<tr><td>Examples</td><td>IOException, FileNotFoundException, ClassNotFoundException, InterruptedException</td><td>ArithmeticException, ArrayIndexOutOfBoundsException, NullPointerException, NumberFormatException</td></tr>
</table></div>
<p><b>Creating a custom exception (four steps)</b></p>
<ol>
<li>Extend <code>Exception</code> for a checked exception, or <code>RuntimeException</code> for an unchecked one. End the class name with Exception.</li>
<li>Write a constructor that takes a String and calls <code>super(message)</code>.</li>
<li>Raise it in the rule check with <code>throw new InvalidAgeException("...")</code>.</li>
<li>Catch it by type in the caller, or declare it with <code>throws</code> in the method header.</li>
</ol>
[[FIG 3.10]]
[[FIG 3.11]]
<ul>
<li>A custom exception behaves like a built-in one: it is thrown, passes up the call chain, and is caught by type.</li>
<li>If the class extends Exception, the method that throws it must declare <code>throws</code>, and the caller must catch it or declare it too.</li>
<li>If the class extends RuntimeException, no throws clause is needed.</li>
</ul>
<p>Program: AgeCheckDemo. InvalidAgeException extends Exception. checkAge() throws it when the age is below 18, and main catches it by type. The ages are hard-coded here; for keyboard input, read the age with Scanner or BufferedReader and pass it to checkAge(). The throw and catch logic stays the same.</p>
[[PROG AgeCheckDemo]]
<div class="mn"><b>Mnemonic</b> <b>E-S-T-C</b>: Extend the class, call Super(message), Throw it in the rule check, Catch it by type.</div>
<div class="note"><b>Common mistake:</b> forgetting super(msg). The exception still works, but getMessage() returns null.</div>
<div class="note"><b>If asked for fewer marks:</b> 8 marks = the checked and unchecked table, the four steps with Fig 3.10 and the program. 5 marks = the table and the four steps, without the program.</div>
<div class="recall"><b>Quick recall</b> Checked = extends Exception, must be caught or declared. Unchecked = extends RuntimeException, no forced handling. Custom: extend, super(msg), throw new, catch by type.</div>
""" + TOP

SEC11 = """<section class="topic" id="iq11"><h3>Q11. What is the Java Virtual Machine? Explain its architecture. How does bytecode make Java platform independent? Differentiate between JDK, JRE and JVM.</h3>
<p class="hook">Unit 1 · 15 marks · Likely · The JVM is asked in 5 of the 8 papers: Dec 2022 311501 Part B Q6(b), Dec 2023 311501 Part A (h) (what the JVM does on an exception) and Dec 2024 311501 Part A (j).</p>
<div class="def"><b>Definition:</b> The <mark>JVM</mark> (Java Virtual Machine) is a runtime engine. It loads the intermediate <mark>bytecode</mark> (the <code>.class</code> file made by javac), verifies it, and converts it into machine code for the CPU.</div>
[[FIG 1.6]]
<p><b>Why the JVM is needed</b></p>
<ul>
<li>javac does not produce CPU instructions. It produces bytecode for a virtual machine.</li>
<li>Each operating system and CPU has its own JVM. The bytecode stays the same, so one <code>.class</code> file runs on Windows, Linux or macOS.</li>
<li>The JVM also manages memory (heap, garbage collector) and checks the bytecode before it runs.</li>
</ul>
<p><b>Architecture: three subsystems</b></p>
[[FIG 1.7]]
<ul>
<li><mark>Class loader subsystem</mark>:
<ul>
<li><b>Loading</b>: reads the .class file.</li>
<li><b>Linking</b>: verification, preparation and resolution.</li>
<li><b>Initialization</b>: runs the static initializers.</li>
</ul></li>
<li><mark>Runtime data areas</mark>:
<ul>
<li>Method area: class structure, field and method data, static variables.</li>
<li>Heap: all objects and their instance variables, cleaned by the garbage collector.</li>
<li>Java stack: one frame per active method, holding local variables and partial results.</li>
<li>PC register and native method stack.</li>
</ul></li>
<li><mark>Execution engine</mark>:
<ul>
<li>Interpreter: executes bytecode one instruction at a time.</li>
<li>JIT (just-in-time) compiler: turns frequently run bytecode into native CPU code for speed.</li>
<li>Garbage collector: frees heap memory that is no longer referenced.</li>
</ul></li>
</ul>
<p><b>JDK, JRE and JVM</b></p>
[[FIG 1.1]]
<div class="tw"><table>
<tr><th>Feature</th><th>JDK</th><th>JRE</th><th>JVM</th></tr>
<tr><td>Full form</td><td>Java Development Kit</td><td>Java Runtime Environment</td><td>Java Virtual Machine</td></tr>
<tr><td>Purpose</td><td>Development and compilation</td><td>Running applications</td><td>Executing bytecode</td></tr>
<tr><td>Contains</td><td>JRE plus tools such as javac</td><td>JVM plus core libraries</td><td>Class loader and execution engine</td></tr>
<tr><td>Used by</td><td>Java developers</td><td>End users who run programs</td><td>Internal engine</td></tr>
</table></div>
<p><b>Compile time and run time</b>: javac checks the source for syntax errors and translates it into bytecode (.class). At run time, the class loader loads the bytecode, the JVM verifies it, and the execution engine runs it as CPU instructions.</p>
<p><b>How the JVM handles an exception</b>: if no catch block matches, the JVM's default exception handler prints the exception name, the message and the stack trace, then ends the program.</p>
<div class="note"><b>Common mistake:</b> thinking bytecode is CPU machine code. Bytecode is for the JVM; the JVM turns it into CPU instructions.</div>
<div class="note"><b>If asked for fewer marks:</b> 8 marks = definition, the need for the JVM and the architecture with Fig 1.7. 5 marks = definition, Fig 1.6 and the JDK, JRE and JVM table.</div>
<div class="recall"><b>Quick recall</b> JDK = JRE + tools; JRE = JVM + libraries; the JVM executes bytecode. Same bytecode runs anywhere because each OS has its own JVM.</div>
""" + TOP

SEC12 = """<section class="topic" id="iq12"><h3>Q12. What is thread synchronization? Explain synchronized methods and synchronized blocks with a program. What is thread priority? Explain the producer-consumer problem using wait() and notify().</h3>
<p class="hook">Unit 3 · 15 marks · Likely · Thread synchronization is in Dec 2025 BCA 311508 Part A (a) and Dec 2025 B.Sc (MAC) 326507 Part A (i). Thread priority is in 311508 Part A (e). Synchronization or priority is asked in 5 of the 8 papers.</p>
<div class="def"><b>Definition:</b> <mark>Synchronization</mark> controls access to shared data so that only one thread at a time runs the code that changes it. Each object has one lock; a synchronized method or block must get that lock first.</div>
<p><b>1. Why it is needed: race condition</b></p>
<ul>
<li><code>count++</code> is three steps: read the value, add 1, write it back. Two threads can interleave these steps.</li>
<li>The result then depends on timing, and one update is lost.</li>
</ul>
[[FIG 3.19]]
<div class="ex"><b>Example: lost update (counter starts at 5)</b>
<div class="step">1. Thread A reads counter: 5.</div>
<div class="step">2. Thread B reads counter: 5. A has not written yet.</div>
<div class="step">3. A adds 1 and writes 6.</div>
<div class="step">4. B adds 1 to its copy of 5 and writes 6, overwriting A.</div>
<span class="ans">Two increments were done, but the counter is 6. The correct value is 7.</span></div>
<p><b>2. Two forms of synchronization</b></p>
<ul>
<li>Synchronized method: <code>synchronized void increment() { ... }</code> locks the whole method body on the object.</li>
<li>Synchronized block: <code>synchronized (obj) { ... }</code> locks only the statements in its braces, on the object named in the brackets.</li>
<li>The lock is released when the method or block ends, also when an exception leaves it.</li>
<li>All access to the shared data must use the same lock. Locking different objects protects nothing.</li>
</ul>
[[FIG 3.20]]
<p>Program: two threads each call increment() 1000 times on one shared object. The total is always 2000, because the method is synchronized.</p>
[[PROG SyncCounterDemo]]
<p><b>3. Thread priority</b></p>
[[FIG 3.18]]
<ul>
<li>Priority is an integer from 1 to 10. Thread.MIN_PRIORITY = 1, Thread.NORM_PRIORITY = 5, Thread.MAX_PRIORITY = 10. A new thread takes the priority of the thread that creates it, so threads started from main begin at 5.</li>
<li><code>setPriority(int)</code> sets it and <code>getPriority()</code> reads it. A value outside 1 to 10 throws IllegalArgumentException.</li>
<li>Priority is only a hint to the scheduler. The operating system decides the actual order, so correct output must never depend on it.</li>
</ul>
<p><b>4. Producer-consumer problem</b></p>
[[FIG 3.22]]
<ul>
<li>A producer puts items into a shared buffer and a consumer takes them out. The consumer must not take from an empty buffer, and the producer must not overwrite an item that is not yet taken.</li>
<li>The buffer methods are synchronized, so only one thread changes the buffer at a time.</li>
<li><code>wait()</code>: the thread releases the lock and sleeps until notified. <code>notify()</code> wakes one waiting thread; <code>notifyAll()</code> wakes all of them.</li>
<li>wait(), notify() and notifyAll() belong to the Object class. Called outside synchronized code, they throw IllegalMonitorStateException.</li>
<li>Put wait() inside a while loop, so the condition is tested again after the thread wakes.</li>
</ul>
<p>Program: a single-slot buffer. The producer thread puts 1 to 5 and main is the consumer. Each Consumed line comes before the next Produced line.</p>
[[PROG ProdConsDemo]]
<div class="tw"><table>
<tr><th>Basis</th><th>wait()</th><th>sleep(ms)</th></tr>
<tr><td>Defined in</td><td>Object class</td><td>Thread class (static method)</td></tr>
<tr><td>Lock</td><td>Releases the lock on the object</td><td>Keeps any lock it holds</td></tr>
<tr><td>Must be called</td><td>Inside synchronized code</td><td>Anywhere</td></tr>
<tr><td>Thread wakes when</td><td>notify() or notifyAll() is called, or the wait time ends</td><td>The time ends, or another thread calls interrupt()</td></tr>
</table></div>
<div class="mn"><b>Mnemonic</b> <b>Wait lets the lock go, sleep keeps it.</b></div>
<div class="note"><b>Common mistake:</b> a thread with priority 10 does not always run first, and two threads of the same priority do not take fixed turns.</div>
<div class="note"><b>If asked for fewer marks:</b> 8 marks = synchronization with the lost-update example, Fig 3.20 and the SyncCounterDemo program. 7 marks = add thread priority with Fig 3.18. 5 marks = producer-consumer bullets with Fig 3.22, no program.</div>
<div class="recall"><b>Quick recall</b> Race condition = result depends on timing. Synchronized method locks the whole method, block locks chosen statements. Producer waits when the slot is full, consumer waits when it is empty.</div>
""" + TOP

SEC13 = """<section class="topic" id="iq13"><h3>Q13. What is object serialization? Explain how objects are written to and read from a file, with a program. Explain the role of transient and static fields.</h3>
<p class="hook">Unit 4 · 15 marks · Likely · Serialization appeared in 1 of the 8 papers. File streams, which this answer builds on, are asked in 7 of the 8 papers.</p>
<div class="def"><b>Definition:</b> <mark>Serialization</mark> converts the state of an object into a stream of bytes. <mark>Deserialization</mark> is the reverse: the bytes are read back and rebuilt into an object of the same class.</div>
[[FIG 4.24]]
<p><b>Uses of serialization</b></p>
<ul>
<li>Saving object state permanently.</li>
<li>Storing objects in files, and transferring them across a network.</li>
<li>Supporting caching, and sending objects between Java applications.</li>
<li>Saving application sessions.</li>
</ul>
<p><b>Steps to serialize and deserialize</b></p>
<ol>
<li>Make the class implement <code>Serializable</code>.</li>
<li>Create the object with <code>new</code>.</li>
<li>Open an ObjectOutputStream on a FileOutputStream, then call <code>writeObject(obj)</code> for each object and <code>close()</code>.</li>
<li>Open an ObjectInputStream on a FileInputStream, call <code>readObject()</code> in the same order, cast each result, then <code>close()</code>.</li>
</ol>
[[FIG 4.25]]
<ul>
<li><mark>Serializable</mark> is a marker interface: it declares no methods. It only allows the class to be saved.</li>
<li><code>writeObject()</code> writes the object and every object it refers to. Each of those must also be Serializable, or NotSerializableException is thrown.</li>
<li><code>readObject()</code> returns an Object, so the result must be cast. Objects must be read in the order they were written. The constructor does not run when an object is read back.</li>
<li>A class that cannot be found at read time throws ClassNotFoundException, a checked exception.</li>
</ul>
<p><b>transient and static fields</b></p>
<ul>
<li><mark>transient</mark> fields are not saved. After reading they get default values (0, null or false).</li>
<li><mark>static</mark> fields belong to the class, not the object, so they are not saved. Reading shows the static value the class has at that moment.</li>
<li><mark>serialVersionUID</mark> is the version number of the class. If the class changes and the number no longer matches the file, reading is refused.</li>
</ul>
[[FIG 4.26]]
<div class="tw"><table>
<tr><th>Point</th><th>Serialization</th><th>Deserialization</th></tr>
<tr><td>Meaning</td><td>Object to bytes</td><td>Bytes to object</td></tr>
<tr><td>Stream class</td><td>ObjectOutputStream</td><td>ObjectInputStream</td></tr>
<tr><td>Method</td><td><code>writeObject(obj)</code></td><td><code>readObject()</code>, returns Object, needs a cast</td></tr>
<tr><td>Checked exceptions</td><td>IOException</td><td>IOException and ClassNotFoundException</td></tr>
<tr><td>Transient and static fields</td><td>Not written</td><td>Transient gets a default value; static keeps the class value</td></tr>
</table></div>
<p>Program 1: two Student objects are written to student.dat, then read back in the same order. Both steps happen in one run.</p>
[[PROG SerialDemo]]
<p>Program 2: a transient field and a static field. The static value is changed before reading, which shows that it is not restored from the file.</p>
[[PROG TransientStaticDemo]]
<div class="ex"><b>Example</b>
<div class="step">The constructor sets pin = "4321", but pin is transient, so the file holds only user = "Asha".</div>
<div class="step">After readObject(), pin has the default value of a String, which is null.</div>
<span class="ans">Output: User: Asha, PIN: null, Bank: New Bank. The static bank value is the one set before reading.</span></div>
<div class="mn"><b>Mnemonic</b> <b>Static stays, Transient skips</b>: neither is written to the file.</div>
<div class="note"><b>Common mistake:</b> forgetting <code>implements Serializable</code>. The program compiles, but writeObject() throws NotSerializableException at run time.</div>
<div class="note"><b>If asked for fewer marks:</b> 8 marks = definition, the uses, the steps and Fig 4.25 with the SerialDemo program. 5 marks = definition, the steps and the serialization table, no program.</div>
<div class="recall"><b>Quick recall</b> Serialization = writeObject() through ObjectOutputStream; deserialization = readObject() through ObjectInputStream with a cast; the class must implement Serializable; transient is skipped; static is not stored.</div>
""" + TOP

SEC14 = """<section class="topic" id="iq14"><h3>Q14. Explain the primitive data types in Java with their sizes and default values. Explain widening and narrowing conversions. Write a program that takes command-line arguments and prints the table of a given number in the form a*b = c.</h3>
<p class="hook">Unit 1 · 15 marks · Likely · The command-line table task is Dec 2024 311501 Part B Q2(a), 10 marks. Data types are Dec 2024 311501 Part B Q5(b) (5 marks) and May 2024 312402 Part B Q3(a) (5 marks).</p>
<div class="def"><b>Definition:</b> A <mark>primitive data type</mark> is a built-in type that holds a simple value directly in memory, without creating an object. Java has 8 primitive types.</div>
<div class="tw"><table>
<tr><th>Type</th><th>Size</th><th>Default value</th><th>Range</th></tr>
<tr><td><code>byte</code></td><td>8 bits (1 byte)</td><td><code>0</code></td><td>-128 to 127</td></tr>
<tr><td><code>short</code></td><td>16 bits (2 bytes)</td><td><code>0</code></td><td>-32,768 to 32,767</td></tr>
<tr><td><code>int</code></td><td>32 bits (4 bytes)</td><td><code>0</code></td><td>-2<sup>31</sup> to 2<sup>31</sup>-1</td></tr>
<tr><td><code>long</code></td><td>64 bits (8 bytes)</td><td><code>0L</code></td><td>-2<sup>63</sup> to 2<sup>63</sup>-1</td></tr>
<tr><td><code>float</code></td><td>32 bits (4 bytes)</td><td><code>0.0f</code></td><td>about 1.4e-45 to 3.4e+38</td></tr>
<tr><td><code>double</code></td><td>64 bits (8 bytes)</td><td><code>0.0d</code></td><td>about 4.9e-324 to 1.7e+308</td></tr>
<tr><td><code>char</code></td><td>16 bits (2 bytes)</td><td><code>'&#92;u0000'</code></td><td>0 to 65,535 (Unicode)</td></tr>
<tr><td><code>boolean</code></td><td>1 bit (JVM dependent)</td><td><code>false</code></td><td><code>true</code> or <code>false</code></td></tr>
</table></div>
[[FIG 1.10]]
<p><b>Variables</b></p>
<ul>
<li><mark>Local</mark> variable: declared inside a method or block. It has no default value and must be given a value before use.</li>
<li><mark>Instance</mark> variable: one copy per object. <mark>Static</mark> variable: one copy per class, shared by all objects.</li>
</ul>
<p><b>Widening and narrowing</b></p>
<ul>
<li><mark>Widening</mark> (implicit): a smaller type becomes a larger one automatically, with no data loss: byte &rarr; short &rarr; int &rarr; long &rarr; float &rarr; double.</li>
<li><mark>Narrowing</mark> (explicit): a larger type is converted to a smaller one with a cast, and data can be lost. <code>(int) 9.8</code> gives 9.</li>
</ul>
[[FIG 1.11]]
<p>Program: primitive data types, widening and narrowing casts.</p>
[[PROG DataTypeDemo]]
<p><b>Operators</b>: arithmetic (+ - * / %), unary and increment (++, --), relational (== != &gt; &lt; &gt;= &lt;=), logical (&amp;&amp;, ||, !), bitwise (&amp;, |, ^, ~, shifts), assignment (=, +=, ...), cast (type), ternary (cond ? a : b) and instanceof. The &amp;&amp; operator stops evaluating when the first condition is false; the &amp; operator does not.</p>
[[FIG 1.14]]
<p><b>Command-line arguments</b></p>
<ul>
<li>Each command-line argument reaches main() through the <code>String[] args</code> parameter, as a String.</li>
<li><code>args.length</code> is the count, and <code>args[0]</code> is the first argument. Convert a number with <code>Integer.parseInt(args[0])</code>.</li>
<li>From a terminal: <code>java ArgsTableB 7 5</code> prints the table of 7 from 1 to 5. The checker passes no arguments, so the program sets args in code.</li>
</ul>
[[NEW ArgsTableB]]
<div class="mn"><b>Mnemonic</b> widening order <b>B-S-I-L-F-D</b> (Byte, Short, Int, Long, Float, Double).</div>
<div class="note"><b>Common mistake:</b> writing <code>int x = 9.8;</code>. A double cannot go into an int without an explicit cast.</div>
<div class="note"><b>If asked for fewer marks:</b> 8 marks = the data type table, the variable and widening/narrowing bullets with Fig 1.11, and the command-line program. 5 marks = the data type table and the widening/narrowing bullets.</div>
<div class="recall"><b>Quick recall</b> 8 primitive types; widening is automatic, narrowing needs a cast; command-line arguments arrive as Strings in args[].</div>
""" + TOP

SEC15 = """<section class="topic" id="iq15"><h3>Q15. Write short notes on any three of the following: (a) static methods and static members, (b) the final keyword, (c) the this and super keywords, (d) access modifiers, (e) objects as method arguments and containership.</h3>
<p class="hook">Unit 2 · 15 marks · Likely · "Write short notes on any three" appears in Dec 2025 BCA 311508 Q7 (static methods, 15 marks) and Dec 2025 B.Sc (MAC) 326507 Q7. The final keyword is in 6 of the 8 papers, this in 5 and access modifiers in 3.</p>
<h4>(a) Static methods and static members</h4>
<div class="def"><b>Definition:</b> A <mark>static</mark> member belongs to the class, not to an object. There is one shared copy for all objects. A static method is called as <code>ClassName.method()</code>.</div>
[[FIG 2.7]]
<ul>
<li>A static variable has one copy, shared by all objects, and is created when the class is loaded.</li>
<li>A static method can use static members directly, but cannot use this, super or instance variables.</li>
<li>A static block runs once, when the class is loaded, before any object is created.</li>
<li><code>main</code> is static, so the JVM can call it without creating an object.</li>
</ul>
[[PROG CounterDemo]]
<div class="note"><b>Common mistake:</b> using an instance field inside main directly. A static method has no this, so create an object first.</div>
<h4>(b) The final keyword</h4>
<div class="def"><b>Definition:</b> <mark>final</mark> is a non-access modifier that locks a variable, a method or a class.</div>
[[FIG 2.26]]
<ul>
<li><mark>final variable</mark>: a constant. It is given a value once, at declaration or in the constructor, and never changed after that.</li>
<li><mark>final method</mark>: can still be inherited and called, but a subclass cannot override it.</li>
<li><mark>final class</mark>: cannot be extended. Its objects and methods still work. String is a final class.</li>
</ul>
<div class="tw"><table>
<tr><th>Applied to</th><th>What it prevents</th><th>Still allowed</th></tr>
<tr><td>Variable</td><td>Re-assigning the value after it is initialised</td><td>Reading the value</td></tr>
<tr><td>Method</td><td>A subclass overriding it</td><td>A subclass inheriting and calling it</td></tr>
<tr><td>Class</td><td>Any class extending it</td><td>Creating objects and calling methods</td></tr>
</table></div>
<h4>(c) The this and super keywords</h4>
<div class="def"><b>Definition:</b> <mark>this</mark> refers to the current object. <mark>super</mark> refers to the immediate parent class.</div>
[[FIG 2.6]]
<ul>
<li><code>this.field = value</code> separates a field from a parameter with the same name.</li>
<li><code>this(...)</code> calls another constructor of the same class. It must be the first statement.</li>
<li><code>super.field</code> and <code>super.method()</code> reach the parent's member that the child has hidden or overridden.</li>
<li><code>super(...)</code> calls the parent's constructor. It must be the first statement.</li>
</ul>
[[PROG ScopeDemo]]
<h4>(d) Access modifiers</h4>
<div class="def"><b>Definition:</b> An <mark>access modifier</mark> decides from where a class, field, method or constructor can be used. Java has private, default (no keyword written), protected and public.</div>
[[FIG 2.23]]
<div class="tw"><table>
<tr><th>Modifier</th><th>Within class</th><th>Within package</th><th>Outside package, by subclass</th><th>Outside package</th></tr>
<tr><td>private</td><td>Y</td><td>N</td><td>N</td><td>N</td></tr>
<tr><td>default</td><td>Y</td><td>Y</td><td>N</td><td>N</td></tr>
<tr><td>protected</td><td>Y</td><td>Y</td><td>Y</td><td>N</td></tr>
<tr><td>public</td><td>Y</td><td>Y</td><td>Y</td><td>Y</td></tr>
</table></div>
<div class="mn"><b>Mnemonic</b> widening scope <b>C-P-S-E</b>: Class only (private), Package (default), Subclass elsewhere (protected), Everyone (public).</div>
<h4>(e) Objects as method arguments and containership</h4>
<ul>
<li>Java passes a copy of the object's reference. A method can change the object's fields, but reassigning the parameter does not change the caller's variable.</li>
<li><mark>Containership</mark> (HAS-A): a class holds an object of another class as a field. A Bike HAS-A Engine, so the Bike delegates work to the engine.</li>
</ul>
[[FIG 2.28]]
<div class="note"><b>If asked for fewer marks:</b> 8 marks = any two notes in full with their figures. 5 marks = one note in full, for example (b) final with Fig 2.26 and its table.</div>
<div class="recall"><b>Quick recall</b> static = one shared copy per class; final = constant, no override, no extend; this = current object; super = parent; access = private &lt; default &lt; protected &lt; public.</div>
""" + TOP

SEC16 = """<section class="topic" id="iq16"><h3>Q16. Explain one-dimensional and two-dimensional arrays in Java with a program. Explain the if-else, switch, for, while and do-while statements. Explain how to read input from the console using BufferedReader or Scanner, and print formatted output with printf.</h3>
<p class="hook">Unit 1 and Unit 4 · 15 marks · Syllabus gap · No paper asked this combined question in the 8 papers. Each part is a syllabus line: arrays and control statements are in Unit I, console input and printf are in Unit IV.</p>
<h4>(a) Arrays</h4>
<div class="def"><b>Definition:</b> An <mark>array</mark> is a fixed-size, indexed collection of elements of the same type, stored in heap memory. Indices run from 0 to <code>length - 1</code>.</div>
[[FIG 1.21]]
<ul>
<li><mark>Declaration</mark> only creates a reference: <code>int marks[];</code> or <code>int[] marks;</code>.</li>
<li><mark>Creation</mark> with <code>new</code> allocates the elements, and each gets the default value: <code>marks = new int[6];</code>.</li>
<li><mark>Declaration with values</mark>: <code>int marks[] = {60, 58, 70, 80, 78, 89};</code>.</li>
<li><mark>2D array</mark>: <code>int m[][] = new int[3][6];</code> is 3 rows and 6 columns, accessed as <code>m[r][c]</code>.</li>
<li><mark>Jagged array</mark>: a 2D array whose rows have different lengths.</li>
</ul>
[[FIG 1.22]]
<p>Program 1: a 1D array, with its sum and maximum.</p>
[[PROG Array1DDemo]]
<p>Program 2: a 2D array, with rows and columns traversed by nested loops.</p>
[[PROG TwoDarray]]
<h4>(b) Control statements</h4>
<ul>
<li><mark>if</mark> and <mark>if-else</mark>: the block runs when the condition is true (the else block when it is false). An else-if ladder tests several conditions in turn.</li>
<li><mark>switch</mark>: a multi-way branch on an int, char or String value. <code>break</code> stops the fall-through to the next case.</li>
<li><mark>for</mark>: entry-controlled, used when the number of repetitions is known.</li>
<li><mark>while</mark>: entry-controlled, the condition is tested first, so the body may run zero times.</li>
<li><mark>do-while</mark>: exit-controlled, the body runs at least once.</li>
<li><code>break</code> leaves the innermost loop or switch. <code>continue</code> skips to the next iteration.</li>
</ul>
[[FIG 1.19]]
<h4>(c) Console input and formatted output</h4>
<ul>
<li><mark>BufferedReader</mark> with InputStreamReader: <code>readLine()</code> returns a whole line as a String, and null at the end of input. Convert numbers with <code>Integer.parseInt()</code>.</li>
<li><mark>Scanner</mark>: <code>next()</code> reads one token; <code>nextLine()</code> reads the rest of the line; <code>nextInt()</code> reads an int.</li>
<li>After <code>nextInt()</code>, the Enter key is still in the input. One extra <code>nextLine()</code> clears it (Fig 4.11).</li>
<li><mark>printf()</mark> formats output: %d integer, %f or %.2f decimal, %s String, %c char, %b boolean, %x hexadecimal, %n new line.</li>
</ul>
[[FIG 4.11]]
<p>Program: Scanner reads a name, an age and a city from the keyboard. The input is given in data-stdin, which the checker feeds.</p>
[[PROG ConsoleScannerDemo]]
<div class="note"><b>Common mistake:</b> <code>printf("%d", 85.5)</code> compiles but fails at run time with IllegalFormatConversionException. Use %f or %.2f for a double.</div>
<div class="note"><b>If asked for fewer marks:</b> 8 marks = the array definition, Fig 1.21 and Array1DDemo, with the array bullets. 5 marks = the control statements bullets with Fig 1.19, or the console input bullets with Fig 4.11.</div>
<div class="recall"><b>Quick recall</b> Arrays: declare, new, index from 0. Loops: for known count, while tests first, do-while runs once. Input: readLine gives a line, nextInt a number; printf uses %d, %f, %s.</div>
""" + TOP

BANK_PRED = [
 ("(a) Differentiate between object-oriented and procedure-oriented programming. Is Java purely object oriented?",
  "Procedure-oriented programming focuses on the process (functions, top-down). Object-oriented programming focuses on data (objects and classes, bottom-up). Encapsulation gives data security and inheritance gives reuse. Java is object oriented, but its primitive types such as int and char hold simple values without creating an object, so it is not purely object oriented in the strictest sense."),
 ("(b) What is the difference between a class and an object?",
  "A class is a blueprint that defines the fields and methods common to one kind of thing. An object is an instance of a class, created with new in memory, with its own state (field values) and behaviour (methods)."),
 ("(c) What are the uses of the this keyword?",
  "this.field refers to the current object's field when a parameter has the same name. this(...) calls another constructor of the same class and must be the first statement."),
 ("(d) Name three uses of the final keyword.",
  "A final variable is a constant that cannot be changed once initialised. A final method cannot be overridden by a subclass. A final class cannot be extended; String is an example."),
 ("(e) Differentiate between an abstract class and an interface.",
  "An abstract class uses the abstract keyword and is extended by one parent; it may have constructors, any variables, and both abstract and concrete methods. An interface uses the interface keyword and is implemented by a class (many are allowed); its methods are public abstract and its variables are public static final constants; it has no constructors."),
 ("(f) Differentiate between checked and unchecked exceptions.",
  "Checked exceptions (IOException, ClassNotFoundException) extend Exception; the compiler forces a catch or a throws. Unchecked exceptions extend RuntimeException (ArithmeticException, NullPointerException) and need no handling."),
 ("(g) What is the difference between run() and start()? Differentiate between extends Thread and implements Runnable.",
  "start() creates a new thread that then calls run(). Calling run() directly runs the code in the current thread, so no new thread is made. A class can extend Thread (only one superclass) or implement Runnable (free to extend another class, and one task can go to several threads)."),
 ("(h) What is thread synchronization? What is thread priority?",
  "Synchronization lets only one thread at a time run code that changes shared data, using the lock of an object (a synchronized method or block). Thread priority is an integer from 1 to 10 (5 for threads created in main) that the scheduler uses only as a hint."),
 ("(i) Differentiate between byte streams and character streams.",
  "Byte streams (InputStream, OutputStream, FileInputStream) handle 8-bit bytes for binary data such as images. Character streams (Reader, Writer, FileReader) handle 16-bit Unicode characters for text."),
 ("(j) What is the Java Virtual Machine? What is bytecode?",
  "The JVM is the runtime engine that loads the bytecode (.class file), verifies it and runs it by interpreting it or compiling it just in time. Bytecode is the platform-independent code made by javac, so one .class file runs on any operating system that has a JVM."),
]
BANK_OTHER = [
 ("What is the scope of a Java variable?",
  "The scope is the block in which a variable can be used; a block runs from { to }. A local variable exists only while its block runs. An instance variable lives as long as its object, and a static variable as long as its class is loaded."),
 ("How is data hiding implemented in Java? Why is encapsulation useful?",
  "Data hiding is done by declaring fields private, so only the class's own code can access them. Encapsulation binds the data and the methods together in one class. It protects the data from outside misuse and makes the class easier to change and debug."),
 ("What is the significance of each word in public static void main(String[] args)?",
  "public: the JVM can call it from outside the class. static: the JVM can call it without creating an object. void: it returns no value. main: the name the JVM looks for as the entry point. String[] args: the command-line arguments."),
 ("How do we set the CLASSPATH?",
  "Set it when the .class file is in another folder or drive, for example set classpath=C:\\classes;. The dot is the current folder. javac and java then search these folders as well."),
 ("Name three built-in exception classes.",
  "ArithmeticException (divide by zero), ArrayIndexOutOfBoundsException (index out of range), NullPointerException (method called on null). NumberFormatException and IOException are also built in."),
 ("What does the JVM do when an exception occurs in a program?",
  "If no catch block handles the exception, the JVM's default exception handler prints the exception name, its message and the stack trace, then ends the program."),
 ("What is the purpose of the try-catch block?",
  "The try block holds the code that may throw an exception. The catch block names one exception type and holds the code that runs when that type is thrown, so the program can continue instead of stopping."),
 ("What are the benefits of multithreaded programming?",
  "Responsive programs, since one thread can wait while another keeps the screen responding. Economy, since a thread is cheaper to create and switch than a process. Shared memory between threads, and parallel execution on multi-core CPUs."),
 ("List the access specifiers used in Java.",
  "private: only inside the same class. default (no keyword): same package. protected: same package, plus subclasses in other packages. public: everywhere."),
 ("What is method overriding? Give an example.",
  "A child class gives its own body to a parent method with the same name, parameters and return type. A call through a parent reference runs the child's version at run time, for example Animal.sound() overridden by Dog.sound()."),
 ("Define abstraction with a simple example.",
  "Abstraction hides the implementation detail and shows only the functionality. Example: a user pays by UPI by typing the amount and pressing send, while the steps behind the payment stay hidden."),
 ("What is the role of the super keyword in inheritance?",
  "super refers to the parent class. super.field and super.method() reach a parent member that the child has hidden or overridden. super(...) calls the parent's constructor and must be the first statement."),
 ("What is an object in Java?",
  "An object is an instance of a class, created with new. It has its own state (its field values) and behaviour (the methods of its class)."),
 ("How do we declare a method static?",
  "Write the static keyword before the return type, for example public static void show(). A static method is called as ClassName.show() without creating an object, and it cannot use instance variables directly."),
 ("What is the default value of a local variable?",
  "A local variable has no default value. It must be given a value before it is used. Instance and static variables get default values (0, null or false), but local variables do not."),
 ("What is a file in Java?",
  "The File class (package java.io) represents a file or a directory path. It can check, create or delete the entry, but it does not read or write the data. The stream classes do the reading and writing."),
 ("Differentiate between wait(), sleep() and yield().",
  "wait() is an Object method, called inside synchronized code; it releases the lock until notify(). sleep(ms) is a Thread method that pauses the thread for the given time and keeps any lock it holds. yield() is a hint to give up the CPU to other runnable threads."),
]


def bank():
    items = BANK_PRED + BANK_OTHER
    pairs = "".join(f"<dt>{i}. {q}</dt><dd>{a}</dd>\n" for i, (q, a) in enumerate(items, 1))
    return ('<section class="topic" id="iq-1m"><h3>1.5-mark questions</h3>\n'
            f'<dl class="sa">\n{pairs}</dl>\n' + TOP)


SECTIONS = [SEC9, SEC10, SEC11, SEC12, SEC13, SEC14, SEC15, SEC16, bank()]
