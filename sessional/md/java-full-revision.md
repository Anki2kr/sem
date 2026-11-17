BCG-301-V · BCA SEMESTER V

# Java Programming

Quick revision · end-semester exam · definitions, diagrams, differences, mnemonics, short answers. Full notes: java-full-notes.html

Unit I · Java Language BasicsUnit II · Classes, Inheritance and PolymorphismUnit III · Exceptions and MultithreadingUnit IV · I/O in Java

## Unit I Java Language Basics

Introduction to Java, features, JVM architecture, primitive types, operators, expressions, control flow statements, and arrays.

### Important for the sessional

1. **Full Unit I**: every section 1.1 to 1.9 (start here)
2. Difference between method overloading and method overriding, with example
3. Explain abstract class and interface in Java
4. Short note: (a) Array of objects, (b) Class and objects
5. Packages (in the syllabus)

### 1.1 Introduction to Java, JDK, JRE and JVM

> **Definition: Java** is a high-level, object-oriented, class-based, platform-independent programming language created by James Gosling at Sun Microsystems in 1995.

**Fig 1.1 · Relationship between JDK, JRE, and JVM**

Diagram labels: JDK (Java Development Kit) | Development tools (javac, jar, jdb) + JRE | JRE (Java Runtime Environment) | Library classes (rt.jar / java.base) + JVM | JVM (Java Virtual Machine) | Executes bytecode on target CPU & OS

Draw it: three nested rectangles with JDK on top, JRE in the middle, JVM inside at the bottom.

> **Common mistake:** thinking `jdb` is what executes a program. Compiling uses `javac`; running uses `java`; `jdb` is only for debugging.

| Feature | JDK | JRE | JVM |
|---|---|---|---|
| Full form | Java Development Kit | Java Runtime Environment | Java Virtual Machine |
| Purpose | Development & Compilation | Running applications | Executing bytecode |
| Contains | JRE + Tools (`javac`) | JVM + Core Libraries | Class Loader + Execution Engine |
| Target User | Java Developers | End Users / Application Runners | Internal Engine |

**Fig 1.2 · Levels of programming languages**

Diagram labels: Object-Oriented (e.g. Java) | code organised as objects: data + behaviour together | Procedural / Structured (e.g. C) | a collection of functions, top-down design | Assembly Language | mnemonics such as MOV, ADD | Machine Language | raw 0s and 1s the CPU runs directly

Draw it: 4 stacked boxes, "Object-Oriented" on top down to "Machine Language (0,1)" at the bottom.

| Procedure-Oriented (e.g. C) | Object-Oriented (e.g. Java) |
|---|---|
| Focuses mainly on **process** | Focuses mainly on **data** |
| Uses a top-down approach | Uses a bottom-up approach |
| Each function is considered a separate module | Each class is considered a separate module (a class is a collection of methods) |
| Does not support real-time applications well | Suitable for all types of applications |
| Difficult to debug and extend an application | Easy to debug and extend an application |
| Does not provide security for data | Provides security (encapsulation) |
| Less reusability | More reusability (inheritance) |

| Pillar | Meaning | Example |
|---|---|---|
| **Object** | a real-world entity with state (variables) and behaviour (methods) | a car — state: colour; behaviour: accelerate, brake |
| **Class** | a blueprint that defines the variables and methods common to all objects of one kind | class `Bicycle` for every bicycle object |
| **Abstraction** | hiding internal details and showing only functionality | pressing the accelerator without knowing the engine's internal working |
| **Encapsulation** | binding data and code together into a single unit | all fields and methods wrapped inside one Java class |
| **Inheritance** | one class acquires the properties and behaviour of another (parent) class | MountainBike, RacingBike inherit from class Bicycle |
| **Polymorphism** | one task performed in different ways | message "move" — a man walks, a fish swims, a bird flies |

**Fig 1.3 · Key architectural features of the Java platform**

Diagram labels: Simple & OOP | Easy syntax, no pointers, pure object model | Platform Independent | WORA: bytecode runs everywhere | Secure & Robust | Bytecode verifier & garbage collection | Architecture Neutral | Fixed primitive data type sizes | Multithreaded | Built-in thread support for concurrency | High Performance / JIT | Just-In-Time compiler speeds up loop execution

Draw it: a 3x2 grid of feature boxes highlighting simple, platform independent, robust, secure, multithreaded, and JIT compiler.

> **Mnemonic S-P-O-R-T-S-M-D**: Simple, Platform-independent, Object-oriented, Robust, Threaded (multithreaded), Secure, Multithreaded, Distributed.

**Fig 1.4 · All 12 Java buzzwords at a glance**

Diagram labels: Simple | Object-Oriented | Platform independent | Secured | Robust | Architecture neutral | Portable | Dynamic | Interpreted | High performance | Multithreaded | Distributed

Draw it: a 4-column, 3-row grid of 12 small boxes, one buzzword per box.

> **Mnemonic** remember all 12 in three groups of four — **SOPS** (Simple, OOP, Platform-independent, Secured) · **RAPD** (Robust, Architecture-neutral, Portable, Dynamic) · **IHMD** (Interpreted, High-performance, Multithreaded, Distributed).

> **Definition:** Java is both a **programming language** and a **platform** — a platform is any hardware or software environment in which a program runs; Java supplies its own software platform, the JRE.

**Fig 1.5 · How Java got its name**

Diagram labels: Green Team | Sun engineers, June 1991 | first called | "Greentalk" | by James Gosling,.gt files | renamed to | "Oak" | already trademarked elsewhere | renamed in 1995 to | "Java" | after Java coffee

Draw it: 4 boxes in a row joined by labelled arrows: Green Team → Greentalk → Oak → Java.

> **Quick recall** JDK = JRE + Tools; JRE = JVM + Libraries; JVM executes bytecode. Java is platform independent because of bytecode. 12 buzzwords, 6 OOP pillars, born 1991 as "Oak", renamed "Java" in 1995.

### 1.2 Java Virtual Machine (JVM) Architecture & Execution Pipeline

> **Definition:** The **JVM** (Java Virtual Machine) is a runtime engine that loads intermediate **bytecode** (`.class` file) produced by `javac`, verifies it, and converts it into machine code for execution.

**Fig 1.6 · Java compilation and execution pipeline**

Diagram labels: Hello.java | Source code | javac | Hello.class | Bytecode | JVM | Machine Code | CPU execution

Draw it: horizontal chain from.java file box through javac arrow to.class bytecode box through JVM arrow to machine code box.

**Fig 1.7 · JVM Internal Architecture Subsystems**

Diagram labels: Class Loader Subsystem | Load → Link (Verify, Prepare, Resolve) → Initialize | Method Area | Class structures | Heap Area | Objects & GC | Stack Area | Frames & locals | PC Register | Next instruction | Native Stack | C/C++ frames | Execution Engine | Interpreter + JIT Compiler + Garbage Collector

Draw it: stack diagram showing Class Loader at top, 5 Runtime Data Areas in middle rows, and Execution Engine at bottom.

| Stage | What happens |
|---|---|
| Compile-time (`javac`) | The `.java` source file is checked for syntax errors and translated into platform-independent bytecode (`.class`). |
| Run-time (`java` / JVM) | The class loader loads the bytecode, verifies it, and the execution engine converts it into native machine instructions to run. |

> **Common mistake:** Thinking bytecode is CPU machine code. Bytecode is instructions for the JVM; the JVM translates it into CPU instructions.

> **Quick recall** JVM architecture = Class loader subsystem + Runtime memory areas (Heap, Stack, Method area) + Execution Engine (Interpreter + JIT + GC).

### 1.3 Structure of a Java Program

> **Definition:** A Java program consists of one or more class definitions where execution begins at the `public static void main(String[] args)` entry point.

**Fig 1.8 · Execution sequence of the HelloWorld program**

Diagram labels: JVM Start | Load HelloWorld.class | Execute main(String[] args) | System.out.println("Hello, Java!") | JVM Exit

Draw it: vertical flow from Start oval to class load box to main execution box to I/O print box to Stop oval.

**Fig 1.9 · Steps to write, compile and run a Java program**

Diagram labels: Start | Install the JDK; add its | bin | folder to the PATH | Compile: javac ClassName.java → creates ClassName.class | Run: java ClassName | Output appears

Draw it: vertical flow — Start oval, 4 process/IO boxes, Stop oval.

| Type | Syntax | Use |
|---|---|---|
| Single-line | `// comment` | comments out one line |
| Multi-line | `/* comment */` | comments out multiple lines |
| Documentation | `/** comment */` | read by the `javadoc` tool to auto-generate HTML documentation |

> **Quick recall** File name must match public class name; `public static void main(String[] args)` is mandatory for execution. Steps: install JDK → set PATH → write → `javac` → `java`. 3 comment types: `//`, `/* */`, `/** */`.

### 1.4 Primitive Data Types, Variables, Literals, and Type Casting

> **Definition:** A **primitive data type** is a predefined, built-in data type provided by Java that directly holds simple values in memory without creating an object.

**Fig 1.10 · Hierarchy tree of Java Data Types**

Diagram labels: Java Data Types | Primitive | Integral (byte, short, int, long) | Floating Point (float, double) | Character (char) | Boolean (boolean) | Non-Primitive | Classes, Arrays, Interfaces

Draw it: top node Data Types branching into Primitive and Non-Primitive, listing the 8 primitives under Primitive.

| Type | Size (bits / bytes) | Default Value | Range | Example |
|---|---|---|---|---|
| `byte` | 8 bits (1 byte) | `0` | -128 to 127 | `byte b = 100;` |
| `short` | 16 bits (2 bytes) | `0` | -32,768 to 32,767 | `short s = 5000;` |
| `int` | 32 bits (4 bytes) | `0` | -2^31 to 2^31-1 | `int i = 42;` |
| `long` | 64 bits (8 bytes) | `0L` | -2^63 to 2^63-1 | `long l = 999L;` |
| `float` | 32 bits (4 bytes) | `0.0f` | ~1.4e-45 to ~3.4e+38 | `float f = 3.14f;` |
| `double` | 64 bits (8 bytes) | `0.0d` | ~4.9e-324 to ~1.7e+308 | `double d = 99.99;` |
| `char` | 16 bits (2 bytes) | `'\u0000'` | 0 to 65,535 (Unicode) | `char c = 'A';` |
| `boolean` | 1 bit (JVM dependent) | `false` | `true` or `false` | `boolean flag = true;` |

**Fig 1.11 · Automatic Widening Conversion hierarchy**

Diagram labels: byte | auto | short / char | int | long | float / double

Draw it: horizontal chain of types from byte up to double connected with right arrows for implicit widening.

**Fig 1.12 · The three categories of Java variables**

Diagram labels: Local variable | declared inside a method or block; exists only there | Instance variable | static | Static variable | declared with |; one copy shared by the whole class; cannot be local

Draw it: 3 boxes side by side — Local, Instance, Static — one line in each.

| Local | Instance | Static |
|---|---|---|
| Declared inside a method/block | Declared inside the class, outside methods | Declared inside the class, marked `static` |
| Exists only during that call | Exists as long as the object does | Exists as long as the class is loaded |
| One copy per method call | One copy per object | One copy shared by all objects |

> **Definition:** the **scope** of a variable is the block of code in which it is accessible; its **lifetime** is how long it stays in memory. A block begins with `{` and ends with `}` — one block is one new scope.

**Fig 1.13 · A variable's scope is the block it is declared in**

Diagram labels: method display() { } | int n = 9; | (scope: whole method) | for (...) { } | (a new, inner block) | int i = 0; | (scope: this loop only)

Draw it: root box "method", two children "n" and "loop block"; give the loop block its own child "i".

> **Mnemonic B-S-I-L-F-D** (Byte, Short, Int, Long, Float, Double) for integral to floating widening order.

> **Quick recall** Java has 8 primitive types; widening is automatic, narrowing requires explicit `(type)` cast. 3 variable categories: local (in a method), instance (per object), static (per class, shared).

### 1.5 Java Operators and Precedence

> **Definition:** An **operator** is a special symbol that operates on one, two, or three operands to perform calculations and produce a result value.

| Operator Category | Symbols | Description & Behavior |
|---|---|---|
| Arithmetic | `+`, `-`, `*`, `/`, `%` | Addition, subtraction, multiplication, division, modulus (remainder). |
| Unary / Increment | `++`, `--`, `+`, `-`, `!`, `~` | Pre-increment (`++x`: increment first), Post-increment (`x++`: use then increment). |
| Relational | `==`, `!=`, `>`, `<`, `>=`, `<=` | Compares two operands; returns boolean result. |
| Logical | `&&`, `\|\|`, `!` | Short-circuit AND (`&&`), short-circuit OR (`\|\|`), logical NOT. |
| Bitwise & Shift | `&`, `\|`, `^`, `~`, `<<`, `>>`, `>>>` | AND, OR, XOR, NOT, left-shift, signed right-shift, unsigned right-shift. |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=`, `%=` | Assigns value to variable; compound assignment performs op then assigns. |
| Cast | `(type)` | Explicitly converts (type-casts) a value from one data type to another, e.g. `(int) 9.8` gives `9`. |
| Ternary | `condition? val1: val2` | Shorthand `if-else` operator evaluating to `val1` if true, `val2` if false. |
| Type comparison | `instanceof` | Checks if an object is an instance of a specified class/interface. |

**Fig 1.14 · Operator precedence from highest (1) to lowest (10); left to right inside a level unless marked**

Diagram labels: 1. Postfix / unary | () ++ --! ~ (type) | (right to left) | 2. Multiplicative | * / % | 3. Additive | + - | 4. Shift | << >> >>> | 5. Relational | < > <= >= instanceof | 6. Equality | ==!= | 7. Bitwise | & | then | ^ | | | 8. Logical | && | || | 9. Ternary |?: | 10. Assignment | = += -= *=

Draw it: ten boxes in order, top to bottom; mark levels 1, 9 and 10 "right to left".

> **Common mistake:** Confusing `&&` (short-circuit logical AND) with `&` (bitwise AND). `&&` stops evaluating if the first condition is false.

> **Quick recall** Pre-increment (`++i`) increments before value use; post-increment (`i++`) uses current value first. Ternary format: `cond? trueVal: falseVal`.

### 1.6 Expressions, Evaluation, and Type Promotion

> **Definition:** An **expression** is a combination of variables, constants, operators, and method calls that evaluates to a single value governed by operator precedence and type promotion rules.

**Fig 1.15 · Expression Evaluation and Type Promotion Flow**

Diagram labels: float * byte | int / char | double * int | float + int | Result: double

Draw it: three top boxes for sub-expressions promoting to float, int, and double, combining down to a final double result box.

| Basis | Type Conversion | Type Casting |
|---|---|---|
| Performed by | The Java **compiler**, automatically | The **programmer**, manually |
| Direction | Widening (smaller → larger, e.g. `int` → `float`) | Usually narrowing (larger → smaller, e.g. `double` → `int`) |
| Syntax | None needed — happens implicitly | Explicit cast operator: `(type) value` |
| Data loss | Never (safe) | Possible (may truncate/lose precision) |

> **Quick recall** In expressions, smaller types (byte, short, char) auto-promote to `int`; if any double exists, the entire result becomes `double`. Conversion = compiler, automatic; Casting = programmer, manual `(type)`.

### 1.7 Selection Statements (if, if-else, switch)

> **Definition: Selection statements** (decision-making statements) allow a program to choose between different execution paths based on the boolean result of a condition or discrete value match.

**Fig 1.16 · Flowchart of if-else selection statement**

Diagram labels: number % 2 == 0? | false | true | Print "Even" | Print "Odd"

Draw it: decision diamond at top with true path going left to Even box and false path going right to Odd box.

**Fig 1.17 · Flowchart of multi-way switch statement branching**

Diagram labels: switch(day) | case 1: "Monday" | case 2: "Tuesday" | default: "Other"

Draw it: top box switch expression splitting into 3 parallel branch paths for case 1, case 2, and default.

**Fig 1.18 · If-else-if ladder flowchart (grade calculation, pattern continues for D/E)**

Diagram labels: Start | marks>=90? | Yes | Grade = A | No | marks>=80? | Grade = B | marks>=70? | Grade = C | Grade = F

Draw it: a vertical chain of diamonds, each "No" going down to the next diamond, each "Yes" branching right to a grade box; the last "No" ends at grade F.

| Basis | if-else / ladder | switch |
|---|---|---|
| Tests | Any boolean condition (ranges, multiple variables) | One variable/expression against fixed `int`/`char`/`String` values |
| Readability | Gets messy with many conditions | Cleaner for many discrete values |
| Fall-through | Not applicable | Happens if `break` is missed |
| Best for | Range checks (e.g. `marks>=90`) | Exact-value menus (e.g. day number, choice) |

> **Quick recall** `if-else` evaluates boolean expressions; `switch` matches discrete values. Always add `break` in `switch` cases.

### 1.8 Iteration & Jump Statements (for, while, do-while, break, continue)

> **Definition: Iteration statements** (loops) repeatedly execute a statement block as long as a loop termination condition remains true.

**Fig 1.19 · Flowchart comparison between while (entry-controlled) and do-while (exit-controlled) loops**

Diagram labels: while Loop (Entry-controlled) | Condition? | Loop Body | do-while Loop (Exit-controlled)

Draw it: left diagram for while (condition top, body bottom), right diagram for do-while (body top, condition bottom).

| Feature | while Loop | do-while Loop |
|---|---|---|
| Control Type | Entry-controlled | Exit-controlled |
| Condition Check | Tested at the beginning | Tested at the end |
| Minimum Executions | 0 times (if condition is false initially) | At least 1 time guaranteed |
| Syntax | `while(cond) {... }` | `do {... } while(cond);` |

**Fig 1.20 · Shared digit-extraction loop pattern (Palindrome checks the reversed number, Armstrong checks the sum of cubes)**

Diagram labels: Start | Read n; temp = n | n > 0? | Yes | r=n%10; n=n/10 | update sum with r | No | Compare | temp with sum

Draw it: Start → read box → diamond "n>0?" → Yes loops back after extracting one digit, No exits to a final compare box.

> **Quick recall** `while` checks condition first; `do-while` executes body at least once. `break` exits loop, `continue` skips iteration. A labelled `break label;`/`continue label;` targets an outer loop from inside a nested one.

### 1.9 Arrays (1D, 2D, and Jagged Arrays)

> **Definition:** An **array** is a fixed-size, contiguous indexed collection of homogeneous elements stored in contiguous heap memory.

| Advantage | Why |
|---|---|
| Code optimization | One variable holds many values; data is easy to retrieve and sort. |
| Random access | Any element can be read directly by its index, in `O(1)` time. |

**Fig 1.21 · 1D Array memory structure and zero-based indexing**

Diagram labels: 12 [0] | 45 [1] | 7 [2] | 23 [3] | 89 [4] | 34 [5] | Contiguous Heap Memory Locations (arr.length = 6)

Draw it: horizontal strip of 6 contiguous boxes with values and zero-based indices [0] to [5].

**Fig 1.22 · Memory layout comparison between 2D Regular Array and Jagged Array**

Diagram labels: 2D Matrix Array (2x2) | [0][0]=1 | [0][1]=2 | [1][0]=3 | [1][1]=4 | Jagged Array Layout | row[0] | val 1 | val 2 | row[1] | val 3

Draw it: left diagram 2x2 grid for regular 2D array, right diagram rows with different column lengths for jagged array.

**Fig 1.23 · Four steps from declaring an array reference to accessing its elements**

Diagram labels: Declare | int marks[]; | new | Create | heap block, size 6 | assign | Initialize | marks[0]=60... | Access | marks[i]

Draw it: 4 boxes in a row labelled Declare, Create, Initialize, Access with arrows between them.

> **Common mistake:** Array indices in Java start at `0` and end at `length - 1`. Accessing `arr[arr.length]` throws `ArrayIndexOutOfBoundsException`.

> **Common mistake:** Declaring an array (`int marks[];`) does **not** create it. Using an element before `new int[size]` has run throws `NullPointerException` because the reference still points to nothing.

> **Quick recall** Arrays in Java are zero-indexed objects stored on the heap; `arr.length` gives total size. Declaration makes a reference, `new` allocates the memory. Jagged arrays have sub-arrays of different row lengths.

### 1.10 Short answers (1 mark)

- **Q1. 1. Define JVM and Bytecode.**: JVM is an abstract execution engine that executes Java bytecode. Bytecode is the platform-independent intermediate format compiled from `.java` source code.

- **Q2. 2. Differentiate JDK, JRE, and JVM.**: JDK contains development tools + JRE; JRE contains class libraries + JVM; JVM is the execution runtime engine that runs bytecode.

- **Q3. 3. What is Write Once, Run Anywhere (WORA)?**: Java's architecture principle where code compiled into bytecode on one platform can run without modification on any OS containing a compatible JVM.

- **Q4. 4. What is the role of the JIT compiler?**: Just-In-Time compiler compiles frequently used bytecode sequences into native CPU instructions at runtime to accelerate execution speed.

- **Q5. 5. List the 8 primitive data types in Java.**: `byte`, `short`, `int`, `long`, `float`, `double`, `char`, and `boolean`.

- **Q6. 6. Differentiate widening and narrowing casting.**: Widening is automatic conversion of a smaller type to a larger type (e.g., `int` to `double`); narrowing is manual conversion of a larger type to smaller type with cast syntax `(int) d`.

- **Q7. 7. What is automatic type promotion in expressions?**: In expressions, `byte`, `short`, and `char` are promoted to `int`; if an operand is `long`, `float`, or `double`, the whole expression promotes to that larger type.

- **Q8. 8. Differentiate pre-increment and post-increment operators.**: Pre-increment (`++x`) increments the variable before evaluating its value; post-increment (`x++`) evaluates current value first before incrementing.

- **Q9. 9. What is short-circuit evaluation in logical operators?**: In `&&`, if the first condition is false, the second is skipped. In `||`, if the first condition is true, the second is skipped.

- **Q10. 10. Explain ternary operator syntax.**: Conditional shorthand: `condition? value_if_true: value_if_false;`.

- **Q11. 11. Differentiate while and do-while loops.**: `while` is an entry-controlled loop (0 min executions); `do-while` is exit-controlled, executing the loop body at least once.

- **Q12. 12. Differentiate break and continue statements.**: `break` exits the loop or switch block immediately; `continue` skips the remainder of the current iteration and jumps to the next loop evaluation.

- **Q13. 13. What is a jagged array?**: A multi-dimensional array where each row/sub-array can have a different number of columns/elements.

- **Q14. 14. How is array length obtained in Java?**: Using the built-in `.length` field of the array object (e.g., `arr.length`).

- **Q15. Q. What are the advantages and disadvantages of arrays in Java?**: Advantages: code optimization (one variable for many values) and random access (`O(1)` access by index). Disadvantage: fixed size - an array cannot grow at runtime, so the Collection framework is used when the size must change.

- **Q16. Q. Differentiate array declaration and array creation.**: Declaration (`int marks[];`) only creates a reference variable with no memory for elements; creation (`marks = new int[6];`) allocates memory on the heap for the given size and fills it with default values.

### 1.11 Long-answer frames (8 marks)

#### Q1. Explain Java features and the JVM internal architecture with neat diagrams.

1. Define Java and list its primary features (Simple, Platform-independent, OOP, Robust, Secure, Multithreaded, JIT).
2. Draw Fig 1.3 (Java Features box diagram).
3. Explain the compile & run pipeline: `.java` → `javac` → `.class` → JVM → native execution. Draw Fig 1.3.
4. Explain JVM Architecture components: Class Loader subsystem (Load, Link, Initialize).
5. Describe Runtime Data Areas: Method Area, Heap, Stack, PC Register, Native Method Stack. Draw Fig 1.4.
6. Describe Execution Engine: Interpreter, JIT Compiler, and Garbage Collector.
7. Conclusion: How JVM architecture ensures platform independence and automatic memory safety.

#### Q2. Explain primitive data types, variables, type conversion, and expression promotion with a worked example.

1. Define Primitive Data Types and draw the primitive classification tree (Fig 1.10).
2. Present the 8 Primitives Table (size in bits/bytes, default values, ranges, examples).
3. Explain Variables (local, instance, static) and Literals.
4. Differentiate Widening (implicit) vs Narrowing (explicit casting) with diagram Fig 1.7.
5. Explain Automatic Type Promotion rules in expressions.
6. Provide the worked expression calculation step-by-step with output verified by program `ExprDemo.java`.
7. Conclusion: Data type selection impact on memory efficiency and precision.

#### Q3. Explain all categories of Java operators with a precedence hierarchy table and program.

1. Define Operators and Operands.
2. Detail Arithmetic, Unary (pre vs post increment), Relational, and Logical (short-circuit) operators.
3. Explain Bitwise and Shift operators (`&`, `|`, `^`, `~`, `<<`, `>>`, `>>>`).
4. Explain Assignment, Compound Assignment, Ternary, and `instanceof` operators.
5. Draw Operator Precedence Hierarchy box diagram (Fig 1.14).
6. Write `OperatorDemo.java` program with code and exact output.
7. Conclusion: Importance of parenthesizing complex logical expressions.

#### Q4. Discuss decision-making and selection control statements in Java with flowcharts and code.

1. Define Selection Statements and their role in program control flow.
2. Explain `if`, `if-else`, and `else-if` ladder with flowchart Fig 1.10.
3. Explain `switch` statement, `case` matching, `default` block, and fall-through prevention with `break`.
4. Draw Switch flowchart Fig 1.11.
5. Write `SelectionDemo.java` illustrating both `if-else` and `switch`.
6. Table comparing `if-else` vs `switch` statement suitability.
7. Conclusion: Selection statements form the core of conditional execution logic.

#### Q5. Explain iteration statements (loops) and jump statements in Java with flowcharts.

1. Define Iteration Statements (loops) and differentiate entry-controlled vs exit-controlled loops.
2. Explain `for` loop, `while` loop, `do-while` loop, and enhanced `for` loop.
3. Draw flowchart comparing `while` vs `do-while` loop (Fig 1.19).
4. Present Table comparing `while` vs `do-while` features.
5. Explain jump statements: `break`, `continue`, and `return`.
6. Write `LoopDemo.java` program demonstrating `for`, `continue`, and `do-while`.
7. Conclusion: Loop selection guidelines based on iteration predictability.

#### Q6. What is an array? Explain 1D, 2D, and Jagged arrays with memory layouts and Java programs.

1. Define Array, indexing, and memory allocation on Heap.
2. Explain 1D Array declaration, creation, initialization, and length field with memory layout Fig 1.13.
3. Write 1D Array program (`Array1DDemo.java`) calculating sum and finding maximum.
4. Explain 2D Arrays (matrices) and Jagged Arrays (varying column lengths). Draw Fig 1.14.
5. Write 2D Matrix Addition program (`Array2DDemo.java`) with code and output.
6. Common array exceptions (`ArrayIndexOutOfBoundsException`, `NullPointerException`).
7. Conclusion: Arrays offer fast `O(1)` index access for fixed-size homogeneous data.

## Unit II Classes, Inheritance and Polymorphism

How Java builds programs out of classes and objects, reuses code through inheritance and containership, and lets one call behave in many ways.

### 2.1 Classes and objects

> **Definition:** A **class** is a user-defined blueprint that groups data (fields) and behaviour (methods) under one name. An **object** is an instance of a class: a real entity created in memory with the `new` keyword, having its own state (field values) and sharing the class's behaviour.

**Fig 2.1 · One class (blueprint) gives many objects, each with its own data**

Diagram labels: class Student | (roll, name, show()) | Object s1 | 1, Aman | Object s2 | 2, Riya | Object s3 | 3, Kabir

Draw it: one box on top for the class, three boxes below joined to it, write values inside each.

**Fig 2.2 · The reference variable lives on the stack; the object it points to lives on the heap**

Diagram labels: Stack (references) | Heap (objects) | s1 | s2 | roll=1, name=Aman | roll=2, name=Riya

Draw it: two tall boxes (Stack, Heap), small boxes s1, s2 in Stack, object boxes in Heap, arrows left to right.

| Class | Object |
|---|---|
| Blueprint / template | Instance of the blueprint |
| Logical entity, declared once | Physical entity, created many times |
| No heap memory for fields | Gets heap memory when created |
| Declared with `class` keyword | Created with `new` keyword |
| Example: `Student` | Example: `s1`, `s2` |

| Modifier | Visible in | Typical use |
|---|---|---|
| `private` | Same class only | Hide data (encapsulation) |
| default (no keyword) | Same package only | Package helpers |
| `protected` | Same package + subclasses in other packages | Members meant for children |
| `public` | Everywhere | Methods others must call |

> **Mnemonic Pri-De-Pro-Pub**: Private, Default, Protected, Public, from most closed to most open.

> **Common mistake:** `Student s3 = s1;` does NOT make a copy. Changing `s3.name` also changes what `s1` shows, because there is only one object.

**Fig 2.3 · Instance variable vs local variable: different memory, different lifetime**

Diagram labels: Instance variable | Local variable

Draw it: two side-by-side boxes titled Instance variable and Local variable, one line of facts under each.

| Instance variable | Local variable |
|---|---|
| Declared inside the class, outside methods | Declared inside a method, constructor or block |
| Memory allocated when the object is created | Memory allocated when the method is called |
| Gets a default value automatically | No default value; must be assigned before use |
| Lives as long as the object lives | Exists only while the method is executing |
| Example: `id`, `name` below | Example: `age`, `branch` below |

> **Quick recall** Class = blueprint, object = instance made by `new`; reference on stack, object on heap. Instance variable = field, memory at object creation; local variable = inside a method, memory at call, no default value.

### 2.2 Array of objects

> **Definition:** An **array of objects** is an array whose every element is a reference to an object of the same class. `Book[] shelf = new Book[3];` creates 3 references (all `null`); each object must then be created separately with `new`.

**Fig 2.4 · Array of objects: each cell stores a reference that points to a separate object**

Diagram labels: objects on the heap | Java, 450 | DBMS, 380 | C++, 300 | shelf | [0] | [1] | [2] | array of references

Draw it: a row of 3 joined cells at the bottom, 3 object boxes on top, one arrow from each cell to its box.

> **Common mistake:** thinking `new Book[3]` creates three books. It creates three empty (`null`) slots only.

> **Quick recall** Array of objects = array of references; create array first, then each object with `new`.

### 2.3 Objects as function arguments and returning objects

> **Definition:** When an object is passed to a method, Java passes a **copy of the reference** (Java is always **pass-by-value**). The method can change the object's fields through that copy, but reassigning the parameter to a new object does not affect the caller's variable.

**Fig 2.5 · x and b are two references to one object; reassigning b (dashed) leaves x unchanged**

Diagram labels: x (main) | b (method) | Box size=15 | new Box: 999 | change visible | not seen by main

Draw it: boxes x and b on the left, one object box on the right with two arrows into it, a dashed arrow from b to a dashed new box.

| Inside the method | Effect on caller | Reason |
|---|---|---|
| `b.size = b.size + 10;` | Visible (5 became 15) | Same object is changed |
| `b = new Box();` | Not visible (still 15) | Only the copy of the reference changed |
| `return r;` | Caller receives a new object (30) | Reference is copied back |

> **Common mistake:** saying "Java passes objects by reference". Exact textbook line: Java passes **object references by value**.

> **Quick recall** Copy of reference goes in: field change visible, reassignment invisible; methods can return object references.

### 2.4 Scope resolution operator (and how Java does it)

> **Definition:** In C++, the **scope resolution operator** `::` is used to access a global variable hidden by a local one, define member functions outside the class, and reach static members. **Java has no `::` scope resolution operator**; it resolves such names using `this.member`, `ClassName.staticMember` and `super.member`.

**Fig 2.6 · Three ways Java resolves a name instead of the C++:: operator**

Diagram labels: this.value | ClassName.count | static member that belongs to the class | super.value | member of the parent class that the child has hidden

Draw it: three side-by-side boxes titled this., ClassName., super. with one line under each.

| Purpose | C++ | Java |
|---|---|---|
| Global variable hidden by local | `::x` | No globals; use `this.x` for a field |
| Define member function outside class | `void A::show() {...}` | Not allowed; body always inside class |
| Access static member | `A::count` | `A.count` |
| Access base-class member | `Base::show()` | `super.show()` |
| Namespace / package | `std::cout` | `java.util.Scanner` (dot) |

> **Common mistake:** writing `ClassName::member` in Java. It is a compile error; use a dot.

> **Quick recall** No:: for scope in Java; use this. (own field), ClassName. (static), super. (parent). Java 8:: = method reference.

### 2.5 Static data members, static methods and static block

> **Definition:** A **static data member** (class variable) is declared with `static` and has **only one copy shared by all objects** of the class; it is created when the class is loaded. A **static method** belongs to the class and can be called without an object, and a **static block** runs once when the class is loaded.

**Fig 2.7 · Each object has its own name, but all share the single static count**

Diagram labels: v1: name=Aman | v2: name=Riya | v3: name=Kabir | static count = 3 | one shared copy, stored with the class

Draw it: three object boxes on top, one shaded box below labelled static count, three arrows down into it.

**Fig 2.8 · Three predefined static fields of the System class, all reached as ClassName.member**

Diagram labels: System.in | standard input stream (keyboard) | System.out | standard output stream (monitor) | System.err | standard error stream (monitor)

Draw it: three side-by-side boxes labelled System.in, System.out, System.err with one line under each.

> **Common mistake:** thinking `System.out` is a method call by itself. `out` is a static **field** (of type `PrintStream`); `.println(...)` is the method being called ON that field. `p1 == p2` is `true` because both read the SAME shared static field, not two separate copies.

| Instance variable | Static variable |
|---|---|
| One copy per object | One copy per class |
| Created when object is created | Created when class is loaded |
| Accessed by `obj.var` | Accessed by `ClassName.var` |
| Example: student name | Example: total students |

> **Mnemonic V-M-B**: static can be applied to Variables, Methods and Blocks (and also nested classes).

> **Common mistake:** using an instance field inside `main` directly. A static method has no `this`, so create an object first.

> **Quick recall** static = belongs to class, one shared copy; static block runs once at class loading; static method has no this. System.in/out/err are static fields of System — proof you already use static members daily.

### 2.6 Methods and method overloading

> **Definition:** A **method** is a named block of statements, grouped together to perform one task, declared inside a class. **Method overloading** is having two or more methods in the same class with the **same name** but a **different parameter list** (number, type or order of parameters).

**Fig 2.9 · Anatomy of a method declaration**

Diagram labels: modifiers | public, static... | return type | void or a type | name(parameters) | { body }

Draw it: four boxes in a row — modifiers, return type, name(parameters), body — joined by arrows.

**Fig 2.10 · Instance method vs class (static) method: who you call it through**

Diagram labels: Instance method | Called through an object: | obj.method() |. Can read/change instance variables directly. | Class (static) method | Called through the class: | ClassName.method() |. No instance variables without an object.

Draw it: two side-by-side boxes, left "Instance method: obj.method()", right "Class method: ClassName.method()".

| Method with a return type | void method |
|---|---|
| Ends with `return value;` | No `return value;` needed (a bare `return;` is allowed to exit early) |
| Call site can use the result: `int m = maxFunction(a, b);` | Call site just calls it: `grade(marks);` |
| Example below: `maxFunction` | Example below: `grade` |

> **Common mistake:** the notebook calls `MaxFunction(a, b)` but defines `maxFunction` — Java is case-sensitive, so the two names are different methods and `javac` reports "cannot find symbol: method MaxFunction(int,int)". The notebook's method body also mixes two different variable names, `man` and `max`, assigning one and returning the other, which separately fails as "cannot find symbol: variable max". Fixed above: the call matches `maxFunction` exactly, and only `max` is used throughout.

**Fig 2.11 · Two ways to overload sum(): change the type of the parameters, or change how many there are**

Diagram labels: sum() overloaded | By changing TYPE | sum(int,int) | sum(float,float) | By changing COUNT | sum(int,int,int)

Draw it: root "sum() overloaded", two branches "By changing TYPE" and "By changing COUNT", two leaves under each.

> **Mnemonic** overload by **T-C**: Type of arguments, Count of arguments (name and return type never decide it).

> **Quick recall** Method = modifiers + return type + name(parameters) + body; instance method needs an object, static method does not. Overloading = same name, different parameter list, matched by the compiler; different from overriding (2.10).

### 2.7 Constructors and their types

> **Definition:** A **constructor** is a special member of a class that has the **same name as the class**, has **no return type** (not even `void`), and is called automatically by `new` to initialise a newly created object.

**Fig 2.12 · Types of constructors in Java**

Diagram labels: Constructors | Default | (added by compiler) | No-arg | (written by us) | Parameterized | Copy | (user-written)

Draw it: root box Constructors with four boxes under it.

> **Textbook variation:** some books call the programmer-written no-arg constructor the "default constructor" too. Strictly, the default constructor is the one the compiler supplies.

**Fig 2.13 · Constructor chaining: calls go down to the parent, bodies finish from parent back to child**

Diagram labels: new Employee() | Employee() calls this(25000) | Employee(int) calls super() | Person() body runs | Employee(int) body runs | Employee() body runs | Object ready

Draw it: vertical flowchart of 7 boxes, ovals at start and end, shade the Person() box.

**Fig 2.14 · Constructor overloading: each call is matched to the constructor whose parameter list fits**

Diagram labels: Sum(...) overloaded | Sum(int, int) | new Sum(10, 11) | Sum(int, int, int) | new Sum(10, 20, 30)

Draw it: root box "Sum(...) overloaded", two boxes below it, one per constructor with its matching call written under it.

> **Common mistake:** forgetting that an unset field still compiles. In `Sum s1 = new Sum(10, 11)`, field `c` is never assigned by the 2-parameter constructor, so it keeps its default value `0` — that is why `10 + 11 + 0 = 21`, not an error.

| Constructor | Method |
|---|---|
| Name same as class | Any valid name |
| No return type | Must have a return type (or `void`) |
| Called automatically by `new` | Called explicitly by the programmer |
| Runs once per object | Can be called many times |
| Not inherited | Inherited by subclasses |
| Compiler gives a default one | Compiler gives none |

> **Mnemonic S-N-A** rules: Same name as class, No return type, Automatically called by new.

> **Quick recall** 4 types: default, no-arg, parameterized, copy; overload by parameters; chain with this() / super() as first line. An unassigned field in an overloaded constructor silently keeps its default value.

### 2.8 Inheritance, extends and super

> **Definition: Inheritance** is the mechanism by which one class (subclass / child) acquires the fields and methods of another class (superclass / parent) using the `extends` keyword. It represents an **IS-A** relationship and provides code reusability.

**Fig 2.15 · Dog extends Animal: Dog IS-A Animal (arrow points from child to parent)**

Diagram labels: Dog | subclass / child | extends (IS-A) | Animal | superclass / parent

Draw it: two boxes, arrow from child to parent, write "extends" on the arrow.

| Use | Syntax | Purpose |
|---|---|---|
| Parent's variable | `super.value` | When child has a field with the same name |
| Parent's method | `super.show()` | Call parent version of an overridden method |
| Parent's constructor | `super(args)` | Initialise parent part; first line of child constructor |

> **Mnemonic** super **V-M-C**: Variable, Method, Constructor.

**Fig 2.16 · What a child actually receives from the parent: everything except private members and constructors**

Diagram labels: Parent class | Child class | p.salary | above)

Draw it: two boxes side by side, Parent and Child, list what crosses over between them.

> **Common mistake:** thinking a private field is "inherited but hidden, reachable somehow". It is not reachable from the child class at all, not even indirectly, unless the parent itself exposes it through a public/protected method.

> **Quick recall** extends = inheritance = IS-A; super reaches parent's variable, method, constructor; Object is the root class.

### 2.9 Types of inheritance

> **Definition:** Based on how classes are connected, inheritance is of five types: **single, multilevel, hierarchical, multiple and hybrid**. With classes Java supports only the first three; multiple and hybrid inheritance are achieved through **interfaces**.

**Fig 2.17 · Single inheritance: one child, one parent**

Diagram labels: Animal | Dog

Draw it: two boxes one above the other, arrow up.

**Fig 2.18 · Multilevel inheritance: a chain, grandparent to parent to child**

Diagram labels: Vehicle | Car | ElectricCar

Draw it: three boxes in a column, arrows up between them.

**Fig 2.19 · Hierarchical inheritance: many children of one parent**

Diagram labels: Account | Savings | Current

Draw it: one box on top, two boxes below, both arrows up to the top box.

**Fig 2.20 · Multiple inheritance: one child, two parents (in Java only through interfaces)**

Diagram labels: Camera | MusicPlayer | Smartphone

Draw it: two boxes on top, one box below, dashed arrows up to both.

**Fig 2.21 · Hybrid inheritance: hierarchical on top plus multiple at the bottom**

Diagram labels: A | B (interface) | C (interface) | D (class)

Draw it: a diamond of four boxes A, B, C, D; top arrows solid, bottom arrows dashed.

**Fig 2.22 · Diamond problem: D gets two different show() methods and the call becomes ambiguous**

Diagram labels: A: show() | B: show() v1 | C: show() v2 | D: which show()?

Draw it: same diamond as Fig 2.21, write show() in each box and a question mark in D.

| Type | Shape | With classes? | Example |
|---|---|---|---|
| Single | A <- B | Yes | Dog extends Animal |
| Multilevel | A <- B <- C | Yes | ElectricCar <- Car <- Vehicle |
| Hierarchical | A <- B, A <- C | Yes | Savings, Current extend Account |
| Multiple | A, B <- C | No, via interfaces | Smartphone implements Camera, MusicPlayer |
| Hybrid | Mix of above | No, via interfaces | Fig 2.21 |

> **Mnemonic S-M-H** yes, **M-H** no: Single, Multilevel, Hierarchical are allowed; Multiple, Hybrid need interfaces.

> **Common mistake:** mixing up multilevel (a chain, one parent each) and multiple (one class, two parents).

> **Quick recall** 5 types; classes do single, multilevel, hierarchical; multiple and hybrid only via interfaces because of the diamond problem.

### 2.10 Access modifiers (member access rules)

> **Definition:** An **access modifier** fixes the accessibility (scope) of a class, field, method or constructor. Java has four: **private**, **default** (no keyword written), **protected** and **public**, from most to least restrictive.

**Fig 2.23 · Access modifiers, narrowest to widest: private inside default inside protected inside public**

Diagram labels: public: everywhere | protected: package + subclass elsewhere | default: same package only | private: same class only

Draw it: four nested rectangles, each ~35px bigger on every side; label each in the gap above the next one; shade the innermost.

| Modifier | Within class | Within package | Outside package, by subclass | Outside package |
|---|---|---|---|---|
| private | Y | N | N | N |
| default | Y | Y | N | N |
| protected | Y | Y | Y | N |
| public | Y | Y | Y | Y |

> **Mnemonic** widening scope **C-P-S-E**: Class only (private) → Package (default) → Subclass elsewhere too (protected) → Everyone (public).

> **Common mistake:** the notes write this line as `System.out.println(" obj.data);`; a stray quote before `obj` leaves the string unterminated, so javac stops at "unclosed string literal" and never even reaches the private-access lesson. Removing the extra quote (`System.out.println(obj.data);`, as above) gives the two real private-access errors that this example is actually meant to teach.

> **Common mistake:** the notes write the import as `import pack.*;` while the package actually declared is `pack1`; that typo alone gives "package pack does not exist". Fixing the package name is not enough to make it work: `Adef` is default-access, so it stays invisible outside `pack1` no matter how it is imported. The real, intended error is the "not public in pack1" message above.

> **Quick recall** private < default < protected < public, in scope; only default/public may sit on a top-level class; protected reaches another package only through a subclass.

### 2.11 The super keyword

> **Definition: super** is a reference to the immediate parent class. It is used to access a field of the parent that the child has hidden, to call a method of the parent that the child has overridden, and to invoke a constructor of the parent.

**Fig 2.24 · A Bike object actually keeps both copies of speed; plain "speed" resolves to the child's own, "super.speed" reaches down to the hidden parent copy**

Diagram labels: speed = 100 (own) | speed = 50 (parent) | speed | super.speed

Draw it: two boxes stacked (own speed on top, parent speed below), an arrow labelled "speed" into the top one and "super.speed" into the bottom one.

> **Mnemonic** super **V-M-C**: Variable, Method, Constructor.

| Call inside display() | Resolves to |
|---|---|
| `speed` | Bike's own field (100) — the compile-time type decides field access |
| `super.speed` | Vehicle's hidden field (50) |
| `message()` | Bike's overriding version (dynamic dispatch) |
| `super.message()` | Vehicle's original version, forced |

**Fig 2.25 · super() hands control to the parent constructor first; the child's own body finishes only after the parent's is done**

Diagram labels: new Car() | Car() calls super() | Vehicle() body runs → "Vehicle is created" | Car() body resumes → "Car is created" | Object ready

Draw it: a vertical flowchart of 5 boxes, ovals at start/end, shade the "Vehicle() body runs" box.

> **Common mistake:** forgetting that `super()` (or `this()`) must be the very first statement of a constructor. Even without writing it, the compiler silently inserts a no-argument `super()` as the first line, which is why the parent always finishes constructing before the child's own body runs.

> **Quick recall** super.field → parent's hidden field; super.method() → parent's overridden method; super(args) → parent's constructor, must be first line.

### 2.12 The final keyword

> **Definition: final** is a non-access modifier used to restrict the user. It can be applied to a **variable** (its value cannot be changed once initialised), a **method** (it cannot be overridden by a subclass) or a **class** (it cannot be extended/inherited by any class).

**Fig 2.26 · The three places final can appear and what each one locks**

Diagram labels: final variable | value fixed after initialisation — behaves like a constant | final method | body fixed — a subclass cannot override it | final class | class fixed — no subclass, cannot be extended

Draw it: three boxes in a row, shade all three, one line of text under each.

| Applied to | What it prevents | Still allowed |
|---|---|---|
| Variable | Re-assigning the value after it is initialised | Reading the value anywhere it is visible |
| Method | A subclass overriding it (same signature, own body) | A subclass inheriting it and calling it as-is |
| Class | Any other class extending it (`extends`) | Creating objects of it, calling its methods |

> **Mnemonic** final **V-M-C**: stops a Value from changing, a Method from being overridden, a Class from being extended.

> **Common mistake:** the notes declare the field `speedLimit` (capital L) but the re-assignment line reads `Speedlimit = 400;` (capital S, lowercase l) — a different, undeclared identifier. Java is case-sensitive, so javac never even reaches the final-variable rule; it stops one step earlier with "cannot find symbol: variable Speedlimit". Using the **same** spelling everywhere (as above) gives the error the example is actually meant to teach: "cannot assign a value to final variable speedLimit".

**Fig 2.27 · A final class blocks inheritance at compile time, before the program can even build**

Diagram labels: final class Bike | class Honda extends Bike | javac: cannot inherit from final Bike | Compile stops here

Draw it: a vertical flowchart of 4 boxes, ovals at start/end, shade the "cannot inherit" box.

> **Quick recall** final on a variable = constant (no re-assign); final on a method = no overriding; final on a class = no extending; in all three cases, normal use (read / call / instantiate) still works.

### 2.13 Containership (composition, HAS-A)

> **Definition: Containership** (composition / aggregation) is a relationship in which a class contains an object of another class as its data member. It represents a **HAS-A** relationship and reuses code by delegating work to the contained object.

**Fig 2.28 · Containership: an Engine object lives inside every Bike object**

Diagram labels: Bike | model | Engine engine | Bike HAS-A Engine

Draw it: one big box Bike, a smaller shaded box Engine inside it, write HAS-A below.

| Inheritance (IS-A) | Containership (HAS-A) |
|---|---|
| Child is a kind of parent | Class contains an object of another class |
| Keyword `extends` | Reference field + `new` |
| Dog IS-A Animal | Bike HAS-A Engine |
| Fixed at compile time, tight coupling | Part can be changed, loose coupling |
| Parent methods used directly | Methods used through the object (`engine.start()`) |

> **Quick recall** Containership = object inside object = HAS-A; inheritance = extends = IS-A.

### 2.14 Polymorphism: overloading and overriding

> **Definition: Polymorphism** is the ability of one method name (or reference) to take many forms. In Java it is of two kinds: **compile-time** polymorphism, achieved by method overloading, and **run-time** polymorphism, achieved by method overriding with dynamic method dispatch.

**Fig 2.29 · Types of polymorphism in Java**

Diagram labels: Polymorphism | Compile-time | (static binding) | Method overloading | Run-time | (dynamic binding) | Method overriding

Draw it: root Polymorphism, two children (compile-time, run-time), one leaf under each.

**Fig 2.30 · Dynamic method dispatch: the object type, not the reference type, decides which method runs**

Diagram labels: p.pay(200) | p is Payment type | run time | object is UpiPayment | UpiPayment.pay() runs

Draw it: three boxes in a row with arrows: call, actual object, method that runs.

> **Common mistake:** the notes add here, "when you write two or more classes in a single file, the file is named upon the class that contains the main method." The precise rule is about **public**, not about `main`: if one class in the file is `public`, the file must be named after THAT class, whether or not it has `main`; only when **no** class in the file is public can the file take any name at all (you then simply run whichever class has `main`). `Bike2.java` above is named after its public class `Bike2`, which also happens to hold `main` — that overlap is what makes the two rules look identical in a single example.

> **Common mistake:** the notes' rule here is "static or final method cannot be overridden." Add `private` to that same list. There is also a sharper point hiding inside this rule: if a subclass declares a `static` method with the exact signature of a `static` method in its parent, that is **method hiding**, not overriding — Java decides which one runs from the **reference type** at compile time, unlike genuine overriding, which is decided from the **object type** at run time. Proof below.

**Fig 2.31 · Overriding is resolved from the object; hiding is resolved from the reference**

Diagram labels: Overriding (instance methods) | Which body runs is decided by the OBJECT type, at run time | Hiding (static methods)

Draw it: two boxes side by side, left "Overriding: object decides", right "Hiding: reference decides".

| Method overloading | Method overriding |
|---|---|
| Same name, different parameters | Same name, same parameters |
| Usually in the same class | In parent and child classes |
| Compile-time polymorphism | Run-time polymorphism |
| Static (early) binding | Dynamic (late) binding |
| Return type may differ | Return type same or covariant |
| Inheritance not needed | Inheritance required |
| static / private / final methods can be overloaded | static / private / final methods cannot be overridden |

> **Mnemonic** overLOADing = LOAD more parameters (different list); overRIDing = RIDE over parent's method (same signature).

> **Common mistake:** with `Payment p = new UpiPayment();` you can only call methods that exist in `Payment`; the child version runs, but child-only methods are not visible through `p`.

> **Quick recall** Overloading = compile time, different parameters; overriding = run time, same signature, parent reference picks child method; a matching `static` method in the child HIDES the parent's (reference decides), it never overrides it.

### 2.15 Static binding and dynamic binding

> **Definition: Binding** is the process of connecting a method call to its actual body (method definition). **Static binding** (early binding) happens at compile time and is used for overloaded methods; **dynamic binding** (late binding) happens at run time and is used for overridden methods.

**Fig 2.32 · Two types of binding in Java**

Diagram labels: Binding | Static binding | (early) | Compile time | method overloading | Dynamic binding | (late) | Run time | method overriding

Draw it: root Binding, two children (static, dynamic), one leaf under each naming when it happens.

**Fig 2.33 · Dynamic binding: the JVM looks at the object behind the reference before choosing eat()**

Diagram labels: a.eat() | a is Animal type | run time | object is Dog | Dog.eat() runs

Draw it: three boxes in a row with arrows: the call, the actual object, the method that runs.

| Basis | Static binding | Dynamic binding |
|---|---|---|
| Also called | Early binding | Late binding |
| Resolved by | Compiler | JVM |
| Resolved when | Compile time | Run time |
| Used for | Overloaded methods (and `static`/`private`/`final` methods) | Overridden (instance) methods |
| Decided from | Reference type / arguments in the call | Actual object type |
| Matching polymorphism | Compile-time polymorphism | Run-time polymorphism |

> **Mnemonic S-C-C** vs **D-R-R**: Static binding = Compiler, Compile time; Dynamic binding = Run time, Real (actual) object.

> **Common mistake:** thinking "static binding" only means "binding of `static` methods." A `static` method call IS always statically bound, but so is every overloaded call and every `private`/`final` method call — static binding is about **when** the decision is made (compile time), not only about the `static` keyword.

> **Quick recall** Binding = connecting a call to its body. Static/early = compiler, compile time, overloading. Dynamic/late = JVM, run time, overriding — the object behind the reference decides.

### 2.16 Abstract class and abstract methods

> **Definition:** An **abstract class** is a class declared with the `abstract` keyword that cannot be instantiated and may contain abstract methods. An **abstract method** is a method declared without a body (`abstract double area();`) that every concrete subclass must override.

**Fig 2.34 · Abstract class declares area(); each subclass supplies the body**

Diagram labels: abstract Figure | abstract area() | Rect | area() = l * b | Round | area() = 3.14 * r * r

Draw it: shaded root box with "abstract", two child boxes each with its own formula.

**Fig 2.35 · Animal fixes eat(String) for every subclass but leaves sound() for each one to define**

Diagram labels: abstract Animal | abstract sound() | eat(String food) — concrete | Lion | sound() = "Roar!"

Draw it: shaded root box "abstract Animal" listing both methods, one child box Lion.

> **Quick recall** abstract class: no objects, may mix abstract (bodyless) + normal methods, fields, constructors, even main(); child must override every abstract method to become instantiable; abstraction is the general idea, abstract class is one Java tool for it.

### 2.17 Interface and multiple inheritance

> **Definition:** An **interface** is a reference type declared with the `interface` keyword that contains abstract methods (and constants) specifying what a class must do. A class uses `implements` to accept the contract and must provide bodies for all its abstract methods. A class can implement **many interfaces**, which is how Java achieves multiple inheritance.

**Fig 2.36 · Which keyword joins which kind of type**

Diagram labels: class to class | extends |, only one | class to interface | implements |, many allowed | interface to interface

Draw it: three boxes side by side, write the pair on top and the keyword below.

**Fig 2.37 · One interface extending two interfaces at once: Amphibious inherits fly() and swim(), and adds walk() of its own**

Diagram labels: Amphibious | extends Flyable, Swimmable | Flyable | fly() | Swimmable | swim()

Draw it: shaded root box Amphibious, two child boxes Flyable and Swimmable joined below it.

| Abstract class | Interface |
|---|---|
| Keyword `abstract class` | Keyword `interface` |
| Abstract and concrete methods | Abstract methods (plus default/static since Java 8) |
| Any kind of variables | Only `public static final` constants |
| Can have constructors | No constructors |
| Child uses `extends`; only one | Class uses `implements`; many |
| Members can be private, protected, etc. | Methods are public by default |
| Partial abstraction | Full abstraction (before Java 8) |
| Use for closely related classes (IS-A) | Use for a capability many classes share (can-do) |

> **Common mistake:** writing `void click()` without `public` in the implementing class. It reduces access from public, so it does not compile.

> **Quick recall** interface = contract of public abstract methods + public static final constants (must be initialised); class implements many, so multiple inheritance is possible; an interface itself can extend more than one interface.

### 2.18 Packages

> **Definition:** A **package** is a named group of related classes, interfaces and sub-packages that provides a namespace (avoids name clashes), access protection and easy reuse. Packages are of two types: **built-in** (Java API) and **user-defined**.

**Fig 2.38 · Types of packages**

Diagram labels: Packages | Built-in | java.lang | java.util | java.io | User-defined | mypack | college.exam

Draw it: root Packages, two children Built-in and User-defined, 2-3 names under each.

| Built-in package | Contains (examples) |
|---|---|
| `java.lang` | String, Math, System, Object (imported automatically) |
| `java.util` | Scanner, ArrayList, Arrays |
| `java.io` | File, InputStreamReader, IOException |
| `java.awt` | GUI classes such as Button, Frame |
| `java.net` | URL, Socket (networking) |
| `java.sql` | Connection, ResultSet (database) |

**Fig 2.39 · java is the main package; lang, util, awt are its sub-packages; each sub-package has its own classes**

Diagram labels: java | lang | System | String | util | ArrayList | Map | awt | Button

Draw it: root java, three children lang/util/awt, 1-2 class names under each.

**Fig 2.40 · Folder layout after javac -d. Greet.java: the class file goes into a folder named after the package**

Diagram labels: project/ | Greet.java | mypack/ | Greet.class | UsePack.java

Draw it: root project/, three children, and Greet.class under mypack/.

**Fig 2.41 · Steps to create and use a package**

Diagram labels: Greet.java | package mypack; | javac -d. | mypack/Greet.class | import | UsePack runs

Draw it: three boxes in a row, label the arrows "javac -d." and "import".

**Fig 2.42 · The three ways to reach a class in another package**

Diagram labels: 1. Fully qualified name | No import; write pack.A every time you use it | 2. Import one class | import pack.A; | then just write A | 3. Import all with * | import pack.*; | — every class, but not sub-packages

Draw it: three boxes in a row, numbered 1-2-3, one line of syntax under each.

| Way | Syntax | Imports |
|---|---|---|
| 1. Fully qualified name | `pack.A obj = new pack.A();` | No import statement needed at all |
| 2. Single-type import | `import pack.A;` | Only that one class |
| 3. On-demand (wildcard) import | `import pack.*;` | All public classes of the package (not its sub-packages) |

**Fig 2.43 · pack.subpack is a folder subpack sitting inside folder pack**

Diagram labels: pack/ | subpack/ | Simple.class

Draw it: root pack/, one child subpack/, one leaf Simple.class.

**Fig 2.44 · CLASSPATH tells java where to look when the class file is not in the current folder**

Diagram labels: D:\Madhu | S.java | C:\classes | pack\S.class | classpath | java runs from D:\Madhu; class file lives in C:\classes

Draw it: two boxes left and right, dashed arrow between them labelled "classpath".

> **Common mistake:** "In Java there can be only one public class in a package" is WRONG. The real rule is **one public class per SOURCE FILE**, and that file must be named after it. A package can hold as many public classes as you like — just keep each one in its own file, all saved under the same package name.

**Fig 2.45 · Two public classes in one package: same package name, two separate files**

Diagram labels: package madhu | Alpha | Alpha.java | public class | Beta | Beta.java

Draw it: one big outer box "package madhu", two boxes inside it side by side, Alpha and Beta.

| Accessed from | private | default | protected | public |
|---|---|---|---|---|
| Same class | Yes | Yes | Yes | Yes |
| Same package, subclass | No | Yes | Yes | Yes |
| Same package, non-subclass | No | Yes | Yes | Yes |
| Other package, subclass | No | No | Yes | Yes |
| Other package, non-subclass | No | No | No | Yes |

> **Mnemonic** Yes-count down the columns is **1-3-4-5**: private 1 row, default 3, protected 4, public all 5.

> **Common mistake:** thinking `import java.*;` imports everything. The `*` never includes sub-packages, so `java.util.Scanner` still needs `import java.util.*;` or `import java.util.Scanner;`.

> **Quick recall** package = folder of classes (+ sub-packages); `package` first line, `javac -d directory`, run a package member with `java pkg.Class`. Import: fully-qualified name (none needed), single-class, or `*` (never sub-packages). Subpackage = dot-separated nested folder. CLASSPATH points java/javac at a class file living elsewhere. One public class per FILE, not per package — a package can hold many, each in its own file.

### 2.19 Sessional questions: ready answers

Four questions written the way you would write them in the answer sheet: definition, diagram, points, table, program, output. (seedha answer sheet wala format)

#### Q1. Difference between method overloading and method overriding, with a suitable example

> **Method overloading:** Defining **two or more methods with the same name but different parameter lists** (number, type or order of parameters) in the same class. The call is decided at **compile time**, so it is compile-time (static) polymorphism.

> **Method overriding:** A **child class redefines a method of its parent class with the same name, same parameters and same return type**. The method that runs is decided at **run time** by the actual object, so it is run-time (dynamic) polymorphism.

**Fig 2.46 · Overloading lives inside one class; overriding needs a parent and a child with the same method signature**

Diagram labels: Overloading (same class) | class Shape | area(int side) | area(int l, int b) | same name, different parameters | Overriding (parent and child) | void draw() | class Circle extends Shape | void draw() (new body) | same signature

Draw it: left, one big box with two method boxes of the same name; right, a parent box and a child box with the same method, arrow from child up to parent.

| Basis | Method overloading | Method overriding |
|---|---|---|
| Definition | Same name, different parameters | Same name, same parameters, in child class |
| Where | Within the same class (or inherited) | Needs inheritance (parent and child) |
| Parameters | Must differ (number, type or order) | Must be exactly the same |
| Return type | Can be different; return type alone cannot overload | Same (or a subclass type, covariant) |
| Polymorphism | Compile-time (static) | Run-time (dynamic) |
| Binding | Early (static) binding | Late (dynamic) binding |
| Decided by | Arguments in the call | Actual object type |
| Access modifier | Any | Cannot be more restrictive than the parent |
| static / private / final | Can be overloaded | Cannot be overridden |
| Purpose | Same action on different inputs | Child gives its own version of parent's action |
| @Override | Not used | Recommended annotation |

**Program showing both:**

```java
class Shape {
    // overloading: same name, different parameters (same class)
    int area(int side) { return side * side; }
    int area(int length, int breadth) { return length * breadth; }

    void draw() { System.out.println("Drawing a shape"); }
}

class Circle extends Shape {
    // overriding: same name AND same parameters (child class)
    @Override
    void draw() { System.out.println("Drawing a circle"); }
}

public class OverloadOverride {
    public static void main(String[] args) {
        Shape s = new Shape();
        System.out.println("Square area = " + s.area(4));      // area(int)
        System.out.println("Rectangle area = " + s.area(4, 6)); // area(int,int)

        Shape ref = new Circle();   // parent reference, child object
        ref.draw();                 // child's draw() runs at run time
    }
}
```

Output:
```
Square area = 16
Rectangle area = 24
Drawing a circle
```

- `s.area(4)` and `s.area(4, 6)` call different methods because the **arguments** differ: overloading.
- `ref` is a `Shape` reference, but the object is a `Circle`, so `Circle`'s `draw()` runs: overriding (dynamic method dispatch).

> **Mnemonic "LOAD in one class, RIDE up to the parent"**: over**load** = same class, different parameters; over**ride** = child over parent, same parameters.

#### Q2. Explain abstract class and interface in Java

> **Abstract class:** A class declared with the **abstract** keyword that **cannot be instantiated**. It can have abstract methods (no body) and concrete methods (with body), variables and constructors. A subclass must override all abstract methods or itself be abstract.

> **Interface:** A reference type declared with the **interface** keyword that defines a **contract**: methods are public and abstract by default and variables are public static final (constants). A class uses **implements** to provide the bodies. One class can implement many interfaces, which is how Java achieves **multiple inheritance**.

**Fig 2.47 · One class can extend one abstract class and implement any number of interfaces**

Diagram labels: abstract class Account | double balance; | Account(double b) {... } | abstract double interest(); | void show() {... } | interface Printable | void print(); | (public abstract by default) | constants only | extends (only one class) | class Savings extends Account | implements (many interfaces) | class Savings implements Printable

Draw it: two shaded boxes on top (abstract class, interface), two boxes below with the keywords extends and implements.

#### Rules of an abstract class

- Declared with **abstract**; an `abstract` method has no body and ends with `;`.
- Cannot create objects: `new Account()` is a compile error, but a reference `Account a` is allowed.
- Can have **constructors** (called through `super()`), instance variables, static and final methods.
- If a class has even one abstract method, the class must be abstract.
- Gives **partial abstraction** (0 to 100%).

#### Rules of an interface

- Methods are **public abstract** by default; variables are **public static final**.
- No constructors, cannot be instantiated.
- A class **implements** an interface and must give bodies to all its methods (declared `public`).
- An interface can **extend** other interfaces; a class can implement many interfaces.
- From Java 8, interfaces can also have **default** and **static** methods with bodies.

**Program using both:**

```java
interface Printable {                 // interface: only a contract
    void print();                     // public abstract by default
}

abstract class Account {              // abstract class: partial blueprint
    double balance;
    Account(double balance) { this.balance = balance; }
    abstract double interest();       // no body
    void show() { System.out.println("Balance = " + balance); }
}

class Savings extends Account implements Printable {
    Savings(double balance) { super(balance); }
    double interest() { return balance * 0.04; }
    public void print() { System.out.println("Interest = " + interest()); }
}

public class AbstractInterface {
    public static void main(String[] args) {
        Savings s = new Savings(10000);
        s.show();
        s.print();
    }
}
```

Output:
```
Balance = 10000.0
Interest = 400.0
```

| Basis | Abstract class | Interface |
|---|---|---|
| Keyword | abstract class | interface |
| Methods | Abstract and concrete | Abstract (plus default/static from Java 8) |
| Variables | Any kind (instance, static, final) | Only public static final constants |
| Constructor | Yes | No |
| Inheritance keyword | extends | implements |
| Multiple inheritance | No (extend only one class) | Yes (implement many) |
| Access of members | Any modifier | Public by default |
| Abstraction | Partial | Full (for abstract methods) |
| Use when | Related classes share code and state | Unrelated classes share a capability |

> **Mnemonic "Abstract = Half-built house, Interface = Rule book"**: a half-built house already has some walls (concrete methods, variables, constructor); a rule book only lists what must be done.

#### Q3 (a). Short note: Array of objects

> **Definition:** An **array of objects** is an array whose elements are **references to objects** of a class. The array stores references, not the objects themselves; each object must be created separately with `new`.

- **Syntax**: `ClassName[] arr = new ClassName[size];`
- **Step 1**: creating the array only creates `size` references, all **null**.
- **Step 2**: create each object: `arr[0] = new ClassName(...);`
- **Step 3**: access members through the index: `arr[i].member`.
- Diagram: see **Fig 2.4** (array cells holding arrows to separate objects).
- Use: storing records of many students, employees or products and processing them in a loop.

```java
class Student {
    String name;
    int marks;
    Student(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }
}

public class StudentArray {
    public static void main(String[] args) {
        Student[] list = new Student[3];       // step 1: array of 3 references (all null)
        list[0] = new Student("Aman", 78);      // step 2: create each object
        list[1] = new Student("Riya", 91);
        list[2] = new Student("Kabir", 65);

        for (int i = 0; i < list.length; i++) { // step 3: use them
            System.out.println(list[i].name + ": " + list[i].marks);
        }
    }
}
```

Output:
```
Aman: 78
Riya: 91
Kabir: 65
```

> **Common mistake:** using `list[0].name` before `list[0] = new Student(...)` throws **NullPointerException**, because the cell still holds null.

#### Q3 (b). Short note: Class and objects

> **Class:** A **user-defined blueprint** (template) that describes the **data members** (state) and **methods** (behaviour) common to all its objects. A class takes no memory for data until objects are created.

> **Object:** A **real instance of a class** created at run time with `new`. It has its own copy of the data members and occupies memory on the heap.

- **Syntax of a class**: `class ClassName { data members; methods; }`
- **Creating an object**, three steps in `Car c1 = new Car();`: **declaration** (`Car c1`), **instantiation** (`new` allocates memory), **initialization** (the constructor `Car()` runs).
- Members are accessed with the **dot operator**: `c1.brand`, `c1.display()`.
- Every object has **state** (values of variables), **behaviour** (methods) and **identity** (its own memory reference).
- Diagram: see **Fig 2.1** (one class, many objects) and **Fig 2.2** (reference on stack, object on heap).

```java
class Car {
    String brand;          // data member (state)
    int speed;

    void accelerate(int by) {   // method (behaviour)
        speed = speed + by;
    }

    void display() {
        System.out.println(brand + " is running at " + speed + " km/h");
    }
}

public class CarDemo {
    public static void main(String[] args) {
        Car c1 = new Car();   // object 1
        c1.brand = "Tata Nexon";
        c1.accelerate(40);

        Car c2 = new Car();   // object 2, same class, own data
        c2.brand = "Maruti Swift";
        c2.accelerate(60);

        c1.display();
        c2.display();
    }
}
```

Output:
```
Tata Nexon is running at 40 km/h
Maruti Swift is running at 60 km/h
```

| Basis | Class | Object |
|---|---|---|
| Meaning | Blueprint / template | Instance of the class |
| Nature | Logical entity | Physical (real) entity |
| Memory | No memory for data when declared | Gets memory on the heap when created |
| Created with | class keyword | new keyword |
| How many | Declared once | Any number from one class |
| Example | Car | c1 (Tata Nexon), c2 (Maruti Swift) |

> **Mnemonic "Class = cookie cutter, Object = cookie"**. Object has **S-B-I**: State, Behaviour, Identity.

#### Q4. Short note: Packages (also in the syllabus)

> **Definition:** A **package** is a group of related classes and interfaces stored together in one folder, declared with the **package** keyword. It works like a folder in a computer.

- **Types**: **built-in** (`java.lang`, `java.util`, `java.io`) and **user-defined**. Diagram: **Fig 2.38**.
- **Advantages**: avoids name conflicts, groups related classes, provides access protection, makes code reusable and easy to find.
- **package statement** must be the **first statement** of the file.
- **Compile** with `javac -d. Calculator.java`; `-d.` creates the folder `mypack` (see **Fig 2.40**).
- **Import**: `import mypack.Calculator;` (one class), `import mypack.*;` (all public classes), or the fully qualified name `mypack.Calculator`.
- `java.lang` is imported automatically.
- Access protection across packages: only **public** members are visible to other packages; **protected** is visible to subclasses in other packages; default (no modifier) stays inside its own package.

**File 1** `mypack/Calculator.java`:

```java
package mypack;

public class Calculator {
    public int add(int a, int b) {
        return a + b;
    }
}
```

**File 2** `UsePackage.java` (in the folder that contains `mypack`):

```java
import mypack.Calculator;

public class UsePackage {
    public static void main(String[] args) {
        Calculator c = new Calculator();
        System.out.println("Sum = " + c.add(10, 20));
    }
}
```

**Commands:** `javac -d. mypack/Calculator.java` → `javac UsePackage.java` → `java UsePackage`

Output:
```
Sum = 30
```

> **Quick recall** Overloading = same class, different parameters, compile time; overriding = child class, same signature, run time. Abstract class = abstract keyword, no objects, can have constructor and concrete methods; interface = implements, constants + abstract methods, gives multiple inheritance. Array of objects stores references (null until new). Class = blueprint, object = instance (state, behaviour, identity). Package = folder of classes, package line first, javac -d., import.

### 2.20 Short answers (1.5 marks)

- **Q1. Define class and object.**: A class is a user-defined blueprint containing fields and methods. An object is an instance of a class created with `new`, having its own state and memory on the heap.

- **Q2. What is an array of objects?**: An array whose elements are references to objects of one class, e.g. `Book[] b = new Book[3];`. Each object must be created separately with `new`, otherwise the element is `null`.

- **Q3. How are objects passed to methods in Java?**: By value of the reference: the method gets a copy of the reference. Changes to the object's fields are visible to the caller; reassigning the parameter is not.

- **Q4. Does Java have a scope resolution operator?**: No. Java has no `::` for scope; it uses `this.` for fields, `ClassName.` for static members and `super.` for parent members. Java 8 `::` is a method reference only.

- **Q5. What is a static data member? What is a static block?**: A static data member is declared `static` and has one copy shared by all objects, accessed as `ClassName.var`. A static block `static { }` runs once when the class is loaded, to initialise static data.

- **Q6. Define constructor. List its types.**: A special member with the class's name and no return type, called automatically by `new` to initialise an object. Types: default, no-arg, parameterized, copy.

- **Q7. What is a copy constructor?**: A constructor that takes an object of the same class and copies its field values into the new object, e.g. `Point(Point p)`. Java does not supply one automatically.

- **Q8. Differentiate this() and super().**: `this()` calls another constructor of the same class; `super()` calls the parent class constructor. Both must be the first statement, so only one can be used in a constructor.

- **Q9. Define inheritance. Which keyword is used?**: Inheritance lets a subclass acquire the fields and methods of a superclass (IS-A relationship), giving code reuse. Keyword: `extends`.

- **Q10. Why does Java not support multiple inheritance with classes?**: To avoid the diamond problem: if two parents have the same method, the child's call becomes ambiguous. Multiple inheritance is achieved through interfaces.

- **Q11. What is containership?**: A HAS-A relationship where a class holds an object of another class as a member, e.g. Bike HAS-A Engine, and delegates work to it.

- **Q12. Differentiate overloading and overriding.**: Overloading: same name, different parameters, same class, compile-time. Overriding: same signature in child class, needs inheritance, run-time (dynamic dispatch).

- **Q13. What is dynamic method dispatch?**: The mechanism by which a call to an overridden method through a parent-class reference is resolved at run time according to the actual object type.

- **Q14. What is an abstract class?**: A class declared `abstract` that cannot be instantiated; it can have abstract (bodyless) methods, concrete methods and constructors. Subclasses must override the abstract methods.

- **Q15. Define interface.**: A reference type with public abstract methods and public static final constants; a class uses `implements` to provide the bodies and may implement several interfaces.

- **Q16. What is a package? Name two built-in packages.**: A named group of related classes and interfaces giving a namespace and access control. Examples: `java.lang`, `java.util`.

### 2.21 Long-answer frames (15 marks)

#### Q1. What is a constructor? Explain its types, constructor overloading and chaining with programs.

1. Definition of constructor; rules (same name, no return type, called by `new`).
2. Draw Fig 2.12 (types of constructors).
3. Default constructor (compiler-supplied, default values) and no-arg constructor; note the textbook variation.
4. Parameterized constructor and copy constructor with the `Point` program and output.
5. Constructor overloading: same name, different parameter lists.
6. Chaining with `this()` and `super()`; draw Fig 2.13 and give the `ChainDemo` output order.
7. Table: constructor vs method.
8. Conclusion: constructors guarantee every object starts in a valid state.

#### Q2. Define inheritance. Explain the types of inheritance supported in Java with diagrams and examples.

1. Definition, `extends`, IS-A, reusability; draw Fig 2.9.
2. Single inheritance: Fig 2.17 + `Dog extends Animal` program.
3. Multilevel: Fig 2.18 + `ElectricCar` program.
4. Hierarchical: Fig 2.19 + `Account` program.
5. Multiple and hybrid: Fig 2.20, Fig 2.21; not with classes.
6. Diamond problem with Fig 2.22; solution through interfaces.
7. Uses of `super` (variable, method, constructor) in a table.
8. Summary table of the five types; conclusion on why Java keeps single class inheritance.

#### Q3. What is polymorphism? Differentiate compile-time and run-time polymorphism with programs.

1. Definition (one name, many forms); draw Fig 2.17.
2. Method overloading: rules (number/type/order of parameters, return type alone not enough).
3. `Calculator` overloading program with output.
4. Method overriding: rules (same signature, covariant return, no weaker access, final/static/private cannot be overridden).
5. Dynamic method dispatch: parent reference, child object; draw Fig 2.30; `Payment` program with output.
6. Table: overloading vs overriding (binding, class, inheritance, return type).
7. Conclusion: run-time polymorphism lets new child classes plug in without changing calling code.

#### Q4. Explain abstract class and interface. How is multiple inheritance achieved in Java?

1. Abstract class and abstract method definitions; rules; draw Fig 2.19.
2. `Figure` / `Rect` / `Round` program with output.
3. Interface definition: public abstract methods, public static final variables, `implements`, default methods (Java 8).
4. Draw Fig 2.36 (extends / implements keyword map).
5. Multiple inheritance via interfaces: Fig 2.20 + `Smartphone` program with output.
6. Why classes cannot do it (diamond problem, Fig 2.22).
7. Table: abstract class vs interface; conclusion.

#### Q5. What is a package? Explain how to create, compile and import a user-defined package, and access protection.

1. Definition, advantages; built-in vs user-defined with Fig 2.38 and built-in package table.
2. Creating: `package` as first statement, naming = folder; `public` class.
3. Folder layout Fig 2.40; `Greet.java` code.
4. Compile with `javac -d.`; draw Fig 2.23.
5. Importing: single-type, `*`, fully qualified name (table); `UsePack.java` code.
6. Access protection table (private, default, protected, public across 5 locations).
7. Conclusion: packages organise large programs and control visibility.

#### Q6. Explain static members, objects as arguments and containership with suitable programs.

1. Static variable definition; shared copy Fig 2.7; instance vs static table.
2. Static method and static block rules; object counter program with output.
3. Objects as function arguments: pass-by-value of the reference, Fig 2.5, `PassObject` program (field change visible, reassignment not), returning an object.
4. Containership: definition, HAS-A, Fig 2.28, `Bike`/`Engine` program.
5. Table: IS-A vs HAS-A.
6. Note on scope: Java has no `::`; `this.`, `ClassName.`, `super.` (Fig 2.6).
7. Conclusion.

## Unit III Exceptions and Multithreading

Exception handling (try, catch, finally, throw, throws, multiple catch, exception classes, user-defined exceptions) and multithreading (processes and threads, thread life cycle, creating threads, priority, synchronization and the producer-consumer problem).

### 3.1 Exceptions and exception handling

> **Definition:** An **exception** is an abnormal condition that arises during program execution and breaks the normal flow of instructions. **Exception handling** is the mechanism that detects such a condition, transfers control to code written for it, and lets the program recover or stop cleanly.

**Fig 3.1 · Throwable splits into Error and Exception; RuntimeException is one kind of Exception**

Diagram labels: Throwable | root of all errors and exceptions | Error | serious JVM or system problems | OutOfMemoryError | StackOverflowError | Exception | problems the program can handle | RuntimeException | unchecked | IOException | checked | InterruptedException

Draw it: one box on top (Throwable), two boxes under it (Error, Exception), then the leaves under each.

**Fig 3.2 · What happens to an exception when the program has no handler**

Diagram labels: Program running | Statement throws an exception | No matching catch block found | JVM default handler prints the exception and stack trace | Program stops

Draw it: vertical flowchart of five boxes, ovals at the start and the end, shade the default-handler box.

|  | Error | Exception |
|---|---|---|
| Cause | Serious JVM or system condition | Condition in the program or its environment |
| Typical examples | OutOfMemoryError, StackOverflowError | ArithmeticException, IOException |
| Can the program recover? | Usually no | Often yes, where the code can respond |
| Should the program catch it? | Not normally | Yes, where it can help |

**Fig 3.3 · The five exception keywords and what each one does**

Diagram labels: try | Block of code that may throw an exception. | catch | finally | throw | Raises one exception object, in the body of a method. | throws

Draw it: five boxes in a grid, keyword as the bold title, one line of text under it.

|  | Checked exception | Unchecked exception |
|---|---|---|
| Parent class | Exception (but not RuntimeException) | RuntimeException and its subclasses (Error and its subclasses are unchecked too) |
| Checked by the compiler? | Yes: must be caught, or declared with `throws` | No: the program compiles without a handler |
| Examples | IOException, FileNotFoundException, ClassNotFoundException, InterruptedException | ArithmeticException, NullPointerException, ArrayIndexOutOfBoundsException, NumberFormatException |
| Usual cause | Outside conditions: files, networks, sleeping threads | A programming slip or bad data |

> **Mnemonic T-C-F-T-T**: Try, Catch, Finally, Throw, Throws. Throw and throws differ by one letter: throw is a statement in the body, throws is in the method header.

> **Common mistake:** calling a missing semicolon an exception. It is a compile-time error. Also, a catch block handles its own type and its subclasses only: `catch (IOException e)` does not catch an ArithmeticException.

> **Quick recall** Exception = run-time problem the program can handle. Error = serious JVM problem, not normally handled. Five keywords: try, catch, finally, throw, throws. No handler: the default handler prints the stack trace and the program stops.

### 3.2 try, catch and finally

> **Definition:** A **try** block holds the statements that may throw an exception. A **catch** block names one exception type and holds the code that runs when that type is thrown inside the try block. A **finally** block holds code that runs after the try and catch blocks, whether or not an exception occurred.

**Fig 3.4 · Control flow of try, catch and finally: the finally block runs on both paths**

Diagram labels: try block | Exception? | yes | catch block | no | finally block | next statement

Draw it: try box at top, a diamond "Exception?", yes to the right into catch, no straight down; catch joins finally; then next statement.

| Block | When it runs | Required? |
|---|---|---|
| try | Always entered first | Yes |
| catch | Only when a matching exception is thrown | Yes, unless a finally block is given |
| finally | Always, after try and catch, exception or not | Optional |

> **Common mistake:** expecting the statement after the faulty line, inside the same try block, to run. In TryCatchDemo the line `System.out.println("c = " + c)` is skipped, because control jumped to the catch block.

> **Quick recall** try holds the risky code; catch runs for its own type only; finally always runs; after the whole statement the program continues.

### 3.3 Multiple catch blocks and nested try

> **Definition:** A try block can be followed by **several catch blocks**, one for each exception type; the first catch whose type matches the thrown exception runs. A **nested try** is a try statement placed inside another try block.

**Fig 3.5 · How Java picks one catch block; if the type does not match, the next catch is checked, and an exception with no match moves up to the caller**

Diagram labels: Exception thrown inside the try block | Type matches? | That catch block runs | Remaining catch blocks are skipped | Program continues after the try statement

Draw it: vertical flowchart, oval at the top, a diamond for the type test, highlight the box where the catch runs, oval at the bottom.

**Fig 3.6 · Nested try: the innermost matching catch gets the exception first**

Diagram labels: Outer try block | catch (ArrayIndexOutOfBoundsException e) | Inner try block | catch (ArithmeticException e) | Statement that fails

Draw it: three stacked rows, the outer try as the top row, the inner try inside it, the failing statement at the bottom.

|  | Multiple catch | Multi-catch | Nested try |
|---|---|---|---|
| Syntax | Several catch blocks after one try | One catch with `A \| B e` | A try statement inside a try block |
| Use | Different handling for each type | Same handling for several types | Separate error zones with their own handlers |
| Rule | Subclass before superclass | Types not related by subclassing | Inner catch gets the exception first |

> **Mnemonic Narrow first, Exception last**: put the most specific type at the top of the catch list and Exception at the bottom.

> **Common mistake:** putting `catch (Exception e)` first. Every later catch becomes unreachable, and javac stops with "has already been caught".

> **Quick recall** Several catch blocks: first match wins, subclass before superclass. Multi-catch: `A | B e`, unrelated types only. Nested try: inner catch first, unmatched exception goes to the outer try.

### 3.4 throw, throws and throwing objects

> **Definition: throw** is a statement that creates an exception object and hands it to the JVM, so that normal flow stops and the nearest matching catch takes over. **throws** is a clause in a method header that declares the checked exceptions the method may pass on to its caller.

**Fig 3.7 · An exception travels up the chain of method calls until a matching catch is found**

Diagram labels: Method B | throw new IOException(...) | not caught | Method A | no catch, so it passes up | main | catch block runs

Draw it: three boxes in a row, labelled arrows between them, shade the last box (main) where the catch sits.

**Fig 3.8 · Rethrow: the object is caught, logged and sent up to the next handler**

Diagram labels: level2(0) raises ArithmeticException | catch block in level2 logs the message | throw e; rethrows the same object | level2 ends; the call in main is abandoned | catch block in main handles it

Draw it: vertical flowchart of five boxes, ovals at start and end, shade the throw e box.

|  | throw | throws |
|---|---|---|
| Where it appears | Inside a method body | In the method header |
| What it does | Creates and raises one exception object now | Declares which checked exceptions may come out |
| Followed by | An object: `throw new X(...)` | Class names: `throws X, Y` |
| Effect | Current code stops; control jumps to a handler | The caller must catch the exception or declare it |
| Needed for | Any exception the program raises itself | Checked exceptions that the method does not handle |

> **Mnemonic throw = do it, throws = declare it**: throw raises the exception now, throws warns the caller in the header.

> **Common mistake:** writing `throws new Exception("x");`. It is a compile error (illegal start of expression). The keyword is throw, and the header is where throws goes.

> **Quick recall** throw creates and raises one exception object inside a method. throws in the header declares checked exceptions. A catch block can rethrow with `throw e;`.

### 3.5 Exception classes

> **Definition:** An **exception class** is a class that describes one kind of exceptional condition. Every exception class extends Throwable, directly or through Exception or Error, so it inherits the methods `getMessage()`, `toString()` and `printStackTrace()`.

**Fig 3.9 · Common exception classes grouped by checked and unchecked**

Diagram labels: Exception | Unchecked | RuntimeException and subclasses | ArithmeticException | ArrayIndexOutOf | BoundsException | NullPointerException | NumberFormatException | Checked | compiler forces a handler | IOException | ClassNotFoundException | InterruptedException

Draw it: root box Exception, two branch boxes (Unchecked, Checked), four leaves under Unchecked and three under Checked.

| Class | Package | Checked? | Cause | Small example |
|---|---|---|---|---|
| ArithmeticException | java.lang | No | Integer divided by zero | `int x = 10 / 0;` gives `/ by zero` |
| ArrayIndexOutOfBoundsException | java.lang | No | Index below 0 or not less than the length | Array of length 3, then `a[5]` |
| NullPointerException | java.lang | No | Method called on a null reference | `String s = null; s.length();` |
| NumberFormatException | java.lang | No | Text that is not a number | `Integer.parseInt("12a")` |
| NegativeArraySizeException | java.lang | No | Array created with a negative size | `new int[-3]` |
| IOException | java.io | Yes | Input or output operation failed | Reading from a damaged file |
| FileNotFoundException | java.io | Yes | File missing or cannot be opened (subclass of IOException) | `new FileReader("x.txt")` when x.txt does not exist |
| ClassNotFoundException | java.lang | Yes | Class named at run time cannot be found | `Class.forName("Abc")` |
| InterruptedException | java.lang | Yes | A thread is interrupted while sleeping or waiting | `Thread.sleep(1000)` interrupted |

| Method | Returns | Use |
|---|---|---|
| `getMessage()` | The detail message as a String (null if none was given) | The reason, for the user |
| `toString()` | Class name with the package, a colon, then the message | One-line summary |
| `printStackTrace()` | Nothing; prints the exception and the call trace to System.err | Finding where the error came from |

> **Mnemonic M-T-P**: getMessage gives the Message, toString gives the Type plus the message, printStackTrace prints the Path of calls.

> **Common mistake:** saying that getMessage() returns the class name. It returns only the detail message. The class name comes from toString(), and that is why its output starts with `java.lang.`

> **Quick recall** Built-in exception classes: unchecked (RuntimeException family) and checked (IOException family, ClassNotFoundException, InterruptedException). Methods: getMessage, toString, printStackTrace.

### 3.6 User-defined exceptions

> **Definition:** A **user-defined exception** is a class written by the programmer to describe an error that is specific to the program's rules. It extends `Exception` (a checked exception) or `RuntimeException` (an unchecked exception).

**Fig 3.10 · The four steps of a user-defined exception, from the class to the handler**

Diagram labels: Write class InvalidAgeException extends Exception | Constructor takes a message and calls super(message) | Rule check does throw new InvalidAgeException(...) | Caller uses try and catch, or throws in its header | Handler prints e.getMessage()

Draw it: vertical flowchart of five boxes, ovals at the start and end, shade the throw box.

**Fig 3.11 · A custom exception travels from the rule check to the catch block exactly like a built-in one**

Diagram labels: checkAge(15) | throw new InvalidAgeException | throws in header | main | call inside try | matched by type | catch block | prints getMessage()

Draw it: three boxes in a row with two labelled arrows, shade the catch box.

|  | extends Exception | extends RuntimeException |
|---|---|---|
| Compiler forces catch or throws | Yes | No |
| throws needed in the method header | Yes | No |
| Typical use | Rule violations the caller should handle, such as age or balance | Programming errors that correct code should never raise |

> **Mnemonic E-S-T-C**: Extend the class, call Super(message), Throw it in the rule check, Catch it by type.

> **Common mistake:** forgetting `super(msg)`. The exception still works, but `getMessage()` returns null. Another mistake: a checked custom exception thrown without `throws` in the header. javac then reports "unreported exception...; must be caught or declared to be thrown".

> **Quick recall** Extend Exception (checked) or RuntimeException (unchecked). Constructor calls super(msg). Raise with throw new. Catch by type, or declare with throws.

### 3.7 Process, thread and multithreading

> **Definition:** A **process** is a program in execution, with its own memory and resources. A **thread** is a light-weight unit of execution inside a process. **Multithreading** is running two or more threads of one program so that they make progress at the same time, sharing the memory of that process.

**Fig 3.12 · A process holds several threads; each thread has its own stack, all threads share the process memory**

Diagram labels: Process (one running program) | Thread 1 | own stack | own program counter | Thread 2 | Thread 3 | Shared by all threads | code, data, heap, open files

Draw it: one large box for the process, three small boxes inside it for the threads, one wide box at the bottom for the shared part.

**Fig 3.13 · The two kinds of multitasking: the unit being switched is a whole program or a thread**

Diagram labels: Multitasking | Process-based | Thread-based

Draw it: one root box Multitasking, two child boxes Process-based and Thread-based, one example line under each child.

| Basis | Process | Thread |
|---|---|---|
| What it is | A program in execution | A path of execution inside a process |
| Memory | Its own memory space | Shares the memory of its process |
| Cost to create and switch | High | Low |
| Communication | Needs inter-process mechanisms (pipes, sockets, files) | Direct, through shared variables |
| Risk | Processes are separated from each other | Threads can corrupt shared data unless synchronized |

> **Common mistake:** Threads run concurrently, not always in parallel. On a single core, the operating system switches between threads very quickly, so only one thread runs at any instant. Real parallel running needs more than one core.

> **Quick recall** Process = own memory, one program running. Thread = path of work inside a process, shares its memory. Multithreading = several threads of one program. Program code starts in the main thread; the JVM also runs background system threads.

### 3.8 Life cycle of a thread

> **Definition:** The **life cycle of a thread** is the sequence of states a thread passes through from its creation to its termination. The textbook states are **newborn, runnable, running, blocked and dead**.

**Fig 3.14 · Life cycle of a thread: start, CPU, blocked and dead states with the events that move a thread between them**

Diagram labels: NEWBORN | new Thread() | RUNNABLE | ready queue | RUNNING | on the CPU | DEAD | terminated | BLOCKED | waiting for event | start() | CPU given | time slice over, yield() | sleep(), wait(), I/O | run() ends | sleep time over / | notify, I/O done

Draw it: four boxes in a row (NEWBORN, RUNNABLE, RUNNING, DEAD), one box BLOCKED under RUNNING, arrows with labels as shown, a curved arrow from RUNNING back to RUNNABLE.

> **Mnemonic Never Run Right Before Dying**: New, Runnable, Running, Blocked, Dead, in that order.

| Textbook state | Thread.State in Java | When it happens |
|---|---|---|
| Newborn | `NEW` | After `new Thread()`, before `start()` |
| Runnable | `RUNNABLE` | After `start()`, waiting for the CPU |
| Running | `RUNNABLE` | Executing on the CPU; Java does not show running and runnable separately |
| Blocked, timed | `TIMED_WAITING` | `sleep(ms)`, `wait(ms)`, `join(ms)` |
| Blocked, untimed | `WAITING` | `wait()` or `join()` with no time limit |
| Blocked for a lock | `BLOCKED` | Trying to enter a `synchronized` section held by another thread |
| Dead | `TERMINATED` | `run()` has finished |

> **Common mistake:** calling `start()` twice on the same thread object throws `IllegalThreadStateException`. Create a new object for each new thread. Calling `run()` directly does not start a thread either (see 3.9).

> **Quick recall** New, runnable, running, blocked, dead. `start()` leaves newborn, `run()` ending leaves running for dead. Java names: NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED.

### 3.9 Creating threads: Thread class and Runnable interface

> **Definition:** A thread is created in one of two ways. Either the class **extends the Thread class** and overrides `run()`, or the class **implements the Runnable interface** and its object is passed to a `Thread` constructor. In both cases the thread starts only when `start()` is called.

**Fig 3.15 · The two ways to create a thread; both end with start()**

Diagram labels: Create a thread | Way 1: extend Thread | Way 2: implement Runnable

Draw it: one root box Create a thread, two child boxes Way 1 and Way 2, one code line under each child.

**Fig 3.16 · Way 2 in order: the task, the thread that carries it, and the call that starts the new thread**

Diagram labels: Runnable object (has run) | passed to | Thread object | start() | new thread runs run()

Draw it: three boxes left to right with labelled arrows: passed to, start().

**Fig 3.17 · start() creates a new thread; run() is only a normal method call**

Diagram labels: start() | Creates a new thread. The JVM then calls | run() | on that new thread. | An ordinary method call. It runs

Draw it: two cards side by side, titled start() and run(), two lines of text under each.

| Basis | extends Thread | implements Runnable |
|---|---|---|
| Superclass | Uses the only superclass slot | Free to extend another class |
| Task and thread | Task and thread are one object | Task is separate from the thread object |
| One task, many threads | Not possible: each object is one thread | Possible: pass the same object to several Thread objects |
| Simplicity | Shorter for very small programs | One more object to create, but a cleaner design |
| Preferred when | The class has no other superclass and is only a thread | The class needs another superclass, or the work is separate from the thread |

| Method | What it does |
|---|---|
| `start()` | Creates the new thread and makes it call `run()` |
| `run()` | Holds the code the thread executes; never call it to start a thread |
| `sleep(ms)` | Pauses the current thread for `ms` milliseconds; may throw InterruptedException |
| `join()` | The calling thread waits until the target thread is dead |
| `Thread.currentThread()` | Returns the Thread object of the code running now |
| `getName()`, `setName()` | Read or change the thread name |
| `isAlive()` | True after `start()` and until the thread dies |
| `setPriority()`, `getPriority()` | Set or read the priority (see 3.10) |
| `yield()` | Hint to give up the CPU to other runnable threads |
| `getState()` | Current state, see 3.8 |

> **Common mistake:** `t.run()` does not create a thread. It runs in the thread that made the call. Only `start()` creates a new thread.

> **Common mistake:** two `start()` calls without a `join()` give threads that run side by side. Their lines may come out in either order, so the output is not fixed. The programs here call `join()` to keep the order fixed.

> **Quick recall** Extend Thread and override run(), or implement Runnable and pass it to new Thread(). Only start() creates a new thread. Runnable is preferred: it keeps the work separate and leaves the class free to extend another class.

### 3.10 Thread priority

> **Definition: Thread priority** is an integer from 1 to 10 given to a thread. The thread scheduler uses it as a hint when it chooses which runnable thread gets the CPU next. Higher numbers mean higher priority.

**Fig 3.18 · Priority scale: 1 is the lowest, 10 the highest, 5 is the default for a new thread**

Diagram labels: MIN | NORM | MAX | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | default

Draw it: a horizontal line, ten small ticks numbered 1 to 10, the three named points MIN, NORM and MAX marked above it.

> **Mnemonic One, Five, Ten**: MIN = 1, NORM = 5, MAX = 10 (ek, paanch, das).

> **Common mistake:** a thread with priority 10 does not always run first, and two threads with the same priority do not take fixed turns. Priority is only a hint.

> **Quick recall** Priority 1 to 10, default 5 (NORM_PRIORITY). setPriority() sets, getPriority() reads, out of range gives IllegalArgumentException. Priority is a hint, not a guarantee.

### 3.11 Synchronization

> **Definition: Synchronization** is the control of access to shared data so that only one thread at a time executes a given block of code on an object. Each object has one **lock**, also called its **monitor**. A thread must hold that lock to enter a synchronized method or block.

**Fig 3.19 · Lost update: both threads read 5, so two increments leave the counter at 6**

Diagram labels: Thread A | Thread B | time | A reads counter = 5 | B reads counter = 5 | A writes counter = 6 | B writes counter = 6 | counter = 6, should be 7

Draw it: two columns headed Thread A and Thread B, four boxes in time order (reads, reads, writes, writes), one result box at the bottom.

**Fig 3.20 · Lock life cycle for one synchronized section, from entry to release**

Diagram labels: Thread reaches synchronized code | Gets the lock (monitor) of the object | Runs the code alone; other threads wait at the door | Lock released when the block or method ends | Next waiting thread gets the lock

Draw it: a vertical chain of five boxes, start and end boxes as ovals, the middle box highlighted.

| Basis | synchronized method | synchronized block |
|---|---|---|
| Syntax | `synchronized void m() {... }` | `synchronized (obj) {... }` |
| Lock object | The object itself (this) for an instance method | Any object named in the brackets |
| Locked code | The whole method body | Only the statements inside the braces |
| Use | Simple, when the whole method touches shared data | Keeps the lock short, or locks a chosen object |

> **Common mistake:** locking on different objects does not protect anything. If thread A locks one Tally object and thread B locks another, the two threads never wait for each other. Both must lock the same object.

> **Quick recall** Race condition = result depends on timing; count++ is read, add, write. Synchronized method locks the whole method, synchronized block locks chosen statements. Both use the object's lock (monitor), released on exit.

### 3.12 Producer-consumer problem

> **Definition:** The **producer-consumer problem** is the problem of coordinating a producer thread, which puts items into a shared buffer, and a consumer thread, which takes items out. The producer must wait when the buffer is full, the consumer must wait when it is empty, and each must wake the other when it changes the buffer.

**Fig 3.21 · Single-slot buffer between a producer and a consumer**

Diagram labels: Producer thread | put() waits while full | One shared slot | take() waits while empty | Consumer thread

Draw it: three boxes left to right, Producer, the shared slot in the middle, Consumer, with a labelled arrow on each side.

**Fig 3.22 · The producer and consumer steps, with wait() and notify() as the hand-over**

Diagram labels: Producer loop | 1. If the slot is full, call | wait() |. | 2. Store the item and set full to true. | 3. Call | notify() | to wake the consumer. | Consumer loop | 1. If the slot is empty, call | 2. Take the item and set full to false. | to wake the producer.

Draw it: two cards side by side, Producer loop and Consumer loop, three numbered steps on each card.

| Basis | wait() | sleep(ms) |
|---|---|---|
| Defined in | Object class | Thread class (static method) |
| Lock | Releases the lock on the object | Keeps any lock it holds |
| Must be called | Inside synchronized code | Anywhere |
| Thread wakes when | notify() or notifyAll() is called, or the time given to wait(ms) ends | The time ends, or another thread calls interrupt() |

> **Mnemonic Wait lets the lock go, sleep keeps it.**

> **Common mistake:** calling `wait()` or `notify()` outside a synchronized method or block throws `IllegalMonitorStateException`. The call must be made while the thread holds the object's lock.

> **Quick recall** Producer waits when full, consumer waits when empty. wait() releases the lock and sleeps, notify() wakes one waiter, notifyAll() wakes all. Use them only inside synchronized code, inside a while loop.

### 3.13 Short answers (1.5 marks)

- **1. What is an exception?**: An abnormal condition that arises during program execution and breaks the normal flow of instructions. Exception handling detects it with try and catch, so the program can recover or stop cleanly.

- **2. Differentiate between error and exception.**: An error is a serious JVM or system problem (OutOfMemoryError, StackOverflowError) and is not normally caught. An exception is a condition the program can handle (ArithmeticException, IOException). Both extend Throwable.

- **3. Explain different types of exceptions.**: Checked exceptions are forced by the compiler to be caught or declared (IOException, ClassNotFoundException, InterruptedException). Unchecked exceptions are the RuntimeException family (ArithmeticException, NullPointerException, ArrayIndexOutOfBoundsException, NumberFormatException). Java also has built-in and user-defined exceptions.

- **4. What is the default exception handler?**: The handler built into the JVM. When no catch matches, it prints the exception name, the message and the stack trace, then ends the program.

- **5. What is the role of finally?**: finally holds code that runs after try and catch, whether or not an exception occurred, for example closing a file. Only System.exit() or a JVM crash stops it from running.

- **6. Name the five keywords of exception handling.**: try, catch, finally, throw and throws.

- **7. Differentiate between throw and throws.**: throw creates and raises one exception object inside a method body. throws is written in a method header and declares the checked exceptions the method may pass to its caller.

- **8. What is the rule for multiple catch blocks?**: The catch blocks are checked from top to bottom and the first matching one runs. A subclass must come before its superclass, so catch (Exception e) goes last. The wrong order is a compile error, "has already been caught".

- **9. What is multi-catch?**: One catch block for two or more unrelated exception types, written catch (A | B e) from Java 7. The alternatives cannot be related by subclassing, and the parameter is implicitly final.

- **10. What is a nested try?**: A try statement placed inside another try block. The inner catch blocks get the exception first. If none matches, the exception moves to the outer try's catch blocks.

- **11. What do getMessage(), toString() and printStackTrace() do?**: getMessage() returns the detail message. toString() returns the class name with its package, a colon and the message. printStackTrace() prints the exception and the call trace to System.err.

- **12. Name three unchecked exceptions and their causes.**: ArithmeticException (integer divided by zero), ArrayIndexOutOfBoundsException (index below 0 or not less than the length), NumberFormatException (Integer.parseInt on text that is not a number).

- **13. How do you create a user-defined exception?**: Extend Exception (checked) or RuntimeException (unchecked). Write a constructor that calls super(message). Raise it with throw new, and catch it by type or declare it with throws.

- **14. Why use exception handling?**: It stops the program from ending abruptly, gives a clear message, closes resources in finally, and lets the program continue with the next statement.

- **15. Differentiate a process and a thread.**: A process is a program in execution with its own memory space. A thread is a path of execution inside a process and shares that process's memory. Creating and switching threads costs less than doing the same for processes.

- **16. What is multithreading?**: Running two or more threads of one program so that they make progress at the same time, sharing the memory of the process. Java supports it through the Thread class and the Runnable interface.

- **17. Which thread runs the main() method?**: The main thread, named main. The JVM creates it for every Java program, and Thread.currentThread() returns it when called from main().

- **18. Name the states in the life cycle of a thread.**: Newborn, runnable, running, blocked and dead. A thread moves from newborn to runnable by start(), and from running to dead when run() ends.

- **19. Give the Java names of the thread states.**: NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING and TERMINATED, the constants of the enum Thread.State. Running and runnable both show as RUNNABLE.

- **20. What does start() do, and how does it differ from run()?**: start() creates a new thread and makes it call run(). run() is an ordinary method call that executes in the thread that calls it. Calling run() directly creates no new thread.

- **21. Differentiate extends Thread from implements Runnable. Which one is advantageous?**: extends Thread uses up the one superclass slot and makes the class the thread itself. implements Runnable leaves the class free to extend another class and keeps the work separate from the thread. Runnable is generally the better choice.

- **22. What are the range and the default of thread priority?**: Range 1 to 10. MIN_PRIORITY is 1, NORM_PRIORITY is 5 (the default for a new thread created in main) and MAX_PRIORITY is 10. setPriority() sets the value and getPriority() reads it. Priority is only a hint to the scheduler, not a guarantee of execution order.

- **23. What is a race condition?**: A situation where the result depends on the timing of threads that use shared data. For example, two threads doing count++ at the same time can both read the same old value, so one increment is lost.

- **24. Differentiate a synchronized method from a synchronized block.**: A synchronized method locks its whole body on the object. A synchronized block locks only the statements in its braces, on the object named in the brackets.

- **25. What is a monitor or lock in Java?**: Each object has one lock, also called its monitor. A thread must hold the lock to enter synchronized code on that object. The lock is released when the method or block ends, even if an exception leaves it.

- **26. Differentiate wait() from sleep().**: wait() is a method of Object. It releases the lock and must be called inside synchronized code. sleep() is a static method of Thread. It keeps any lock it holds and does not need synchronized code.

- **27. Differentiate notify() from notifyAll().**: notify() wakes one thread waiting on the object. notifyAll() wakes all of them. Both must be called inside synchronized code.

- **28. What happens if start() is called twice on the same thread object?**: Java throws IllegalThreadStateException. A dead thread cannot be started again, so a new Thread object is needed for each new thread.

### 3.14 Long-answer frames (15 marks)

#### Q1. Explain exception handling in detail and also explain five keywords used in exception handling. Write a program using all these keywords.

1. Definition: an exception is an abnormal run-time condition that breaks the normal flow; exception handling detects it, transfers control to a handler, and lets the program recover or stop cleanly.
2. Exceptions occur at run time. Error (JVM problem) and Exception (program-level problem) both extend Throwable.
3. Draw Fig 3.2 (no handler: the JVM default handler prints the stack trace and the program stops).
4. Draw Fig 3.3 (five boxes): try, catch, finally, throw, throws, one line each.
5. try holds the code that may fail. catch names one exception type; the catch parameter gives access to getMessage().
6. finally holds cleanup code and runs whether or not an exception occurred.
7. throw creates and raises one exception object inside a method body; throws in the method header declares checked exceptions that the caller must catch or declare.
8. Program: class FiveKeywordsDemo. withdraw(amount) declares throws Exception and throws it when amount is more than 1000. main has try, catch and finally. Output for withdraw(500) and withdraw(5000): Withdrawn 500, Caught: Limit exceeded, Finally runs.
9. Checked vs unchecked table (Section 3.1): checked exceptions are forced by the compiler; unchecked ones are the RuntimeException family.
10. Conclusion: handling keeps the program running; finally runs whether or not an exception occurs (only System.exit or a JVM crash skips it), so cleanup goes there.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (definition, types, flow, the try and catch blocks), (b) = points 6-10 (finally, throw and throws, the program, conclusion).

#### Q2. What is an exception? Write a program having single try and multiple catch blocks.

1. Definition: an exception is an abnormal condition during program execution, such as a division by zero or an index beyond the end of an array.
2. try holds the risky statements. When an exception is thrown, the rest of the try block is skipped and control goes to the matching catch.
3. Draw Fig 3.4 (control flow: try, then the exception test, catch on yes, finally, next statement).
4. Several catch blocks, one per type. The first matching catch runs; the others are skipped.
5. Order rule: subclass before superclass. ArithmeticException and ArrayIndexOutOfBoundsException come before Exception.
6. A wrong order is a compile error: "exception ArithmeticException has already been caught".
7. Draw Fig 3.5 (flowchart: exception thrown, type test, matching catch runs, program continues).
8. Program: class MultiCatchDemo, a loop over the array {40, 0, 25} with a try and three catch blocks (ArithmeticException, ArrayIndexOutOfBoundsException, Exception). Output: 100 / marks[0] = 2; Division by zero at index 1; 100 / marks[2] = 4; No element at index 3.
9. finally is optional here; add it when cleanup is needed.
10. Conclusion: each type gets its own handler, and the most general handler is placed last.
11. If asked as 7.5 + 7.5: (a) = points 1-6 (definition, try and catch, order rule, compile error), (b) = points 7-10 (flowchart, program, finally, conclusion).

#### Q3. What is Exception? List some of the most common types of exception that might occur in Java. Explain how to deal with exception by taking a suitable example.

1. Definition: an exception is an abnormal event during execution. It is dealt with by try and catch.
2. Common unchecked types (RuntimeException family): ArithmeticException, ArrayIndexOutOfBoundsException, NullPointerException, NumberFormatException, NegativeArraySizeException.
3. Common checked types: IOException, FileNotFoundException (a subclass of IOException), ClassNotFoundException, InterruptedException.
4. Draw Fig 3.9 (tree: Exception, with Unchecked and Checked branches and their leaves).
5. Dealing with an exception: put the risky code in try, name the type in catch, and use getMessage() to report the reason.
6. Example: class MultiCatchPipeDemo. Integer.parseInt("abc") raises NumberFormatException and 7 / 0 raises ArithmeticException; one catch (NumberFormatException | ArithmeticException e) handles both. Output: 25 / 5 = 5; Bad step 1: For input string: "abc"; Bad step 2: / by zero.
7. Methods of an exception object: getMessage() gives the reason, toString() gives class and reason, printStackTrace() gives the call trace (Section 3.5).
8. Custom exceptions for program rules: extend Exception, call super(message), raise with throw new (Section 3.6).
9. Conclusion: deal with each exception by its type, so the program reports the problem and carries on.
10. If asked as 7.5 + 7.5: (a) = points 1-4 (definition and the two lists of types with the figure), (b) = points 5-9 (how to deal with it, the example, the methods, custom exceptions).

#### Q4. Explain the use of throw and throws keywords with a suitable program. Explain how an exception travels up the method calls.

1. Definition: throw raises an exception object; throws declares, in a method header, the checked exceptions the method may pass on.
2. throw new X(message): the operand must be a Throwable object; control leaves the current method at that line.
3. throws X in the header: required for checked exceptions; the caller must catch them or declare them again.
4. Draw Fig 3.7 (chain: method B throws, method A has no catch, main catches).
5. Program: class ThrowsDemo. readFile(String name) throws IOException and throws new IOException("Disk not ready for marks.txt"); main catches it with catch (IOException e). Output: Reading marks.txt; Handled: Disk not ready for marks.txt.
6. Rethrow: a catch block can pass the same object up with throw e. Program RethrowDemo: level2(0) logs "level2 logs: / by zero" and rethrows; main prints "main handles: / by zero".
7. Table of throw vs throws (Section 3.4): where it appears, what it does, what follows it, its effect.
8. Draw Fig 3.8 (rethrow flow: caught, logged, rethrown, handled in main).
9. Common mistake: writing throws new Exception(...), which is a compile error; the keyword is throw.
10. If asked as 7.5 + 7.5: (a) = points 1-4 (definitions, rules, figure), (b) = points 5-9 (both programs, the table, the common mistake).

#### Q5. Explain user-defined exceptions with a suitable program.

1. Definition: a user-defined exception is a class written by the programmer for an error that is specific to the program's rules.
2. Reason: the built-in classes do not describe rules such as "age must be at least 18" or "withdrawal may not exceed the balance".
3. Steps: (1) extend Exception or RuntimeException; (2) constructor calls super(message); (3) raise with throw new; (4) catch by type or declare with throws.
4. Draw Fig 3.10 (flowchart of the four steps).
5. Program: class AgeCheckDemo. InvalidAgeException extends Exception. checkAge(int age) throws InvalidAgeException when age is below 18. Output: Age 20 accepted; Caught: Age 15 is below 18.
6. Second program: class BankDemo with InsufficientBalanceException. withdraw(4000) on a balance of 3000 throws it. Output: Withdrawn 2000, balance now 3000; Error: Requested 4000, balance 3000.
7. Checked vs unchecked custom exceptions (Section 3.6): extends Exception needs throws; extends RuntimeException does not.
8. Draw Fig 3.11 (chain: checkAge throws, the call in main is inside try, the catch block prints getMessage()).
9. Common mistake: forgetting super(msg), which makes getMessage() return null.
10. If asked as 7.5 + 7.5: (a) = points 1-4 (definition, reason, steps, figure), (b) = points 5-9 (both programs, the checked and unchecked difference, the figure, the common mistake).

#### Q6. What is meant by multithreading? Explain the life cycle of a thread. Write a program using multithreading.

1. Definition: multithreading is running two or more threads of one program at the same time, sharing the process memory.
2. Process and thread: a process is a program in execution with its own memory; a thread is a path of execution inside it. Threads share code, data, heap and open files, but each has its own stack and program counter.
3. Draw Fig 3.12 (process holding three threads, shared part at the bottom).
4. Life cycle: newborn (after new Thread()), runnable (after start(), waiting for the CPU), running (run() executes), blocked (sleep, wait, I/O, or waiting for a lock), dead (run() ends).
5. Draw Fig 3.14 (state diagram with the events on the arrows: start(), CPU given, time slice over, sleep(), wait(), run() ends).
6. Name the events in order: start() moves newborn to runnable; the scheduler gives the CPU; a time slice or yield() moves running back to runnable; sleep(), wait() or I/O moves running to blocked; the sleep ends or notify() arrives moves blocked back to runnable; run() ending moves running to dead.
7. Java names: NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED; state the mapping of running to RUNNABLE.
8. Program: a class extends Thread and overrides run(); main creates two objects, calls start() on each, and calls join() before printing the end line (ThreadClassDemo, 3.9).
9. Program output: the lines of each thread appear in the order shown in 3.9, because join() is called after each start().
10. Conclusion: multithreading gives responsive programs and better CPU use, and it needs synchronization when threads share data (3.11).
11. If asked as 7.5 + 7.5: (a) = points 1 to 6, (b) = points 7 to 10 with the program.

#### Q7. Explain the significance of multithreading and describe the different stages in the life cycle of a thread.

1. Significance: a program with threads stays responsive, because a slow job (such as a download or a file read) can run in a thread of its own while the rest of the program keeps working.
2. Significance, continued: threads are cheaper to create and switch than processes, they share memory so they can exchange data directly, and on a multi-core CPU they can run in parallel.
3. Risk to state: shared data can be corrupted, so threads must be synchronized (3.11).
4. Definition of the life cycle of a thread: the sequence of states from creation to termination.
5. Draw Fig 3.14 (the state diagram) and label each box with its name.
6. Stage 1, newborn: thread object created with new Thread(), start() not yet called.
7. Stage 2, runnable: start() called; the thread waits in the ready queue for the CPU.
8. Stage 3, running: the scheduler gives the CPU; run() executes; the time slice may end, returning the thread to runnable.
9. Stage 4, blocked: sleep(), wait(), an I/O request, or a wait for a lock; it leaves blocked when the time ends, notify() arrives, or the I/O is done.
10. Stage 5, dead: run() has returned or an exception ended it; start() cannot be called again.
11. Java view: the same stages as NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED (3.8 table).
12. If asked as 4 + 4: (a) = points 1 to 4 and the significance, (b) = points 5 to 11 with the figure.

#### Q8. What is a thread? Explain its life cycle.

1. Definition: a thread is a light-weight path of execution inside a process, and the unit that the scheduler gives the CPU to.
2. Main thread: every Java program starts with the thread main, and Thread.currentThread() returns it.
3. Life cycle definition: the states a thread goes through from creation to death.
4. Draw Fig 3.14 (state diagram, five boxes and the arrows between them).
5. Newborn: new Thread(...) creates the object; the thread is not yet running.
6. Runnable: start() makes it ready; it waits for the CPU.
7. Running: the thread executes run().
8. Blocked: sleep(ms), wait(), I/O, or a lock held by another thread; it returns to runnable when the event ends.
9. Dead: run() ended; the state is TERMINATED in Java.
10. Mnemonic: Never Run Right Before Dying, the five states in order.
11. Short example: sleep(500) puts the thread in TIMED_WAITING, and join() waits until it is TERMINATED (LifeCycleDemo, 3.8).
12. If asked as 5 + 5: (a) = definition, main thread and the first four states, (b) = blocked, dead, the figure and the example.

#### Q9. What is thread synchronization? Write a program to synchronize the threads acting on the same object, in which the synchronized block is executed by only one thread at a time.

1. Definition: synchronization is the control of access to shared data so that only one thread at a time runs the code that touches it, using the object's lock (monitor).
2. Problem: count++ is three steps (read, add, write); two threads can interleave them and lose an update.
3. Draw Fig 3.19 (two threads, four steps in time order, the result counter = 6 instead of 7).
4. Synchronized block syntax: synchronized (obj) { statements }. Only the statements in the braces are locked, on the object in the brackets.
5. The lock is released when the block ends, including after an exception.
6. Draw Fig 3.20 (the lock life cycle: enter, get the lock, run alone, release, next thread).
7. Program: a shared object (Tally), a thread class whose run() adds 1000 times inside synchronized (tally) { }, and main starts two threads, calls join() on both, and prints the total (SyncBlockDemo, 3.11).
8. Output: Total: 2000 on every run, because the two threads cannot be inside the block together.
9. Comparison: a synchronized method locks the whole method; the block locks only what is needed (3.11 table).
10. Note: both threads must lock the same object, or no waiting happens.
11. If asked as 3 + 4: (a) = definition, race condition and figure 3.19, (b) = the program and its output. The method version is SyncCounterDemo.

#### Q10. Explain the producer-consumer problem. Write a program in which the producer and consumer threads use wait() and notify() on a shared buffer.

1. Definition: a producer thread puts items into a shared buffer, a consumer thread takes them out; the producer must wait when the buffer is full and the consumer must wait when it is empty.
2. Draw Fig 3.21 (producer, shared slot, consumer, with put() and take() on the arrows).
3. Failure 1: the consumer reads an empty buffer. Failure 2: the producer overwrites an item not yet taken.
4. Solution: synchronized methods on the buffer, plus wait() and notify() as the hand-over between the two threads.
5. wait(): releases the lock and sleeps until notify() or notifyAll(); it must be inside synchronized code.
6. notify() wakes one waiting thread; notifyAll() wakes all, and is safer with several producers or consumers.
7. Draw Fig 3.22 (the producer loop and the consumer loop, three steps each).
8. Program: class SingleSlot with synchronized put() and take(), each with a while loop around wait(); the producer thread puts 1 to 5, main is the consumer (ProdConsDemo, 3.12).
9. Output: Produced 1, Consumed 1, Produced 2... Consumed 5, All 5 items done. The lines alternate because the slot holds one item at a time.
10. wait() against sleep(): wait releases the lock and needs synchronized code; sleep keeps the lock (3.12 table).
11. If asked as 5 + 5: (a) = definition, failures, wait and notify, figures 3.21 and 3.22, (b) = the program with its output.

## Unit IV I/O in Java

Java I/O: streams and stream classes, the predefined streams, reading from and writing to the console, reading and writing files, and object serialization.

### 4.1 I/O basics and streams

> **Definition: I/O** (input and output) is the transfer of data between a program and an external source or destination. A **stream** is a sequence of data that flows from a source to a destination in one direction. Java provides the classes for it in the **java.io** package.

**Fig 4.1 · Input stream carries data into the program; output stream carries data out of it**

Diagram labels: Source | keyboard, file, network | input stream | Java program | reads, processes, writes | output stream | Destination | screen, file, network

Draw it: three boxes in a row (Source, Java program, Destination) joined by two arrows. Write input stream on the left arrow and output stream on the right arrow.

**Fig 4.2 · Life of one stream, from the source to close()**

Diagram labels: Start | Source provides data | Java creates or uses a suitable stream | Data travels through the stream | Program reads or writes the data | close() releases the stream | End

Draw it: an oval Start, five boxes in a column, an oval End at the bottom. Arrows join them top to bottom.

| Term | Meaning |
|---|---|
| Source | Place the data comes from |
| Destination | Place the data is sent to |
| Buffer | Temporary memory that holds data while it moves |
| EOF | End of file: no more data to read (read() returns -1) |
| flush() | Forces buffered output to go to its destination now |
| close() | Releases the resources the stream holds |

**Fig 4.3 · A buffer collects small writes and sends them in one block**

Diagram labels: Program | write() calls | fills | Buffer | temporary memory | flush() or close() | Destination | file or screen

Draw it: three boxes in a row, Program, Buffer (the middle box, highlighted), Destination. Label the two arrows.

> **Mnemonic** Input = Read (data comes in), Output = Write (data goes out). The program is always the middle box.

> **Common mistake:** A stream is not a file. A file is one possible source or destination. The keyboard, the network and another program are sources too.

> **Quick recall** I/O moves data between a program and a source or destination. A stream carries it one way, through a buffer when needed, and must be closed. Input stream = in to the program, output stream = out of the program.

### 4.2 Types of streams and stream classes

> **Definition:** A **byte stream** handles data as 8-bit bytes and is used for binary data. A **character stream** handles data as 16-bit Unicode characters and is used for text. Byte streams are based on **InputStream** and **OutputStream**. Character streams are based on **Reader** and **Writer**.

**Fig 4.4 · Two families of streams, each with an input base class and an output base class**

Diagram labels: Java I/O streams | Byte streams | 8-bit, binary data | InputStream | OutputStream | Character streams | 16-bit, text data | Reader | Writer

Draw it: one box on top, two boxes below (Byte streams, Character streams), two leaf boxes under each.

| Basis | Byte streams | Character streams |
|---|---|---|
| Data unit | Byte (8 bits) | Character (16-bit Unicode) |
| Base classes | InputStream, OutputStream | Reader, Writer |
| Typical use | Images, audio, video, PDF, executables | Text documents |
| Encoding | No character decoding at the stream level | Character encoding and decoding |
| Examples | FileInputStream, FileOutputStream | FileReader, FileWriter |
| Buffered versions | BufferedInputStream, BufferedOutputStream | BufferedReader, BufferedWriter |

| Method | InputStream (bytes) | OutputStream (bytes) | Reader (chars) | Writer (chars) |
|---|---|---|---|---|
| read() | one byte, int, -1 at end | n/a | one char, int, -1 at end | n/a |
| read(byte[]) / read(char[]) | fills a byte array | n/a | fills a char array | n/a |
| write(int) | n/a | writes one byte | n/a | writes one char |
| write(byte[]) / write(char[]) / write(String) | n/a | writes a byte array | n/a | writes a char array or a String |
| skip(long n) | skips n bytes | n/a | skips n chars | n/a |
| available() | estimates readable bytes without blocking | n/a | n/a | n/a |
| ready() | n/a | n/a | checks whether reading can go on | n/a |
| append() | n/a | n/a | n/a | appends characters |
| flush() | n/a | sends buffered bytes out | n/a | sends buffered chars out |
| close() | closes | closes | closes | closes |

**Fig 4.5 · InputStream hierarchy**

Diagram labels: InputStream | FileInputStream | FilterInputStream | base of the filter classes | BufferedInputStream | DataInputStream | ByteArrayInputStream | ObjectInputStream | PipedInputStream | SequenceInputStream

Draw it: InputStream on top. Six children in one row. Under FilterInputStream (the second child) draw two boxes.

**Fig 4.6 · OutputStream hierarchy**

Diagram labels: OutputStream | FileOutputStream | FilterOutputStream | base of the filter classes | BufferedOutputStream | DataOutputStream | PrintStream | ByteArrayOutputStream | ObjectOutputStream | PipedOutputStream

Draw it: OutputStream on top, five children, and three boxes under FilterOutputStream.

**Fig 4.7 · Reader hierarchy**

Diagram labels: Reader | BufferedReader | readLine() | InputStreamReader | bytes to characters | FileReader | CharArrayReader | StringReader | PipedReader

Draw it: Reader on top, five children in a row, FileReader under InputStreamReader.

**Fig 4.8 · Writer hierarchy**

Diagram labels: Writer | BufferedWriter | OutputStreamWriter | characters to bytes | FileWriter | CharArrayWriter | StringWriter | PrintWriter | PipedWriter

Draw it: Writer on top, six children in a row, FileWriter under OutputStreamWriter.

> **Mnemonic** Names that end in `Stream` handle bytes. Names that end in `Reader` or `Writer` handle characters.

> **Common mistake:** The class notes draw DataInputStream under BufferedInputStream, and DataOutputStream under BufferedOutputStream. That is wrong. The Data and Buffered classes are sibling subclasses of FilterInputStream and FilterOutputStream (Fig 4.5 and Fig 4.6).

> **Common mistake:** read() returns an int, not a char. Cast it with (char) before printing it as a letter. Printing it without the cast shows the code, for example 65 for A.

> **Quick recall** Byte streams (InputStream, OutputStream) move 8-bit binary data. Character streams (Reader, Writer) move 16-bit text. Buffered classes add a buffer, Data classes handle primitive types, and InputStreamReader bridges bytes to characters.

### 4.3 The predefined streams

> **Definition:** The **predefined streams** are the three standard streams that the **System** class provides when a program starts: **System.in** (standard input), **System.out** (standard output) and **System.err** (standard error output).

**Fig 4.9 · The three predefined streams, all fields of the System class**

Diagram labels: System class | System.in | InputStream, keyboard | System.out | PrintStream, normal output | System.err | PrintStream, error output

Draw it: one box System class on top, three boxes below it, each with its stream name and type.

| Stream | Type | Default device | Used for | One-line example |
|---|---|---|---|---|
| System.in | InputStream | Keyboard | Reading input | `int c = System.in.read();` |
| System.out | PrintStream | Console (screen) | Normal output | `System.out.println("Hi");` |
| System.err | PrintStream | Console (error output) | Error and warning messages | `System.err.println("Error");` |

| Basis | System.out | System.err |
|---|---|---|
| Stream | Standard output | Standard error output |
| Used for | Normal output and information | Warnings and error messages |
| Object of | PrintStream | PrintStream |
| Redirection | Can be redirected | Can be redirected, on its own |

> **Mnemonic** I, O, E: In is the keyboard, Out is the screen, Error is the error output.

> **Common mistake:** System.in is an input stream, so it has read() methods that return bytes. It has no nextLine() or readLine(). Those come from the wrapper classes (BufferedReader, Scanner) built on top of it.

> **Quick recall** System.in (InputStream, keyboard), System.out (PrintStream, screen), System.err (PrintStream, error output). All three open automatically, and System is in java.lang.

### 4.4 Reading from and writing to the console

> **Definition: Console input** is reading data typed at the keyboard. The ways are **System.in.read()** (one byte), a **BufferedReader** around System.in (whole lines), a **Scanner** (typed tokens and lines, from java.util) and a **Console** (java.io, mainly for passwords). **Console output** uses System.out with print, println and printf.

**Fig 4.10 · Four ways to read keyboard input, each returns a different amount of data**

Diagram labels: Reading from the keyboard | System.in.read() | one byte | BufferedReader | readLine(), one line | Scanner | next, nextInt, nextLine | Console | readLine, readPassword

Draw it: one root box, four leaf boxes under it. Write the method and the amount it reads in each leaf.

**Fig 4.11 · Why the first nextLine() after nextInt() returns an empty string**

Diagram labels: User types 20, then Enter | nextInt() reads 20 and stops before the newline | The newline stays in the input | Extra nextLine() reads the empty rest of that line | Next nextLine() reads New Delhi | Done

Draw it: two ovals (start and end), four boxes in a column between them, the second box highlighted.

| Method | Reads | Returns |
|---|---|---|
| next() | one token (up to whitespace) | String |
| nextLine() | rest of the line, spaces included | String |
| nextInt() | one integer token | int |
| nextFloat() / nextDouble() | one decimal token | float / double |
| nextBoolean() / nextLong() | one boolean / long token | boolean / long |

> **Common mistake:** Without the extra nextLine() in the program above, the output is `age: 20, city: ` with an empty city. The newline after 20 was read as the city.

| Method | Package | Reads | Checked exception | Typical use |
|---|---|---|---|---|
| System.in.read() | java.io | one byte | IOException | single characters |
| BufferedReader.readLine() | java.io | one line | IOException | text lines, long input |
| Scanner | java.util | tokens and lines | none for Scanner(System.in); Scanner(File) throws FileNotFoundException | numbers and words |
| Console | java.io | one line or password | none | passwords, real terminal only |

> **Mnemonic** Byte, Line, Token, Password: System.in.read() gets a byte, BufferedReader gets a line, Scanner gets a token, Console gets a password.

| Basis | print() | println() | printf() |
|---|---|---|---|
| Purpose | Displays output | Displays output | Displays formatted output |
| Newline | Does not add a newline | Adds a newline | Newline only when %n is given |
| Use | Simple output on one line | Line-based output | Formatting values with specifiers |

| Specifier | Meaning | Example |
|---|---|---|
| %d | integer | %d with 20 gives 20 |
| %f | floating-point, 6 digits after the point by default | %.2f with 85.567 gives 85.57 |
| %s | String | %s with Rahul gives Rahul |
| %c | character | %c with 'A' gives A |
| %b | boolean | %b with true gives true |
| %x | hexadecimal integer | %x with 255 gives ff |
| %n | line separator for the platform | ends the line |

**Fig 4.12 · Anatomy of the format specifier %.2f**

Diagram labels: % | starts every specifier |.2 | precision: 2 digits after point | f | conversion: floating point

Draw it: three boxes in a row, labelled %,.2 and f, each with one line under it.

> **Common mistake:** printf("%d", 85.5) compiles but fails at run time with IllegalFormatConversionException (d!= java.lang.Double). Use %f or %.2f for a double, and %d only for an integer.

> **Quick recall** Keyboard: System.in.read() gives one byte, BufferedReader.readLine() one line, Scanner next and nextInt tokens (add nextLine() after nextInt()), Console a password. Output: print no newline, println newline, printf formatted with %n for a newline.

### 4.5 The File class

> **Definition:** The **File** class (package `java.io`) represents a file or a directory path. It gives information about that path and can create or delete the entry. It does not read or write the data inside the file; the stream classes do that.

**Fig 4.13 · A File object is a path; the file appears on disk only when createNewFile() or an output stream creates it**

Diagram labels: new File("notes.txt") | object in memory only | createNewFile() | notes.txt | file on disk

Draw it: three boxes in a row, the first labelled "object in memory only", an arrow labelled createNewFile(), then the box "notes.txt on disk".

**Fig 4.14 · The File methods grouped by what they do**

Diagram labels: Checks (true or false) | exists(), canRead(), canWrite(), isFile(), isDirectory() | Information | getName(), getPath(), getAbsolutePath(), length(), list() | Change the disk | createNewFile(), mkdir(), delete()

Draw it: three side-by-side boxes with the titles Checks, Information, Change the disk; list the method names under each.

| Method | Returns | What it tells or does |
|---|---|---|
| `exists()` | boolean | true if the file or directory exists |
| `canRead()` | boolean | true if the program may read it |
| `canWrite()` | boolean | true if the program may write to it |
| `isFile()` | boolean | true for a normal file |
| `isDirectory()` | boolean | true for a folder |
| `getName()` | String | Name only, e.g. `notes.txt` |
| `getPath()` | String | Path as it was given to the constructor |
| `getAbsolutePath()` | String | Full path from the root of the disk |
| `length()` | long | Size in bytes; 0 if the file is missing or empty |
| `createNewFile()` | boolean | Creates an empty file; false if it already exists |
| `mkdir()` | boolean | Creates one directory |
| `delete()` | boolean | Deletes a file or an empty directory |
| `list()` | String[] | Names inside a directory; null if it is not a directory |

> **Mnemonic Every Reader Writes Files Daily**: exists(), canRead(), canWrite(), isFile(), isDirectory(), the five yes/no checks in that order.

| File class | Stream classes (next topics) |
|---|---|
| Path, name, size, permissions, create or delete the entry | Move the data: read bytes or characters in and out |
| Works on the file as a whole | Works on the contents, one byte or character at a time |
| Does not need the file to be open | The file must be opened (a stream object is created) |

> **Common mistake:** thinking `new File("data.txt")` creates data.txt, or that `delete()` throws an error for a folder that is not empty. The object is only a path, and a failed delete returns false without an exception.

> **Quick recall** File = path plus file-system information (exists, length, list, delete). Creating the object creates nothing; createNewFile() makes an empty file; the data itself is read and written by streams.

### 4.6 Reading and writing files with byte streams

> **Definition:** A **byte stream** reads or writes data as 8-bit bytes. For files the classes are `FileInputStream` (input) and `FileOutputStream` (output). The data streams `DataInputStream` and `DataOutputStream` add typed reading and writing of `int`, `double`, `boolean` and `String`.

**Fig 4.15 · Writing with a byte stream: open, write the bytes, close**

Diagram labels: Start | Open FileOutputStream("name") | creates the file, or overwrites it | write(byte) or write(byte[]) | close() | Stop

Draw it: vertical flowchart, oval Start at the top, three boxes (Open, write, close), oval Stop at the bottom; shade the write box.

**Fig 4.16 · Reading loop: read() gives one byte per call; if the value is not -1, print it and read again; at -1 close the stream**

Diagram labels: Start | Open FileInputStream | ch = read() | ch == -1? | print (char) ch | close() | Stop | no | yes

Draw it: a column of Start, Open, read, a diamond for the -1 test, close and Stop; a box print (char) ch to the right of the diamond with a no arrow, and a loop arrow from it back up to the read box.

**Fig 4.17 · File copy: bytes flow from the source through a buffer array into the copy**

Diagram labels: source.txt | existing file | FileInputStream | read(buffer) | byte[1024] buffer | FileOutputStream | write(buffer, 0, n) | copy.txt | new file

Draw it: five boxes in a row, left to right, with arrows; mark the middle box as the buffer.

**Fig 4.18 · A data stream wraps a byte stream and turns typed values into bytes**

Diagram labels: Program data | int, double, boolean, String | DataOutputStream / DataInputStream | writeInt(), writeDouble(), writeBoolean(), writeUTF() | FileOutputStream / FileInputStream | raw bytes, one at a time or as an array | File on disk | binary bytes, not readable as plain text

Draw it: four stacked bars from top to bottom: Program data, DataOutputStream / DataInputStream, FileOutputStream / FileInputStream, File on disk.

| Method (output) | Bytes written | Matching read method |
|---|---|---|
| `writeInt()` | 4 | `readInt()` |
| `writeDouble()` | 8 | `readDouble()` |
| `writeBoolean()` | 1 | `readBoolean()` |
| `writeUTF()` | 2 (length) + number of bytes of the text | `readUTF()` |
| FileOutputStream `write(int)` | 1 (only the low 8 bits) | FileInputStream `read()` |

> **Mnemonic Four, Eight, One**: writeInt takes 4 bytes, writeDouble takes 8 bytes, writeBoolean takes 1 byte.

> **Common mistake:** writing `byte b = (byte) fin.read();`. A real byte value of 255 becomes -1 after the cast, so the loop stops early. Keep the result in an `int`, as the program does.

> **Common mistake:** reading data types in a different order from the writing order (for example readDouble before readInt). The values come out wrong, or an EOFException is thrown.

> **Quick recall** FileOutputStream.write sends bytes; FileInputStream.read returns 0 to 255 per call and -1 at end of file. DataOutputStream writes int (4), double (8), boolean (1), UTF (2 + length); read them back in the same order.

### 4.7 Reading and writing files with character streams

> **Definition:** A **character stream** reads or writes 16-bit Unicode characters. The abstract classes are `Reader` (input) and `Writer` (output), and they work in characters. The bytes of a file are turned into characters, and back, by the bridge classes `InputStreamReader` and `OutputStreamWriter`. `FileReader` and `FileWriter` use these bridge classes inside, with the platform's default encoding. The file classes are `FileReader` and `FileWriter`; `BufferedReader`, `BufferedWriter` and `PrintWriter` add buffering and extra methods.

**Fig 4.19 · Wrapping: the program talks to BufferedWriter, which passes text to FileWriter, which writes bytes to the disk**

Diagram labels: Program | write(String) | BufferedWriter | keeps text in a buffer | FileWriter | chars to bytes | student.txt | file on disk

Draw it: four boxes in a row, left to right, arrows between them; write the small labels under the boxes.

| Class | Direction | Main methods | Extra over the basic class |
|---|---|---|---|
| FileReader | input | `read()` one char at a time | None |
| FileWriter | output | `write(String)`, `write(int)` | Overwrite or append mode |
| BufferedReader | input | `readLine()`, `read()` | Buffer; reads whole lines |
| BufferedWriter | output | `write(String)`, `newLine()`, `flush()` | Buffer; platform newline |
| PrintWriter | output | `print()`, `println()`, `printf()` | Formatted output; no IOException |
| Scanner | input | `nextLine()`, `next()`, `nextInt()`, `hasNextLine()` | Splits text into tokens |

| Basis | Byte streams | Character streams |
|---|---|---|
| Data unit | Byte (8 bits) | Character (16-bit Unicode) |
| Main classes | InputStream, OutputStream | Reader, Writer |
| Main purpose | Binary data | Text data |
| Typical usage | Images, audio, PDFs | Text documents |
| Encoding | No automatic text decoding at the stream level | Characters converted to bytes and back (bridge classes such as InputStreamReader) |
| Read and write methods | read(), write() | read(), write() |
| Examples | FileInputStream, FileOutputStream | FileReader, FileWriter |
| Buffered versions | BufferedInputStream | BufferedReader, BufferedWriter |

**Fig 4.20 · Overwrite and append modes of FileWriter**

Diagram labels: Overwrite (default) | Append

Draw it: two boxes side by side; in the left one show a file with old text replaced, in the right one old text followed by new text.

**Fig 4.21 · try-with-resources: the resource named in the brackets is closed when the block ends**

Diagram labels: Start | Use the resource: write, newLine | Stop

Draw it: vertical flowchart, oval Start and Stop, three boxes between; shade the middle box.

**Fig 4.22 · Counting program: write the file, read it line by line, add up three totals**

Diagram labels: Start | Write sample.txt (3 lines), close it | readLine() until null | lines++; words += pieces; chars += length + 1 | Print the three totals | Stop

Draw it: vertical flowchart with ovals at both ends and four boxes between; shade the readLine box and write "repeat until null" beside it.

**Fig 4.23 · General steps of file handling: name the file, open it with a stream, read or write, close**

Diagram labels: Start | Specify the file path | Open the file with a File object and a stream | Select the I/O stream (byte or character) | Read data, or write data | Close the stream | Stop

Draw it: vertical flowchart with ovals at Start and Stop and five boxes between; shade the Select the I/O stream box and the Read data, or write data box.

> **Mnemonic Plain overwrites, true appends**: FileWriter("f") erases the file; FileWriter("f", true) adds to its end.

> **Common mistake:** calling `new FileWriter("student.txt")` again in a later run. The earlier text is erased. Use the second argument `true` to keep it.

> **Common mistake:** counting every newLine() as one character. On Windows newLine() writes two characters (\r\n), so the character count changes. Program 5 writes \n directly, so each line adds exactly 1.

> **Common mistake:** using FileReader's read() to get lines. It returns one character, not one line; use BufferedReader.readLine().

> **Quick recall** FileWriter/FileReader handle chars; add true for append; BufferedWriter gives newLine(), BufferedReader gives readLine() (null at end); PrintWriter gives printf and no IOException; close (or try-with-resources) saves the buffer.

### 4.8 Object serialization

> **Definition: Serialization** is the process of converting the state of a Java object into a byte stream. **Deserialization** is the reverse: the byte stream is converted back into an object. A class takes part when it implements the marker interface `Serializable` (package `java.io`).

**Fig 4.24 · Serialization: the object passes through ObjectOutputStream and leaves as a byte stream**

Diagram labels: Java object | state in memory | Serializable | class allowed | ObjectOutputStream | writeObject() | byte stream | bytes | File or network

Draw it: five boxes in a row with arrows, the box names and small labels as shown; shade the byte stream box.

**Fig 4.25 · Deserialization: the bytes are read back and rebuilt into an object of the same class**

Diagram labels: File or network | byte stream | ObjectInputStream | readObject() | cast to the class | object with fields restored

Draw it: five boxes in a row, the reverse of Fig 4.24, with arrows pointing right.

**Fig 4.26 · Which parts of an object reach the file**

Diagram labels: Saved | Instance fields such as rollNo, name, marks | Not saved: transient | Not saved: static

Draw it: three boxes side by side, left to right: Saved (shaded), Not saved: transient, Not saved: static; write the example field names inside each box.

| Point | Serialization | Deserialization |
|---|---|---|
| Meaning | Object to bytes | Bytes to object |
| Stream class | `ObjectOutputStream` | `ObjectInputStream` |
| Method | `writeObject(obj)` | `readObject()`, returns Object, needs a cast |
| Checked exceptions | IOException | IOException and ClassNotFoundException |
| Class needed | The class must be Serializable | The same class, with a matching serialVersionUID |
| Transient and static fields | Not written | Transient gets a default value; static keeps the class value |

> **Static stays, Transient skips**: static belongs to the class and transient is marked to skip. Neither is written to the file.

> **Common mistake:** forgetting `implements Serializable`. The program compiles, but `writeObject()` throws NotSerializableException at run time.

> **Common mistake:** expecting a transient password or a static counter to come back with the saved value. Transient fields come back as default values; static fields come back with the value the class has at that time.

> **Quick recall** Serialization = object to bytes with ObjectOutputStream.writeObject(); deserialization = bytes to object with ObjectInputStream.readObject() and a cast; class must implement Serializable; transient and static are not saved; serialVersionUID is the class version.

### 4.9 Short answers (1.5 marks)

- **1. What is a stream in Java?**: A stream is a sequence of data that flows from a source to a destination in one direction. An input stream carries data into the program; an output stream carries data out of it. The classes are in java.io.

- **2. Define I/O. Which packages provide it?**: I/O (input/output) is the transfer of data between a program and an external source or destination. java.io holds the stream, file and buffered classes. java.nio is the newer package with buffers, channels and paths.

- **3. What is a buffer and why is it used?**: A buffer is temporary memory that holds data while it moves. Data is sent in larger blocks, which is faster than one item at a time. flush() sends the buffered data out now.

- **4. Differentiate byte streams and character streams.**: Byte streams (InputStream, OutputStream) handle 8-bit binary data such as images, audio and PDF. Character streams (Reader, Writer) handle 16-bit Unicode text. Names ending in Stream are byte classes; names ending in Reader or Writer are character classes.

- **5. Name the four abstract base classes of Java I/O.**: InputStream and OutputStream for bytes; Reader and Writer for characters. Concrete classes such as FileInputStream and FileReader extend them.

- **6. What does System.in.read() return?**: An int holding one byte, or -1 at the end of input. It reads one byte per call and throws IOException. Cast the result with (char) to see the character.

- **7. What are the ways to take input from the console in Java?**: (1) System.in.read() reads one byte. (2) BufferedReader with InputStreamReader reads one line with readLine(). (3) Scanner (java.util) reads tokens with next() and nextInt(), and lines with nextLine(). (4) Console (java.io) reads a line or a password, and works only in a terminal.

- **8. Why wrap System.in in InputStreamReader and BufferedReader?**: System.in is a byte stream. InputStreamReader converts its bytes into characters, and BufferedReader buffers them and gives readLine(), which returns a whole line as a String.

- **9. Difference between next() and nextLine() in Scanner.**: next() reads one token, up to the next whitespace. nextLine() reads the rest of the current line, spaces included, and can return an empty string.

- **10. Why does nextLine() return an empty string after nextInt()?**: nextInt() reads the number but leaves the Enter key (newline) in the input. The next nextLine() reads that newline as an empty line. Call nextLine() once more to remove it.

- **11. What is System.console() and when is it null?**: It returns the Console object of the program, which gives readLine(prompt) and readPassword(prompt). It returns null when the program is not attached to an interactive terminal, so check for null first.

- **12. Name the predefined streams and their types.**: System.in (InputStream, keyboard), System.out (PrintStream, screen) and System.err (PrintStream, error output). All three open automatically when the program starts.

- **13. Differentiate print(), println() and printf().**: print() writes the value and stays on the same line. println() writes the value and moves to the next line. printf() writes formatted text using format specifiers, and adds a newline only when the format contains %n.

- **14. List the common printf format specifiers.**: %d integer, %f floating-point (6 digits after the point by default), %s String, %c character, %b boolean, %x hexadecimal integer, %n line separator.

- **15. What is a file?**: A named collection of related data stored permanently on a secondary storage device such as a disk, so it stays after the program ends. Java reads and writes it through streams.

- **16. What is the File class?**: A class in `java.io` that represents a file or directory path. It gives information about the path and can create or delete the entry. It does not read or write the data; streams do that.

- **17. What does createNewFile() return?**: `true` when it creates an empty file, `false` when the file already exists. It never overwrites the file. It throws the checked IOException.

- **18. Differentiate byte streams and character streams.**: Byte streams (InputStream, OutputStream) move 8-bit bytes and suit binary files such as images. Character streams (Reader, Writer) move 16-bit Unicode characters and suit text files.

- **19. What does read() of FileInputStream return?**: The next byte as an int from 0 to 255, or -1 at the end of the file. Keep the result in an int, not a byte, so that the value 255 is not mistaken for -1.

- **20. What does FileWriter("a.txt", true) do?**: It opens a.txt in append mode: the old content is kept and new text is written after the last character. Without the second argument (or with false) the old content is erased.

- **21. What does readLine() of BufferedReader return at the end of the file?**: `null`. Each line is returned without its line terminator. The loop `while ((line = br.readLine())!= null)` reads the whole file.

- **22. Why use BufferedWriter with FileWriter?**: It holds characters in a buffer, so the disk is written less often. It adds `newLine()`, which writes the platform line separator, and `flush()`. The buffer is written to the file on close().

- **23. What is the advantage of PrintWriter?**: It has `print()`, `println()` and `printf()` like System.out, so formatted text goes to a file. Its methods do not throw IOException; errors are reported by `checkError()`.

- **24. What is try-with-resources?**: A try statement with a resource declared in brackets, for example `try (PrintWriter pw = new PrintWriter("f.txt")) {... }`. The resource is closed automatically when the block ends, even after an exception (Java 7 onward).

- **25. What is object serialization?**: Converting the state of an object into a byte stream with `ObjectOutputStream.writeObject()`, so that it can be stored in a file or sent over a network. The reverse process is deserialization, done by `readObject()`.

- **26. What is the Serializable interface?**: A marker interface in `java.io` with no methods. A class implements it to allow its objects to be serialized. A field whose class is not serializable causes NotSerializableException.

- **27. What is a transient field?**: A field that is not saved during serialization. After `readObject()` it has the default value: 0 for numbers, false for boolean, null for references such as String. Static fields are not saved either.

- **28. What is serialVersionUID?**: A version number of a serializable class, written as `private static final long serialVersionUID = 1L;`. If the class changes and the number no longer matches the saved object, reading throws InvalidClassException.

### 4.10 Long-answer frames (15 marks)

#### Q1. What is a stream? Explain the various I/O stream classes in Java.

1. Definition: a stream is a sequence of data that flows from a source to a destination in one direction. The classes are in java.io.
2. Input and output: input carries data into the program, output carries it out. Draw Fig 4.1 (source, input stream, Java program, output stream, destination).
3. Two families: byte streams (8-bit, binary: images, audio, PDF) and character streams (16-bit Unicode text). Draw Fig 4.4 (the two families and their base classes).
4. Byte base classes: InputStream (read(), read(byte[]), skip(), available(), close()) and OutputStream (write(int), write(byte[]), flush(), close()).
5. Character base classes: Reader (read(), read(char[]), skip(), ready(), close()) and Writer (write(int), write(char[]), write(String), append(), flush(), close()).
6. Byte hierarchy: draw Fig 4.5 (InputStream tree) and Fig 4.6 (OutputStream tree). FilterInputStream and FilterOutputStream sit between the base class and BufferedInputStream, DataInputStream and PrintStream.
7. Character hierarchy: draw Fig 4.7 (Reader tree) and Fig 4.8 (Writer tree). BufferedReader and BufferedWriter are direct subclasses. FileReader and FileWriter sit under InputStreamReader and OutputStreamWriter.
8. Concrete classes, one line each: FileInputStream and FileOutputStream (bytes of a file); BufferedInputStream and BufferedOutputStream (buffered bytes); DataInputStream and DataOutputStream (primitive types); ObjectInputStream and ObjectOutputStream (objects).
9. Concrete character classes: InputStreamReader (bytes to characters), FileReader, BufferedReader (readLine), FileWriter, BufferedWriter (newLine), PrintWriter (print, println, printf), StringReader and StringWriter (in memory).
10. Example: a byte stream and a character stream over the text "Java" and "Hi" print 74 97 118 97 and H i. The byte stream gives int codes; the character stream gives characters.
11. Conclusion: choose the family by the data (bytes for binary, characters for text), then choose the class by the job (buffered, data, object, file, print).
12. If asked as 7.5 + 7.5: (a) = points 1-5 (definition, the two families, base classes with figures), (b) = points 6-11 (hierarchies, concrete classes, example, conclusion).

#### Q2. Explain the types of streams in Java. Differentiate byte stream and character stream.

1. Definition: a stream is a flow of data between a source and a destination. Java has two types of streams: byte streams and character streams.
2. Byte streams handle 8-bit data, used for binary files such as images, audio, video, PDF and executables. Base classes: InputStream and OutputStream.
3. Character streams handle 16-bit Unicode characters, used for text documents. Base classes: Reader and Writer.
4. Draw Fig 4.4 (the two types, each with an input and an output base class).
5. Table: basis, data unit (byte 8 bits, character 16-bit), base classes, typical use, encoding (character streams decode and encode text; byte streams do not at the stream level).
6. Examples: FileInputStream and FileOutputStream for bytes; FileReader and FileWriter for characters.
7. Buffered versions: BufferedInputStream and BufferedOutputStream for bytes; BufferedReader and BufferedWriter for characters.
8. Mnemonic: names ending in Stream are byte classes; names ending in Reader or Writer are character classes.
9. Conclusion: the type of data decides the family (bytes or characters), and the class name shows which family it belongs to.
10. If asked as 5 marks (short note): points 1-4 only (definition, the two types, Fig 4.4, base classes), plus the example classes from point 6.

#### Q3. What are the predefined streams in Java? Explain System.in, System.out and System.err.

1. Definition: the predefined streams are the three standard streams that the System class provides when a program starts.
2. System.in is the standard input stream, an InputStream connected to the keyboard by default.
3. System.out is the standard output stream, a PrintStream connected to the console (screen).
4. System.err is the standard error output stream, a PrintStream for error and warning messages.
5. Draw Fig 4.9 (System class with three children: System.in, System.out, System.err).
6. Table: stream, type, default device, used for, one-line example.
7. Difference between System.out and System.err: both print to the screen by default, but they are separate streams and can be redirected separately.
8. Program: print the class of each stream and send one message to System.err. Output: java.io.BufferedInputStream for System.in (static type InputStream), java.io.PrintStream for System.out, and the error line last.
9. Mnemonic: I, O, E = In (keyboard), Out (screen), Error (error output).
10. Conclusion: System.in reads input, System.out shows normal output, and System.err keeps error messages separate from it.
11. If asked as 7.5 + 7.5: (a) = points 1-4 (definition and the three streams), (b) = points 5-10 (figure, table, the difference, program, mnemonic, conclusion).

#### Q4. Explain the different ways to get input from the console in Java.

1. Console input means reading data typed at the keyboard through System.in.
2. Method 1, System.in.read(): reads one byte and returns it as an int; -1 means end of input; cast with (char). It throws IOException.
3. Method 2, BufferedReader with InputStreamReader: InputStreamReader turns bytes into characters, BufferedReader gives readLine(), which returns a whole line as a String. Use Integer.parseInt() for a number. It throws IOException.
4. Method 3, Scanner (import java.util.Scanner): next() reads a token, nextLine() reads the rest of the line, nextInt(), nextDouble() and others read typed values. After nextInt(), call nextLine() once to remove the leftover newline.
5. Method 4, Console (java.io): readLine(prompt) for text and readPassword(prompt) for a password, which is not shown on screen. System.console() returns null when there is no terminal, so check for null.
6. Draw Fig 4.10 (four methods under one root, each with the amount it reads).
7. Table: method, package, what it reads, checked exception (yes for the first two; none for Scanner(System.in) and Console; Scanner(File) throws FileNotFoundException), typical use.
8. Program: ConsoleBufferedReader reads a name and an age, then prints the welcome line. Show the typed input and the output (Welcome Amit, next year you will be 21).
9. Mnemonic: Byte, Line, Token, Password.
10. Conclusion: pick the method by the amount you need back, a byte, a line, a token or a password.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (the four methods), (b) = points 6-10 (figure, table, program, mnemonic, conclusion).

#### Q5. Explain print(), println() and printf() with the format specifiers. Write a program.

1. System.out is a PrintStream. Three methods write to it.
2. print(): writes the value and stays on the same line.
3. println(): writes the value and moves to the next line.
4. printf(): writes formatted text. It adds a newline only if the format contains %n.
5. Specifiers: %d integer, %f floating-point (6 digits by default), %s String, %c character, %b boolean, %x hexadecimal integer, %n line separator.
6. Draw Fig 4.12 (anatomy of %.2f: percent sign, precision.2, conversion f).
7. Example: 85.567 with %.2f gives 85.57, because the third digit is 7.
8. Program: print "Hello " then "Java" then println() gives Hello Java; printf with %s, %d and %.2f gives the three lines Name, Age and Marks.
9. Common mistake: printf("%d", 85.5) fails at run time with IllegalFormatConversionException. Use %f for a double.
10. Conclusion: print and println differ only in the newline; printf gives full control of the layout through specifiers.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (the three methods and specifiers), (b) = points 6-10 (figure, example, program, mistake, conclusion).

#### Q6. Write a program to read data from the keyboard and write it to a file myfile.txt. Explain the streams used.

1. Streams used: System.in (InputStream, keyboard) is the source; it is a predefined stream. Draw Fig 4.1 with the keyboard as the source and the file as the destination.
2. Read side: wrap System.in in InputStreamReader, then in BufferedReader. Use readLine() to read each line of text the user types (see section 4.4(b)).
3. Write side: open FileWriter("myfile.txt") and wrap it in BufferedWriter. Use write() to write each line and newLine() to end the line. Section 4.7 gives the file-writing details.
4. Close the streams with close(). close() also flushes a buffered writer, so the data reaches the file.
5. Use try and catch for IOException, or declare throws IOException.
6. Explain the flow in order: keyboard, input stream, BufferedReader, program, BufferedWriter, output stream, file.
7. Program: read lines from the keyboard (BufferedReader / Scanner) and write them to myfile.txt with FileWriter + BufferedWriter (see §4.7).
8. Conclusion: a program that copies keyboard input to a file uses one input stream chain and one output stream chain.
9. If asked as 4 + 3: (a) = points 1-3 (streams and the read side), (b) = points 4-8 (write side, close, flow, program, conclusion).

#### Q7. Explain the File class in Java. List its important methods and write a program that creates, checks and deletes a file.

1. Definition: the File class (java.io) represents a file or directory path; it gives information about the path and can create or delete the entry, but it does not read or write data.
2. Constructors: File(String pathname), File(String parent, String child), File(File parent, String child); a path may be relative or absolute.
3. Creating a File object creates no file; exists() is false until the file is made.
4. Draw Fig 4.13 (object in memory, createNewFile(), file on disk).
5. Group the methods: checks (exists, canRead, canWrite, isFile, isDirectory), information (getName, getPath, getAbsolutePath, length, list), change of the disk (createNewFile, mkdir, delete). Draw Fig 4.14.
6. createNewFile() returns true when it creates the file and false when the file already exists; it throws IOException, so the method must declare or catch it.
7. delete() removes a file or an empty directory and returns false (no exception) for a folder that still has files.
8. length() returns the size in bytes as long; list() returns String[] of the names in a directory, null for a plain file.
9. Program: File f = new File("notes.txt"); print f.exists() (false); f.createNewFile() (true); createNewFile() again (false); print getName(), isFile(), length() (0 bytes); delete() (true); exists() (false).
10. Output of the program: Exists before: false, Created: true, Created again: false, Name: notes.txt, Is file: true, Is directory: false, Length: 0 bytes, Can read: true, Can write: true, Deleted: true, Exists after: false.
11. Conclusion: File handles the path and the disk entry; the data itself is handled by the stream classes.
12. If asked as 7.5 + 7.5: (a) = points 1-6 (definition, constructors, object vs file, Fig 4.13, method groups, Fig 4.14), (b) = points 7-11 (delete, length and list, program, output, conclusion).

#### Q8. What is a byte stream? Explain FileInputStream and FileOutputStream with a program that copies a file.

1. Definition: a byte stream reads or writes data as 8-bit bytes; used for binary files such as images, audio and PDFs.
2. Classes: InputStream and OutputStream are the abstract bases; FileInputStream and FileOutputStream are used for files.
3. FileOutputStream("name") creates or overwrites the file; FileOutputStream("name", true) appends. write(int) writes one byte (only the low 8 bits), write(byte[]) writes an array.
4. Draw Fig 4.15 (start, open FileOutputStream, write, close, stop).
5. FileInputStream("name") opens the file; read() returns the next byte as an int from 0 to 255, or -1 at the end of the file.
6. Draw Fig 4.16 (open, read, test for -1, close); the loop prints the byte and reads again until -1.
7. Copy program: create source.txt, then read it with read(buffer) into a 1024-byte array and write each block with write(buffer, 0, n) to copy.txt; total counts the bytes.
8. Draw Fig 4.17 (source file, FileInputStream, buffer, FileOutputStream, copy file).
9. Output of the copy program: Bytes copied: 27, Copy size: 27 bytes.
10. Common mistake: casting read() to byte stops the copy early when a byte with value 255 appears, because it becomes -1.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (definition, classes, FileOutputStream and write, Fig 4.15, FileInputStream and read), (b) = points 6-10 (Fig 4.16, copy program, Fig 4.17, output, common mistake).

#### Q9. Differentiate byte streams and character streams. Write a program that stores user data in a new file and reads the data back to display it.

1. Byte streams move 8-bit bytes (InputStream, OutputStream); character streams move 16-bit Unicode characters (Reader, Writer).
2. Use byte streams for binary data (images, audio, PDFs) and character streams for text documents.
3. Table: data unit, main classes, purpose, typical usage, encoding (the bridge classes InputStreamReader and OutputStreamWriter convert bytes to characters and back), read and write methods, examples, buffered versions.
4. FileWriter("name") writes text and overwrites the file; FileWriter("name", true) appends; write(String) writes a string, and a newline must be written as \n.
5. BufferedWriter wraps a FileWriter; newLine() writes the platform line separator; close() writes the buffer to disk.
6. Draw Fig 4.19 (program, BufferedWriter, FileWriter, file on disk) and Fig 4.20 (overwrite and append).
7. BufferedReader wraps a FileReader; readLine() returns one line without its terminator, or null at the end.
8. Program: read name and marks from the keyboard with BufferedReader on System.in, write "Name:..." and "Marks:..." lines to myfile.txt with BufferedWriter, close, then read myfile.txt with BufferedReader and print each line.
9. Output of the program: Enter name:, Enter marks:, Name: Amit, Marks: 88 (input typed: Amit, 88).
10. Draw Fig 4.23 (file steps: path, open, select stream, read or write, close).
11. If asked as 7.5 + 7.5: (a) = points 1-3 (byte and character streams, usage, table), (b) = points 4-11 (FileWriter, BufferedWriter, reading back, Fig 4.19 and 4.20, program, output, Fig 4.23).

#### Q10. Write a program to count the lines, words and characters of a text file. Explain the classes it uses.

1. Write the file first: a FileWriter inside a BufferedWriter writes three lines, each ending with \n, and close() is called.
2. Reading uses BufferedReader over FileReader; readLine() returns each line without its newline, or null at the end.
3. Lines: add 1 for each readLine() result that is not null.
4. Characters: add line.length() + 1, because readLine() removed the \n; the count includes the newline characters.
5. Words: trim the line; if it is not empty, add the number of pieces from split("\\s+").
6. Draw Fig 4.22 (write, readLine loop with three counters, print totals).
7. Output for the three lines "Java is object oriented", "Files store data", "Readers read lines": Lines: 3, Words: 10, Characters: 60.
8. Working: characters 23 + 16 + 18 = 57, plus three newlines = 60; words 4 + 3 + 3 = 10.
9. Common mistake: writing newLine() and counting it as one character; on Windows it writes \r\n, two characters.
10. If asked as 7.5 + 7.5: (a) = points 1-5 (writing the file, readers, lines, characters, words), (b) = points 6-10 (Fig 4.22, output, working, common mistake, conclusion).

#### Q11. What is object serialization? Explain the steps and write a program that serializes two objects and reads them back.

1. Definition: serialization converts the state of an object into a byte stream; deserialization converts the byte stream back into an object.
2. Uses: saving object state permanently, storing objects in files, transferring objects across a network, caching, sending objects between Java applications, saving sessions.
3. The class implements Serializable, a marker interface in java.io with no methods; fields whose class is not serializable cause NotSerializableException.
4. Draw Fig 4.24 (object, Serializable, ObjectOutputStream, writeObject, byte stream, file or network).
5. Steps: create the objects; open ObjectOutputStream on a FileOutputStream; call writeObject() for each object; close; open ObjectInputStream on a FileInputStream; call readObject() in the same order; cast; close.
6. Draw Fig 4.25 (file or network, byte stream, ObjectInputStream readObject(), cast, object restored).
7. Program: two StudentData objects (101 Rahul 90.5 and 102 Riya 78.0) are written with two writeObject() calls, then read with two readObject() calls and cast to StudentData.
8. Output: 101 Rahul 90.5 and 102 Riya 78.0.
9. Table: serialization writes with ObjectOutputStream and writeObject(); deserialization reads with ObjectInputStream and readObject(), which returns Object and needs a cast, and throws ClassNotFoundException as well as IOException.
10. Common mistake: forgetting implements Serializable; the program compiles but writeObject() throws NotSerializableException.
11. If asked as 7.5 + 7.5: (a) = points 1-4 (definition, uses, Serializable, Fig 4.24), (b) = points 5-11 (steps, Fig 4.25, program, output, table, common mistake, conclusion).

#### Q12. Explain transient and static fields in serialization with a program that shows which values are restored after reading an object.

1. A transient field is not written to the file; after readObject() it holds the default value: null for String, 0 for numbers, false for boolean.
2. A static field belongs to the class, not to the object; it is not written to the file.
3. After reading, a static field shows the value the class holds at that moment, not the value saved with the object.
4. Draw Fig 4.26 (saved fields, transient field not saved, static field not saved).
5. serialVersionUID is a version number of the class; a mismatch when reading throws InvalidClassException.
6. Program: class BankAccount with a static bank field, a transient pin field and a user field; the object is written with pin "4321"; bank is changed to "New Bank"; the object is read back.
7. Output: User: Asha, PIN: null, Bank: New Bank.
8. Working: user is saved, so Asha is printed; pin is transient, so null; bank is static, so the current class value is printed.
9. Memory aid: static stays, transient skips; neither is written to the file.
10. Common mistake: expecting the saved pin or the old static value to come back.
11. If asked as 7.5 + 7.5: (a) = points 1-5 (transient, static, Fig 4.26, serialVersionUID), (b) = points 6-10 (program, output, working, memory aid, common mistake).

↑ top
