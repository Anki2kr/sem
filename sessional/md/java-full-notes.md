BCG-301-V · BCA SEMESTER V

# Java Programming

Full syllabus notes · Units I–IV · every syllabus topic, with diagrams you can draw in the exam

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

Java was built so code written on a Windows PC runs unchanged on Linux or Mac. (ek baar likho, har jagah chalao)

> **Definition: Java** is a high-level, object-oriented, class-based, platform-independent programming language created by James Gosling at Sun Microsystems in 1995.

**Fig 1.1 · Relationship between JDK, JRE, and JVM**

Diagram labels: JDK (Java Development Kit) | Development tools (javac, jar, jdb) + JRE | JRE (Java Runtime Environment) | Library classes (rt.jar / java.base) + JVM | JVM (Java Virtual Machine) | Executes bytecode on target CPU & OS

Draw it: three nested rectangles with JDK on top, JRE in the middle, JVM inside at the bottom.

- **JDK** (Java Development Kit): Complete software bundle needed to write and compile Java programs. Contains `javac` compiler.
- **JRE** (Java Runtime Environment): Software bundle required to run compiled Java bytecode. Contains runtime libraries + JVM.
- **JVM** (Java Virtual Machine): Abstract software machine that executes bytecode by translating it into CPU-specific machine instructions.
- **History**: Developed in 1991 as Oak for interactive television; renamed to Java in 1995; acquired by Oracle Corporation in 2010.

**Inside the JDK — the four tools you actually use:**

- `javac` (Java compiler): translates `.java` source code into `.class` bytecode.
- `java` (the launcher, part of the JRE): loads a `.class` file into the JVM and runs it.
- `jdb` (Java debugger): steps through a running program to help find bugs.
- `jar` (Java Archive tool): packs compiled classes into one `.jar` file for distribution over a network.

> **Common mistake:** thinking `jdb` is what executes a program. Compiling uses `javac`; running uses `java`; `jdb` is only for debugging.

| Feature | JDK | JRE | JVM |
|---|---|---|---|
| Full form | Java Development Kit | Java Runtime Environment | Java Virtual Machine |
| Purpose | Development & Compilation | Running applications | Executing bytecode |
| Contains | JRE + Tools (`javac`) | JVM + Core Libraries | Class Loader + Execution Engine |
| Target User | Java Developers | End Users / Application Runners | Internal Engine |

**Java as an object-oriented language:**

**Fig 1.2 · Levels of programming languages**

Diagram labels: Object-Oriented (e.g. Java) | code organised as objects: data + behaviour together | Procedural / Structured (e.g. C) | a collection of functions, top-down design | Assembly Language | mnemonics such as MOV, ADD | Machine Language | raw 0s and 1s the CPU runs directly

Draw it: 4 stacked boxes, "Object-Oriented" on top down to "Machine Language (0,1)" at the bottom.

- **Low-level language**: closest to hardware; Assembly language programs using mnemonics.
- **Middle-level language**: e.g. `C` — procedure/structure-oriented, top-down approach, a collection of functions.
- **High-level language**: e.g. `Java` — object-oriented, bottom-up approach, a collection of objects.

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

These six pillars are introduced here because Java *is* an object-oriented language from day one; each one is covered in full depth in Unit II.

**Primary Java Features:**

**Fig 1.3 · Key architectural features of the Java platform**

Diagram labels: Simple & OOP | Easy syntax, no pointers, pure object model | Platform Independent | WORA: bytecode runs everywhere | Secure & Robust | Bytecode verifier & garbage collection | Architecture Neutral | Fixed primitive data type sizes | Multithreaded | Built-in thread support for concurrency | High Performance / JIT | Just-In-Time compiler speeds up loop execution

Draw it: a 3x2 grid of feature boxes highlighting simple, platform independent, robust, secure, multithreaded, and JIT compiler.

> **Mnemonic S-P-O-R-T-S-M-D**: Simple, Platform-independent, Object-oriented, Robust, Threaded (multithreaded), Secure, Multithreaded, Distributed.

**All 12 Java buzzwords (features), in full — this is also called "Why Java?" in exams:**

- **Simple**: syntax based on C/C++; removed confusing, rarely-used features such as explicit pointers and operator overloading; no manual memory clean-up is needed (the JVM manages it automatically, see 1.2).
- **Object-Oriented**: software is organised as a combination of objects, each holding both data and behaviour.
- **Platform independent**: the same bytecode runs on Windows, Linux, macOS — anywhere a JVM exists (see 1.2, WORA).
- **Secured**: no explicit pointers, every program runs inside the JVM's sandbox, and Java uses a public-key encryption system for security.
- **Robust**: strong memory management, no pointers (avoids memory-corruption bugs), and built-in exception handling with compile-time type checking.
- **Architecture neutral**: no implementation-dependent feature sizes — e.g. `int` is always 4 bytes in Java on every platform (exact `int` sizes in C vary by compiler/platform; the exam point is that Java's size is fixed everywhere).
- **Portable**: the same bytecode file can be carried to any platform; the Java compiler itself is written in Java, and the original runtime was written in ANSI C with a clean portability boundary.
- **Dynamic**: more adaptive to an evolving environment than C/C++; carries extensive run-time information to verify and resolve access to objects.
- **Interpreted**: bytecode is translated on the fly into native machine instructions and is not stored anywhere — it can be interpreted on any system that provides a JVM.
- **High performance**: the JIT (Just-In-Time) compiler translates bytecode directly into native machine code for very high speed.
- **Multithreaded**: supports writing programs that do many things at once; each thread is like a separate program executing concurrently, and threads share one common memory area.
- **Distributed**: designed for the distributed environment of the internet; Java's Remote Method Invocation (RMI) lets a program call methods on another machine over a network.

**Fig 1.4 · All 12 Java buzzwords at a glance**

Diagram labels: Simple | Object-Oriented | Platform independent | Secured | Robust | Architecture neutral | Portable | Dynamic | Interpreted | High performance | Multithreaded | Distributed

Draw it: a 4-column, 3-row grid of 12 small boxes, one buzzword per box.

> **Mnemonic** remember all 12 in three groups of four — **SOPS** (Simple, OOP, Platform-independent, Secured) · **RAPD** (Robust, Architecture-neutral, Portable, Dynamic) · **IHMD** (Interpreted, High-performance, Multithreaded, Distributed).

**What is Java, and where is it used?**

> **Definition:** Java is both a **programming language** and a **platform** — a platform is any hardware or software environment in which a program runs; Java supplies its own software platform, the JRE.

- **Standalone application**: a desktop/window-based app installed on a machine, e.g. a media player or antivirus — built using AWT and Swing.
- **Web application**: runs on the server and creates dynamic pages, e.g. `irctc.co.in` — built using Servlet, JSP.
- **Enterprise application**: distributed applications such as banking systems — built using EJB.
- **Mobile application**: apps for phones — built using Android or Java ME.

Oracle/Sun's own long-standing marketing claim is that Java runs on roughly 3 billion devices worldwide — a promotional figure worth knowing for the exam, not one this course independently verifies.

**History of Java — how it got its name:**

**Fig 1.5 · How Java got its name**

Diagram labels: Green Team | Sun engineers, June 1991 | first called | "Greentalk" | by James Gosling,.gt files | renamed to | "Oak" | already trademarked elsewhere | renamed in 1995 to | "Java" | after Java coffee

Draw it: 4 boxes in a row joined by labelled arrows: Green Team → Greentalk → Oak → Java.

- The Java language project was started in **June 1991** by James Gosling, Mike Sheridan and Patrick Naughton — a small team of Sun engineers nicknamed the **"Green Team"** — to write software for digital devices such as set-top boxes and televisions.
- James Gosling first called the language **"Greentalk"**, with the file extension `.gt`.
- It was then renamed **"Oak"**. Oak is a symbol of strength and the national tree of several countries (the reason given in these notes); a commonly told alternative story is that it was named after an oak tree that stood outside Gosling's office — different sources give different reasons.
- In **1995** the name changed again because "Oak" was already a trademark of Oak Technologies. The team considered "dynamic", "revolutionary", "silk", "jolt", "DNA" before settling on **"Java"** — Gosling said Java was one of the top choices along with Silk.
- Java is also the name of an island in Indonesia famous for its coffee, and "java" is common slang for coffee — which is why the Java logo is a coffee cup.
- Java was originally developed by **James Gosling** at **Sun Microsystems** and released in **1995**; Sun Microsystems was later acquired by **Oracle Corporation in 2010**.

> **Quick recall** JDK = JRE + Tools; JRE = JVM + Libraries; JVM executes bytecode. Java is platform independent because of bytecode. 12 buzzwords, 6 OOP pillars, born 1991 as "Oak", renamed "Java" in 1995.

### 1.2 Java Virtual Machine (JVM) Architecture & Execution Pipeline

Bytecode is the universal language that lets Java code travel across any operating system without re-compilation. (bytecode sabhi OS ki aam bhasha hai)

> **Definition:** The **JVM** (Java Virtual Machine) is a runtime engine that loads intermediate **bytecode** (`.class` file) produced by `javac`, verifies it, and converts it into machine code for execution.

**Fig 1.6 · Java compilation and execution pipeline**

Diagram labels: Hello.java | Source code | javac | Hello.class | Bytecode | JVM | Machine Code | CPU execution

Draw it: horizontal chain from.java file box through javac arrow to.class bytecode box through JVM arrow to machine code box.

- **Bytecode**: Platform-independent intermediate code representation stored in `.class` files after compilation.
- **WORA** (Write Once, Run Anywhere): Java code compiled on one OS can run on any OS having a compatible JVM.
- **Class Loader Subsystem**: Performs three steps: **Loading** (loads `.class` file), **Linking** (Verification, Preparation, Resolution), and **Initialization** (executes static initializers).

**Runtime Data Areas**:

  - **Method Area**: Stores class structure, field/method data, and static variables.
  - **Heap**: Stores all created objects and instance variables. Managed by the **garbage** collector.
  - **Java Stack**: Stores stack frames for active methods, local variables, and partial results.
  - **PC Register**: Holds the address of the current JVM instruction being executed.
  - **Native Method Stack**: Contains state for native (C/C++) methods.

**Execution Engine**:

  - **Interpreter**: Reads and executes bytecode instructions one by one.
  - **JIT Compiler** (Just-In-Time): Compiles frequently executed bytecode chunks (hotspots) directly into native CPU code to boost performance.
  - **Garbage Collector**: Automatically deallocates unreferenced heap memory.

**Fig 1.7 · JVM Internal Architecture Subsystems**

Diagram labels: Class Loader Subsystem | Load → Link (Verify, Prepare, Resolve) → Initialize | Method Area | Class structures | Heap Area | Objects & GC | Stack Area | Frames & locals | PC Register | Next instruction | Native Stack | C/C++ frames | Execution Engine | Interpreter + JIT Compiler + Garbage Collector

Draw it: stack diagram showing Class Loader at top, 5 Runtime Data Areas in middle rows, and Execution Engine at bottom.

**Compile-time vs run-time, in one line each:**

| Stage | What happens |
|---|---|
| Compile-time (`javac`) | The `.java` source file is checked for syntax errors and translated into platform-independent bytecode (`.class`). |
| Run-time (`java` / JVM) | The class loader loads the bytecode, verifies it, and the execution engine converts it into native machine instructions to run. |

> **Common mistake:** Thinking bytecode is CPU machine code. Bytecode is instructions for the JVM; the JVM translates it into CPU instructions.

> **Quick recall** JVM architecture = Class loader subsystem + Runtime memory areas (Heap, Stack, Method area) + Execution Engine (Interpreter + JIT + GC).

### 1.3 Structure of a Java Program

Every Java program starts execution from main() inside a public class. (main method se program chalu hota hai)

> **Definition:** A Java program consists of one or more class definitions where execution begins at the `public static void main(String[] args)` entry point.

Program: Hello World program line-by-line structure demo.

```java
// Every Java program must be inside a class
public class HelloWorld {
    // Entry point method executed by JVM
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
    }
}
```

Output:
```
Hello, Java!
```

**Fig 1.8 · Execution sequence of the HelloWorld program**

Diagram labels: JVM Start | Load HelloWorld.class | Execute main(String[] args) | System.out.println("Hello, Java!") | JVM Exit

Draw it: vertical flow from Start oval to class load box to main execution box to I/O print box to Stop oval.

- `public`: Keyword making the class/method accessible from outside the package by the JVM.
- `class`: Keyword used to define a class template.
- `static`: Allows the JVM to call `main()` without creating an instance object of the class first.
- `void`: Return type indicating the method does not return any value.
- `main`: Name of the entry-point method recognized by the JVM.
- `String[] args`: Array of string parameters passed via command line arguments.
- `System.out.println()`: System class, out static stream, println method to output text followed by a new line.
- `System.out.println()` in full: `System` is a class in the `java.lang` package; `out` is an output-stream object that is a member of the `System` class; `println()` is a method supported by that `out` object, used to display any kind of output on the screen.

**Steps to write, compile and run a Java program:**

**Fig 1.9 · Steps to write, compile and run a Java program**

Diagram labels: Start | Install the JDK; add its | bin | folder to the PATH | Compile: javac ClassName.java → creates ClassName.class | Run: java ClassName | Output appears

Draw it: vertical flow — Start oval, 4 process/IO boxes, Stop oval.

- The PATH environment variable must point to the JDK's `bin` folder (e.g. `C:\Program Files\Java\jdk1.x.x\bin`) so the `javac` and `java` commands work from any folder. Typed once via My Computer → Properties → Advanced → Environment Variables.
- The saved file name must match the **public** class name exactly, including capitalisation, e.g. `HelloWorld.java` for `public class HelloWorld`.
- At compile time the `.java` file is converted into bytecode (`.class`); at run time that bytecode is converted into machine-understandable instructions.

**Java comments:** statements that are not executed by the compiler or interpreter; used to explain code or temporarily hide it.

| Type | Syntax | Use |
|---|---|---|
| Single-line | `// comment` | comments out one line |
| Multi-line | `/* comment */` | comments out multiple lines |
| Documentation | `/** comment */` | read by the `javadoc` tool to auto-generate HTML documentation |

Program: Using all three comment types in one program.

```java
// This is a single-line comment
/* This is a
   multi-line comment */
/** Documentation comment: prints a greeting. */
public class CommentsDemo {
    public static void main(String[] args) {
        System.out.println("Comments do not affect output.");
    }
}
```

Output:
```
Comments do not affect output.
```

> **Quick recall** File name must match public class name; `public static void main(String[] args)` is mandatory for execution. Steps: install JDK → set PATH → write → `javac` → `java`. 3 comment types: `//`, `/* */`, `/** */`.

### 1.4 Primitive Data Types, Variables, Literals, and Type Casting

Primitive types are the foundational building blocks of Java data storage with fixed memory sizes across all CPUs. (data types ki size fix hoti hai)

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

**Variables & Type Conversion / Casting:**

- **Variables**: Named storage locations in memory (Local, Instance, Static variables).
- **Literals**: Constant values assigned directly to variables (e.g., `100`, `'A'`, `3.14f`).
- **Widening (Implicit Casting)**: Converting a smaller type to a larger type automatically. Safe with no data loss: `byte` → `short` → `int` → `long` → `float` → `double`.
- **Narrowing (Explicit Casting)**: Converting a larger type to a smaller type manually using cast syntax `(target_type)`. May result in data loss.

**Fig 1.11 · Automatic Widening Conversion hierarchy**

Diagram labels: byte | auto | short / char | int | long | float / double

Draw it: horizontal chain of types from byte up to double connected with right arrows for implicit widening.

Program: Demonstrating primitive data types, widening, and narrowing type casting.

```java
public class DataTypeDemo {
    public static void main(String[] args) {
        byte b = 100;
        int i = b;            // Implicit widening: byte -> int
        double d = 10.5;
        int x = (int) d;      // Explicit narrowing: double -> int
        char c = 'A';
        boolean flag = true;
        System.out.println("b=" + b + ", i=" + i + ", x=" + x + ", c=" + c + ", flag=" + flag);
    }
}
```

Output:
```
b=100, i=100, x=10, c=A, flag=true
```

**Variables — three categories:**

**Fig 1.12 · The three categories of Java variables**

Diagram labels: Local variable | declared inside a method or block; exists only there | Instance variable | static | Static variable | declared with |; one copy shared by the whole class; cannot be local

Draw it: 3 boxes side by side — Local, Instance, Static — one line in each.

| Local | Instance | Static |
|---|---|---|
| Declared inside a method/block | Declared inside the class, outside methods | Declared inside the class, marked `static` |
| Exists only during that call | Exists as long as the object does | Exists as long as the class is loaded |
| One copy per method call | One copy per object | One copy shared by all objects |

Some values never change (e.g. the value of pi, about 3.142; a day always has 24 hours) — these are called **constants**. Java has no separate "constant" keyword; a `static final` variable is used as one, e.g. `static final double PI_APPROX = 3.142;` (`final` itself is covered fully in Unit II).

Program: Local, instance and static variables, and a constant, in one class.

```java
public class VariableScopeDemo {
    static final double PI_APPROX = 3.142;  // constant: static + final
    int x = 50;                            // instance variable
    static int m = 10;                     // static variable

    void display() {
        int n = 9;                          // local variable
        System.out.println("x=" + x + ", m=" + m + ", n=" + n + ", PI_APPROX=" + PI_APPROX);
    }

    public static void main(String[] args) {
        VariableScopeDemo obj = new VariableScopeDemo();  // object creation: full detail in Unit II
        obj.display();
    }
}
```

Output:
```
x=50, m=10, n=9, PI_APPROX=3.142
```

**Scope and lifetime of a variable:**

> **Definition:** the **scope** of a variable is the block of code in which it is accessible; its **lifetime** is how long it stays in memory. A block begins with `{` and ends with `}` — one block is one new scope.

**Fig 1.13 · A variable's scope is the block it is declared in**

Diagram labels: method display() { } | int n = 9; | (scope: whole method) | for (...) { } | (a new, inner block) | int i = 0; | (scope: this loop only)

Draw it: root box "method", two children "n" and "loop block"; give the loop block its own child "i".

- A variable is created when its scope is entered and destroyed when its scope is left — a local variable declared inside a method does not hold its value outside that method.
- Instance and static variables live longer: as long as their object (instance) or their class (static) stays in memory.

> **Mnemonic B-S-I-L-F-D** (Byte, Short, Int, Long, Float, Double) for integral to floating widening order.

> **Quick recall** Java has 8 primitive types; widening is automatic, narrowing requires explicit `(type)` cast. 3 variable categories: local (in a method), instance (per object), static (per class, shared).

### 1.5 Java Operators and Precedence

Operators are symbols that direct the JVM to perform specific mathematical, logical, or bitwise computations. (operator calculation karvata hai)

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

Program: Demonstrating unary increment, bitwise AND, and ternary operator.

```java
public class OperatorDemo {
    public static void main(String[] args) {
        int a = 10, b = 3;
        int pre = ++a;             // Pre-increment: a becomes 11, pre=11
        int post = b++;            // Post-increment: post=3, b becomes 4
        int bit = 5 & 3;           // Bitwise AND: 101 & 011 = 001 (1)
        int max = (a > b)? a: b;  // Ternary operator
        System.out.println("pre=" + pre + ", post=" + post + ", bit=" + bit + ", max=" + max);
    }
}
```

Output:
```
pre=11, post=3, bit=1, max=11
```

The **cast operator** `(type)` is listed by many textbooks as its own operator category, distinct from arithmetic/relational/logical operators — it is the operator form of type casting. See the Data Types topic for the full widening/narrowing rules and hierarchy diagram.

> **Common mistake:** Confusing `&&` (short-circuit logical AND) with `&` (bitwise AND). `&&` stops evaluating if the first condition is false.

> **Quick recall** Pre-increment (`++i`) increments before value use; post-increment (`i++`) uses current value first. Ternary format: `cond? trueVal: falseVal`.

### 1.6 Expressions, Evaluation, and Type Promotion

When mixed data types meet in an expression, Java automatically promotes smaller types to match the largest type in the expression. (badi data type me promotion ho jata hai)

> **Definition:** An **expression** is a combination of variables, constants, operators, and method calls that evaluates to a single value governed by operator precedence and type promotion rules.

Simple example: `int marks = 25; int extmarks = 75; int total = 0; total = marks + extmarks;` → `total` becomes `100`.

**Automatic Type Promotion Rules**:

  - All `byte`, `short`, and `char` values are promoted to `int` during expression evaluation.
  - If one operand is `long`, the entire expression is promoted to `long`.
  - If one operand is `float`, the entire expression is promoted to `float`.
  - If any operand is `double`, the entire result is promoted to `double`.

**Fig 1.15 · Expression Evaluation and Type Promotion Flow**

Diagram labels: float * byte | int / char | double * int | float + int | Result: double

Draw it: three top boxes for sub-expressions promoting to float, int, and double, combining down to a final double result box.

> **Worked Example: Type Promotion Evaluation**

> Given: `byte b=40; char c='a' (ASCII 97); int i=50; float f=5.67f; double d=0.1234;`

> Expression: `(f * b) + (i / c) - (d * 5)`

> Step 1: `f * b` → `5.67f * 40` → `226.8f` (promoted to float)

> Step 2: `i / c` → `50 / 97` → `0` (integer division)

> Step 3: `d * 5` → `0.1234 * 5` → `0.6170` (promoted to double)

> Step 4: `226.8f + 0 - 0.6170` → `226.8 + 0 - 0.6170` → `226.18300305175782`

> Result = 226.18300305175782 (double)

Program: Verifying the worked expression result in Java.

```java
public class ExprDemo {
    public static void main(String[] args) {
        byte b = 40;
        char c = 'a';
        int i = 50;
        float f = 5.67f;
        double d = 0.1234;
        double result = (f * b) + (i / c) - (d * 5);
        System.out.println("Result = " + result);
    }
}
```

Output:
```
Result = 226.18300305175782
```

**Type Conversion vs. Type Casting** — both change a value from one data type to another, but differ in who does the work:

| Basis | Type Conversion | Type Casting |
|---|---|---|
| Performed by | The Java **compiler**, automatically | The **programmer**, manually |
| Direction | Widening (smaller → larger, e.g. `int` → `float`) | Usually narrowing (larger → smaller, e.g. `double` → `int`) |
| Syntax | None needed — happens implicitly | Explicit cast operator: `(type) value` |
| Data loss | Never (safe) | Possible (may truncate/lose precision) |

Type conversion is **automatic** and done by the compiler when the source and target types are compatible; type casting is **manual** and done by the programmer with the cast operator, typically to force a larger/incompatible type into a smaller one.

Program: Chained explicit type casting (`double` → `long` → `int`), each step truncating the decimal part.

```java
public class TypeCastChainDemo {
    public static void main(String[] args) {
        double d = 10.04;
        long L = (long) d;   // explicit narrowing: double -> long
        int i = (int) L;      // explicit narrowing: long -> int
        System.out.println("d value is " + d);
        System.out.println("L value is " + L);
        System.out.println("i value is " + i);
    }
}
```

Output:
```
d value is 10.04
L value is 10
i value is 10
```

> **Quick recall** In expressions, smaller types (byte, short, char) auto-promote to `int`; if any double exists, the entire result becomes `double`. Conversion = compiler, automatic; Casting = programmer, manual `(type)`.

### 1.7 Selection Statements (if, if-else, switch)

Selection statements branch code execution based on conditional true/false decisions or value matching. (conditional decision ke hisaab se rasta chuno)

> **Definition: Selection statements** (decision-making statements) allow a program to choose between different execution paths based on the boolean result of a condition or discrete value match.

- `if` statement: Executes block only if condition evaluates to `true`.
- `if-else` statement: Executes `if` block when `true`, `else` block when `false`.
- `else-if` ladder: Tests multiple conditions sequentially until one evaluates to `true`.
- `switch` statement: Multi-way branch comparing an integer/char/String expression against multiple `case` values. Requires `break` to prevent fall-through.

**Fig 1.16 · Flowchart of if-else selection statement**

Diagram labels: number % 2 == 0? | false | true | Print "Even" | Print "Odd"

Draw it: decision diamond at top with true path going left to Even box and false path going right to Odd box.

**Fig 1.17 · Flowchart of multi-way switch statement branching**

Diagram labels: switch(day) | case 1: "Monday" | case 2: "Tuesday" | default: "Other"

Draw it: top box switch expression splitting into 3 parallel branch paths for case 1, case 2, and default.

Program: Selection using if-else and switch statements.

```java
public class SelectionDemo {
    public static void main(String[] args) {
        int number = 15;
        if (number % 2 == 0) {
            System.out.println(number + " is Even");
        } else {
            System.out.println(number + " is Odd");
        }
        int day = 2;
        switch (day) {
            case 1: System.out.println("Monday"); break;
            case 2: System.out.println("Tuesday"); break;
            default: System.out.println("Other day");
        }
    }
}
```

Output:
```
15 is Odd
Tuesday
```

The **if-else-if ladder** chains conditions top to bottom; the first condition that is `true` runs its block and skips the rest, and a final plain `else` catches every remaining case (grade computation is the classic example).

**Fig 1.18 · If-else-if ladder flowchart (grade calculation, pattern continues for D/E)**

Diagram labels: Start | marks>=90? | Yes | Grade = A | No | marks>=80? | Grade = B | marks>=70? | Grade = C | Grade = F

Draw it: a vertical chain of diamonds, each "No" going down to the next diamond, each "Yes" branching right to a grade box; the last "No" ends at grade F.

Program: Grading using an if-else-if ladder.

```java
public class IfElseDemo {
    public static void main(String[] args) {
        int marks = 76;
        char grade;
        if (marks >= 90) {
            grade = 'A';
        } else if (marks >= 80) {
            grade = 'B';
        } else if (marks >= 70) {
            grade = 'C';
        } else if (marks >= 60) {
            grade = 'D';
        } else if (marks >= 50) {
            grade = 'E';
        } else {
            grade = 'F';
        }
        System.out.println("Grade is " + grade);
    }
}
```

Output:
```
Grade is C
```

| Basis | if-else / ladder | switch |
|---|---|---|
| Tests | Any boolean condition (ranges, multiple variables) | One variable/expression against fixed `int`/`char`/`String` values |
| Readability | Gets messy with many conditions | Cleaner for many discrete values |
| Fall-through | Not applicable | Happens if `break` is missed |
| Best for | Range checks (e.g. `marks>=90`) | Exact-value menus (e.g. day number, choice) |

Program: `switch` over all seven days of the week, with a `default` for invalid input.

```java
public class SwitchDemo {
    public static void main(String[] args) {
        int day = 2;
        switch (day) {
            case 1: System.out.println("Sunday"); break;
            case 2: System.out.println("Monday"); break;
            case 3: System.out.println("Tuesday"); break;
            case 4: System.out.println("Wednesday"); break;
            case 5: System.out.println("Thursday"); break;
            case 6: System.out.println("Friday"); break;
            case 7: System.out.println("Saturday"); break;
            default: System.out.println("Invalid day");
        }
    }
}
```

Output:
```
Monday
```

> **Quick recall** `if-else` evaluates boolean expressions; `switch` matches discrete values. Always add `break` in `switch` cases.

### 1.8 Iteration & Jump Statements (for, while, do-while, break, continue)

Looping statements repeat a block of code until a specified condition becomes false. (jab tak condition true hai, tab tak chalao)

> **Definition: Iteration statements** (loops) repeatedly execute a statement block as long as a loop termination condition remains true.

- `for` loop: Entry-controlled loop ideal when the number of iterations is known in advance (initialization; condition; update).
- `while` loop: Entry-controlled loop that tests condition before executing the loop body.
- `do-while` loop: Exit-controlled loop that executes the body at least once before testing condition.
- **Enhanced for** loop (for-each): Simplifies traversing collections and arrays without manual index tracking. Syntax: `for (Type var: array) {... }`.
- **Labeled for loop**: A `label:` placed before a loop lets a `break` or `continue` inside a NESTED loop target the labelled (usually outer) loop directly, instead of only the innermost one. Syntax: `label: for (init; cond; update) {... }`.
- `break`: Immediately terminates the innermost loop or switch block.
- `continue`: Skips the rest of the current iteration and jumps to the next loop evaluation step.

**Fig 1.19 · Flowchart comparison between while (entry-controlled) and do-while (exit-controlled) loops**

Diagram labels: while Loop (Entry-controlled) | Condition? | Loop Body | do-while Loop (Exit-controlled)

Draw it: left diagram for while (condition top, body bottom), right diagram for do-while (body top, condition bottom).

| Feature | while Loop | do-while Loop |
|---|---|---|
| Control Type | Entry-controlled | Exit-controlled |
| Condition Check | Tested at the beginning | Tested at the end |
| Minimum Executions | 0 times (if condition is false initially) | At least 1 time guaranteed |
| Syntax | `while(cond) {... }` | `do {... } while(cond);` |

Program: Demonstrating for loop, break/continue jump statements, and do-while loop.

```java
public class LoopDemo {
    public static void main(String[] args) {
        int sum = 0;
        for (int i = 1; i <= 5; i++) {
            if (i == 4) continue; // Skip i=4
            sum += i;
        }
        System.out.println("Sum = " + sum);
        int count = 1;
        do {
            System.out.print(count + " ");
            count++;
        } while (count <= 3);
        System.out.println();
    }
}
```

Output:
```
Sum = 11
1 2 3
```

**Jump statements in detail** — `break` and `continue` alter the normal control flow of a loop: `break` immediately jumps to the statement right after the loop (ending it), while `continue` immediately jumps to the next iteration test, skipping only the rest of the current pass.

Program: `break` stops the loop completely once `i` reaches 5.

```java
public class BreakDemo {
    public static void main(String[] args) {
        for (int i = 1; i <= 10; i++) {
            if (i == 5) {
                break;             // terminate the loop when i is 5
            }
            System.out.println(i);
        }
        System.out.println("Loop is over.");
    }
}
```

Output:
```
1
2
3
4
Loop is over.
```

Program: `continue` skips only the even numbers, the loop itself keeps running to 10.

```java
public class ContinueDemo {
    public static void main(String[] args) {
        for (int i = 1; i <= 10; i++) {
            if (i % 2 == 0) {
                continue;          // skip printing when i is even
            }
            System.out.println(i);
        }
    }
}
```

Output:
```
1
3
5
7
9
```

Program: a **labelled** `break outer` exits BOTH the outer and inner `for` loops in one step, the moment `i==2 && j==2`; a plain unlabelled `break` here would only have stopped the inner loop.

```java
public class LabeledLoopDemo {
    public static void main(String[] args) {
        outer:
        for (int i = 1; i <= 3; i++) {
            for (int j = 1; j <= 3; j++) {
                if (i == 2 && j == 2) {
                    break outer;   // exits BOTH loops at once
                }
                System.out.println("i=" + i + ", j=" + j);
            }
        }
        System.out.println("Loop ended");
    }
}
```

Output:
```
i=1, j=1
i=1, j=2
i=1, j=3
i=2, j=1
Loop ended
```

**Classic loop-based programs** — frequent lab/exam programs that use only loops, `if-else`, and operators already covered above. Each extracts digits with the same `while (n > 0) { r = n % 10;...; n = n / 10; }` pattern and finishes with one comparison, so the same flowchart shape applies to both the Palindrome and Armstrong checks below.

**Fig 1.20 · Shared digit-extraction loop pattern (Palindrome checks the reversed number, Armstrong checks the sum of cubes)**

Diagram labels: Start | Read n; temp = n | n > 0? | Yes | r=n%10; n=n/10 | update sum with r | No | Compare | temp with sum

Draw it: Start → read box → diamond "n>0?" → Yes loops back after extracting one digit, No exits to a final compare box.

Program 1: Fibonacci series — each term is the sum of the previous two.

```java
public class Fibonacci {
    public static void main(String[] args) {
        int n1 = 0, n2 = 1, n3, count = 10;
        System.out.print(n1 + " " + n2);
        for (int i = 2; i < count; i++) {
            n3 = n1 + n2;
            System.out.print(" " + n3);
            n1 = n2;
            n2 = n3;
        }
        System.out.println();
    }
}
```

Output:
```
0 1 1 2 3 5 8 13 21 34
```

Program 2: Prime number check — a number is prime if no value from 2 up to (but not including) itself divides it evenly.

```java
public class PrimeNum {
    public static void main(String[] args) {
        int num = 17;
        int flag = 0;
        for (int i = 2; i < num; i++) {
            if (num % i == 0) {
                System.out.println(num + " is not a prime number");
                flag = 1;
                break;
            }
        }
        if (flag == 0) {
            System.out.println(num + " is a prime number");
        }
    }
}
```

Output:
```
17 is a prime number
```

Program 3: Palindrome number check — reverse the digits with a `while` loop and compare the reversed value to the original.

```java
public class PalindromeCheck {
    public static void main(String[] args) {
        int r, sum = 0, temp;
        int n = 454;
        temp = n;
        while (n > 0) {
            r = n % 10;
            sum = (sum * 10) + r;
            n = n / 10;
        }
        if (temp == sum) {
            System.out.println("Palindrome Number");
        } else {
            System.out.println("Not palindrome");
        }
    }
}
```

Output:
```
Palindrome Number
```

Program 4: Factorial using a simple `for` loop — `fact` is multiplied by every integer from 1 to `num`.

```java
public class Factorial {
    public static void main(String[] args) {
        int i, fact = 1;
        int num = 5;
        for (i = 1; i <= num; i++) {
            fact = fact * i;
        }
        System.out.println("Factorial of " + num + " is: " + fact);
    }
}
```

Output:
```
Factorial of 5 is: 120
```

Program 5: Armstrong number check — a 3-digit Armstrong number equals the sum of the cubes of its own digits (1³+5³+3³ = 153).

```java
public class ArmstrongNum {
    public static void main(String[] args) {
        int sum = 0, r, temp;
        int n = 153;
        temp = n;
        while (n > 0) {
            r = n % 10;
            sum = sum + (r * r * r);
            n = n / 10;
        }
        if (temp == sum) {
            System.out.println("Armstrong number");
        } else {
            System.out.println("Not a Armstrong Number");
        }
    }
}
```

Output:
```
Armstrong number
```

> **Quick recall** `while` checks condition first; `do-while` executes body at least once. `break` exits loop, `continue` skips iteration. A labelled `break label;`/`continue label;` targets an outer loop from inside a nested one.

### 1.9 Arrays (1D, 2D, and Jagged Arrays)

An array organizes multiple data items of the same type under a single variable name indexed sequentially. (ek naam ke andar multiple elements rakhna)

> **Definition:** An **array** is a fixed-size, contiguous indexed collection of homogeneous elements stored in contiguous heap memory.

- **1D Array**: Single row of elements accessed by index `arr[i]` (0 to length-1).
- **2D Array**: Array of 1D arrays forming a matrix/table of rows and columns accessed as `arr[r][c]`.
- **Jagged Array**: Multi-dimensional array in which sub-arrays have different lengths.
- **Declaration** only creates a reference, no memory for elements yet: `int marks[];` (or `int[] marks;`).
- **Creation** uses `new` to allocate memory on the heap for the given size: `marks = new int[6];`. Every element is auto-initialised to the type's default value (`0` for `int`, `false` for `boolean`, `null` for object types) until assigned.
- **Declaration + creation together**: `int marks[] = new int[6];`
- **Declaration + initialization** (size is inferred from the value list, `new int[]` is implicit): `int marks[] = {60, 58, 70, 80, 78, 89};`
- **2D array** creation: `int marks[][] = new int[3][6];` allocates 3 rows of 6 columns each; or with an initializer `int marks[][] = {{...}, {...}, {...}};`.

| Advantage | Why |
|---|---|
| Code optimization | One variable holds many values; data is easy to retrieve and sort. |
| Random access | Any element can be read directly by its index, in `O(1)` time. |

Disadvantage - **Size limit**: an array is fixed-size and cannot grow at runtime; when the size must change, the Collection framework (e.g. `ArrayList`) is used instead.

**Fig 1.21 · 1D Array memory structure and zero-based indexing**

Diagram labels: 12 [0] | 45 [1] | 7 [2] | 23 [3] | 89 [4] | 34 [5] | Contiguous Heap Memory Locations (arr.length = 6)

Draw it: horizontal strip of 6 contiguous boxes with values and zero-based indices [0] to [5].

**Fig 1.22 · Memory layout comparison between 2D Regular Array and Jagged Array**

Diagram labels: 2D Matrix Array (2x2) | [0][0]=1 | [0][1]=2 | [1][0]=3 | [1][1]=4 | Jagged Array Layout | row[0] | val 1 | val 2 | row[1] | val 3

Draw it: left diagram 2x2 grid for regular 2D array, right diagram rows with different column lengths for jagged array.

**Fig 1.23 · Four steps from declaring an array reference to accessing its elements**

Diagram labels: Declare | int marks[]; | new | Create | heap block, size 6 | assign | Initialize | marks[0]=60... | Access | marks[i]

Draw it: 4 boxes in a row labelled Declare, Create, Initialize, Access with arrows between them.

Program 1: 1D Array traversing, calculating sum and finding maximum element.

```java
public class Array1DDemo {
    public static void main(String[] args) {
        int[] arr = {12, 45, 7, 23, 89, 34};
        int sum = 0;
        int max = arr[0];
        for (int val: arr) {
            sum += val;
            if (val > max) max = val;
        }
        System.out.println("Sum = " + sum + ", Max = " + max);
    }
}
```

Output:
```
Sum = 210, Max = 89
```

Program 2: 2D Matrix Addition.

```java
public class Array2DDemo {
    public static void main(String[] args) {
        int[][] a = {{1, 2}, {3, 4}};
        int[][] b = {{5, 6}, {7, 8}};
        int[][] sum = new int[2][2];
        for (int i = 0; i < 2; i++) {
            for (int j = 0; j < 2; j++) {
                sum[i][j] = a[i][j] + b[i][j];
                System.out.print(sum[i][j] + " ");
            }
            System.out.println();
        }
    }
}
```

Output:
```
6 8
10 12
```

Program 3: declaring, creating and initializing a 1D array element-by-element, then traversing it with `.length`.

```java
public class SingleDarray {
    public static void main(String[] args) {
        int marks[] = new int[6]; // Declaration
        marks[0] = 60; // Initialization
        marks[1] = 58;
        marks[2] = 70;
        marks[3] = 80;
        marks[4] = 78;
        marks[5] = 89;
        // printing values in array
        for (int i = 0; i < marks.length; i++) {
            System.out.println(marks[i]);
        }
    }
}
```

Output:
```
60
58
70
80
78
89
```

Program 4: declaring, creating and initializing a 2D array (3 rows, 6 columns) element-by-element, then traversing it with a nested loop.

```java
public class TwoDarray {
    public static void main(String[] args) {
        int marks[][] = new int[3][6];
        marks[0][0] = 48; marks[0][1] = 52; marks[0][2] = 63;
        marks[0][3] = 65; marks[0][4] = 66; marks[0][5] = 71;
        marks[1][0] = 67; marks[1][1] = 78; marks[1][2] = 87;
        marks[1][3] = 65; marks[1][4] = 64; marks[1][5] = 76;
        marks[2][0] = 78; marks[2][1] = 67; marks[2][2] = 65;
        marks[2][3] = 77; marks[2][4] = 75; marks[2][5] = 82;
        // printing 2-D array
        for (int i = 0; i < marks.length; i++) {
            for (int j = 0; j < marks[i].length; j++) {
                System.out.print(marks[i][j] + " ");
            }
            System.out.println();
        }
    }
}
```

Output:
```
48 52 63 65 66 71
67 78 87 65 64 76
78 67 65 77 75 82
```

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

A class is the plan of a house; an object is the actual house built from that plan. (class = naksha, object = asli ghar)

> **Definition:** A **class** is a user-defined blueprint that groups data (fields) and behaviour (methods) under one name. An **object** is an instance of a class: a real entity created in memory with the `new` keyword, having its own state (field values) and sharing the class's behaviour.

**Fig 2.1 · One class (blueprint) gives many objects, each with its own data**

Diagram labels: class Student | (roll, name, show()) | Object s1 | 1, Aman | Object s2 | 2, Riya | Object s3 | 3, Kabir

Draw it: one box on top for the class, three boxes below joined to it, write values inside each.

- **Members** of a class: **fields** (variables that store state) and **methods** (functions that act on the state). Constructors and blocks also live inside a class.
- **State + behaviour + identity**: every object has field values (state), methods (behaviour) and its own memory location (identity).
- A class takes **no memory for fields** until an object is created; each object gets its own copy of instance variables.
- **new** does three things: allocates memory on the heap, runs the constructor, returns the reference. (new = memory + constructor + address)
- The **dot operator** (`s1.name`, `s1.show()`) reaches a member through a reference.
- A class body can hold six kinds of members: **data members, methods, constructors, blocks, nested classes and interfaces**. General shape: `class ClassName { // fields // methods }`; an object is then declared as `ClassName obj = new ClassName();`.

**Fig 2.2 · The reference variable lives on the stack; the object it points to lives on the heap**

Diagram labels: Stack (references) | Heap (objects) | s1 | s2 | roll=1, name=Aman | roll=2, name=Riya

Draw it: two tall boxes (Stack, Heap), small boxes s1, s2 in Stack, object boxes in Heap, arrows left to right.

- `Student s1;` only makes a **reference** (value `null`). `s1 = new Student();` makes the **object**.
- `Student s3 = s1;` copies the reference, **not the object**: both names now point to one object (see output line 3 below).
- Unreferenced objects are later removed by the **garbage collector**; Java has no `delete`.

| Class | Object |
|---|---|
| Blueprint / template | Instance of the blueprint |
| Logical entity, declared once | Physical entity, created many times |
| No heap memory for fields | Gets heap memory when created |
| Declared with `class` keyword | Created with `new` keyword |
| Example: `Student` | Example: `s1`, `s2` |

**Access modifiers** decide who can use a member:

| Modifier | Visible in | Typical use |
|---|---|---|
| `private` | Same class only | Hide data (encapsulation) |
| default (no keyword) | Same package only | Package helpers |
| `protected` | Same package + subclasses in other packages | Members meant for children |
| `public` | Everywhere | Methods others must call |

> **Mnemonic Pri-De-Pro-Pub**: Private, Default, Protected, Public, from most closed to most open.

Program: class, objects and a shared reference.

```java
class Student {
    int roll;          // instance variable
    String name;

    void show() {      // method
        System.out.println(roll + ": " + name);
    }
}

public class StudentDemo {
    public static void main(String[] args) {
        Student s1 = new Student();   // object created on heap
        s1.roll = 1;
        s1.name = "Aman";
        Student s2 = new Student();
        s2.roll = 2;
        s2.name = "Riya";
        s1.show();
        s2.show();
        Student s3 = s1;              // s3 refers to the SAME object
        s3.name = "Aman Kumar";
        s1.show();
    }
}
```

Output:
```
1: Aman
2: Riya
1: Aman Kumar
```

> **Common mistake:** `Student s3 = s1;` does NOT make a copy. Changing `s3.name` also changes what `s1` shows, because there is only one object.

**Instance variables vs local variables**: a field declared inside the class body (outside every method) is an **instance variable** — it gets memory only when an object is created with `new`, and every object carries its own copy. A variable declared inside a method is a **local variable** — it gets memory only while that method is running and disappears when the method returns; unlike an instance variable it has **no default value**, so it must be assigned before it is read.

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

```java
class StudentRecord {
    int id = 521;              // instance variable: memory made when new runs
    String name = "Madhu";       // instance variable
}

public class StudentInstanceDemo {
    public static void main(String[] args) {
        StudentRecord s1 = new StudentRecord();
        System.out.println("Your R.No is: " + s1.id);
        System.out.println("Your name is: " + s1.name);
        int age = 30;              // local variable: exists only inside main
        String branch = "CSE";        // local variable
        System.out.println("Your age is: " + age);
        System.out.println("Your branch is: " + branch);
    }
}
```

Output:
```
Your R.No is: 521
Your name is: Madhu
Your age is: 30
Your branch is: CSE
```

> **Quick recall** Class = blueprint, object = instance made by `new`; reference on stack, object on heap. Instance variable = field, memory at object creation; local variable = inside a method, memory at call, no default value.

### 2.2 Array of objects

A shelf with numbered slots, and each slot holds the address of a book. (array me objects nahi, unke address rehte hain)

> **Definition:** An **array of objects** is an array whose every element is a reference to an object of the same class. `Book[] shelf = new Book[3];` creates 3 references (all `null`); each object must then be created separately with `new`.

**Fig 2.4 · Array of objects: each cell stores a reference that points to a separate object**

Diagram labels: objects on the heap | Java, 450 | DBMS, 380 | C++, 300 | shelf | [0] | [1] | [2] | array of references

Draw it: a row of 3 joined cells at the bottom, 3 object boxes on top, one arrow from each cell to its box.

- **Two steps**: (1) create the array of references, (2) create each object with `new`. (pehle khaane, phir saaman)
- Using `shelf[0].title` before step 2 throws **NullPointerException**.
- Useful for **records**: list of students, books, IRCTC passengers on one ticket, etc.
- Loop with `shelf.length` to process all objects.

```java
class Book {
    String title;
    int price;

    Book(String t, int p) {
        title = t;
        price = p;
    }
}

public class ArrayOfObjects {
    public static void main(String[] args) {
        Book[] shelf = new Book[3];          // 3 references, all null
        shelf[0] = new Book("Java", 450);    // now create the objects
        shelf[1] = new Book("DBMS", 380);
        shelf[2] = new Book("C++", 300);
        int total = 0;
        for (int i = 0; i < shelf.length; i++) {
            System.out.println(shelf[i].title + " Rs." + shelf[i].price);
            total = total + shelf[i].price;
        }
        System.out.println("Total = Rs." + total);
    }
}
```

Output:
```
Java Rs.450
DBMS Rs.380
C++ Rs.300
Total = Rs.1130
```

> **Common mistake:** thinking `new Book[3]` creates three books. It creates three empty (`null`) slots only.

> **Quick recall** Array of objects = array of references; create array first, then each object with `new`.

### 2.3 Objects as function arguments and returning objects

Giving a friend a photocopy of your house address: they can repaint your house, but changing the address on their paper does not move your house. (address ki copy jaati hai)

> **Definition:** When an object is passed to a method, Java passes a **copy of the reference** (Java is always **pass-by-value**). The method can change the object's fields through that copy, but reassigning the parameter to a new object does not affect the caller's variable.

**Fig 2.5 · x and b are two references to one object; reassigning b (dashed) leaves x unchanged**

Diagram labels: x (main) | b (method) | Box size=15 | new Box: 999 | change visible | not seen by main

Draw it: boxes x and b on the left, one object box on the right with two arrows into it, a dashed arrow from b to a dashed new box.

- **Modify fields** inside the method (`b.size =...`): the caller sees it, because both references point to the same object.
- **Reassign parameter** (`b = new Box()`): only the local copy changes; caller's `x` still points to the old object.
- Primitives (`int`, `double`) are also passed by value, so a method can never change the caller's primitive variable.
- **Returning an object**: a method can create an object and return its reference (`static Box makeDouble(Box b)`); the object stays alive as long as someone refers to it.

```java
class Box { int size; }

public class PassObject {
    static void grow(Box b) {        // b gets a COPY of the reference
        b.size = b.size + 10;        // same object changed: visible outside
    }
    static void replace(Box b) {
        b = new Box();               // b now points elsewhere: NOT visible
        b.size = 999;
    }
    static Box makeDouble(Box b) {   // method RETURNING an object
        Box r = new Box();
        r.size = b.size * 2;
        return r;
    }
    public static void main(String[] args) {
        Box x = new Box();
        x.size = 5;
        grow(x);    System.out.println("after grow: " + x.size);
        replace(x); System.out.println("after replace: " + x.size);
        Box y = makeDouble(x);
        System.out.println("returned object: " + y.size);
    }
}
```

Output:
```
after grow: 15
after replace: 15
returned object: 30
```

| Inside the method | Effect on caller | Reason |
|---|---|---|
| `b.size = b.size + 10;` | Visible (5 became 15) | Same object is changed |
| `b = new Box();` | Not visible (still 15) | Only the copy of the reference changed |
| `return r;` | Caller receives a new object (30) | Reference is copied back |

> **Common mistake:** saying "Java passes objects by reference". Exact textbook line: Java passes **object references by value**.

> **Quick recall** Copy of reference goes in: field change visible, reassignment invisible; methods can return object references.

### 2.4 Scope resolution operator (and how Java does it)

C++ uses `::` to say "the one that belongs to that class"; Java says the same thing with a dot and the words `this`, `super` or the class name. (Java me:: nahi, dot se kaam chalta hai)

> **Definition:** In C++, the **scope resolution operator** `::` is used to access a global variable hidden by a local one, define member functions outside the class, and reach static members. **Java has no `::` scope resolution operator**; it resolves such names using `this.member`, `ClassName.staticMember` and `super.member`.

**Fig 2.6 · Three ways Java resolves a name instead of the C++:: operator**

Diagram labels: this.value | ClassName.count | static member that belongs to the class | super.value | member of the parent class that the child has hidden

Draw it: three side-by-side boxes titled this., ClassName., super. with one line under each.

- **this**: reference to the current object. Needed when a parameter **shadows** a field: `this.cc = cc;`
- **ClassName.member**: reaches `static` fields and methods, e.g. `Math.sqrt()`, `Child.count`.
- **super**: reaches the parent's version of a hidden field or overridden method: `super.value`, `super.show()`.
- Why Java does not need `::`: there are **no global variables** (everything is inside a class) and method bodies are **always written inside the class**.
- Java 8 did add `::`, but only as a **method reference** (`System.out::println`), not for scope resolution.

| Purpose | C++ | Java |
|---|---|---|
| Global variable hidden by local | `::x` | No globals; use `this.x` for a field |
| Define member function outside class | `void A::show() {...}` | Not allowed; body always inside class |
| Access static member | `A::count` | `A.count` |
| Access base-class member | `Base::show()` | `super.show()` |
| Namespace / package | `std::cout` | `java.util.Scanner` (dot) |

```java
class Parent {
    int value = 100;
}

class Child extends Parent {
    static int count = 7;        // static (class) variable
    int value = 20;              // hides Parent's value

    void show(int value) {       // parameter shadows the field
        System.out.println("local value  = " + value);
        System.out.println("this.value   = " + this.value);
        System.out.println("super.value  = " + super.value);
        System.out.println("Child.count  = " + Child.count);
    }
}

public class ScopeDemo {
    public static void main(String[] args) {
        Child c = new Child();
        c.show(3);
    }
}
```

Output:
```
local value  = 3
this.value   = 20
super.value  = 100
Child.count  = 7
```

> **Common mistake:** writing `ClassName::member` in Java. It is a compile error; use a dot.

> **Quick recall** No:: for scope in Java; use this. (own field), ClassName. (static), super. (parent). Java 8:: = method reference.

### 2.5 Static data members, static methods and static block

A classroom whiteboard: every student has their own notebook, but there is one whiteboard shared by all. (static = sabka ek common copy)

> **Definition:** A **static data member** (class variable) is declared with `static` and has **only one copy shared by all objects** of the class; it is created when the class is loaded. A **static method** belongs to the class and can be called without an object, and a **static block** runs once when the class is loaded.

**Fig 2.7 · Each object has its own name, but all share the single static count**

Diagram labels: v1: name=Aman | v2: name=Riya | v3: name=Kabir | static count = 3 | one shared copy, stored with the class

Draw it: three object boxes on top, one shaded box below labelled static count, three arrows down into it.

- **Shared copy**: change it through any object or the class name, all objects see the new value. Good for counters, rates, constants.
- Access it as **ClassName.var** (preferred), e.g. `Visitor.count`.
- **Static method**: called as `ClassName.method()`; can use static members directly but **cannot use instance variables, `this` or `super`** directly. `main` is static so the JVM can call it without an object.
- **Static block** `static {... }`: runs once when the class is loaded, before any object; used to initialise static data.
- **Instance variable** vs static: instance = one copy per object; static = one copy per class.

**A static field you already use every day**: `System` (package `java.lang`) declares three predefined **static** fields — `in` (keyboard, standard input stream), `out` (monitor, standard output stream) and `err` (monitor, standard error stream). That is exactly why `System.out.println(...)` works in every program without ever creating an object of `System`: `out` is reached as `ClassName.member`, the same rule as `Visitor.count` above.

**Fig 2.8 · Three predefined static fields of the System class, all reached as ClassName.member**

Diagram labels: System.in | standard input stream (keyboard) | System.out | standard output stream (monitor) | System.err | standard error stream (monitor)

Draw it: three side-by-side boxes labelled System.in, System.out, System.err with one line under each.

```java
public class SystemStaticDemo {
    public static void main(String[] args) {
        System.out.println("out is a static field of the System class");
        java.io.PrintStream p1 = System.out;   // read the static field
        java.io.PrintStream p2 = System.out;   // read it again
        System.out.println("p1 == p2? " + (p1 == p2));
    }
}
```

Output:
```
out is a static field of the System class
p1 == p2? true
```

> **Common mistake:** thinking `System.out` is a method call by itself. `out` is a static **field** (of type `PrintStream`); `.println(...)` is the method being called ON that field. `p1 == p2` is `true` because both read the SAME shared static field, not two separate copies.

| Instance variable | Static variable |
|---|---|
| One copy per object | One copy per class |
| Created when object is created | Created when class is loaded |
| Accessed by `obj.var` | Accessed by `ClassName.var` |
| Example: student name | Example: total students |

Program: object counter using a static variable, static block and static method.

```java
class Visitor {
    static int count;            // ONE shared copy for all objects
    String name;                 // separate copy in each object

    static {                     // static block: runs once, when class loads
        count = 0;
        System.out.println("static block ran");
    }
    Visitor(String n) {
        name = n;
        count++;                 // every new object updates the shared copy
    }
    static void report() {       // static method: called without an object
        System.out.println("Visitors so far = " + count);
    }
}

public class CounterDemo {
    public static void main(String[] args) {
        new Visitor("Aman");
        new Visitor("Riya");
        new Visitor("Kabir");
        Visitor.report();
    }
}
```

Output:
```
static block ran
Visitors so far = 3
```

> **Mnemonic V-M-B**: static can be applied to Variables, Methods and Blocks (and also nested classes).

> **Common mistake:** using an instance field inside `main` directly. A static method has no `this`, so create an object first.

> **Quick recall** static = belongs to class, one shared copy; static block runs once at class loading; static method has no this. System.in/out/err are static fields of System — proof you already use static members daily.

### 2.6 Methods and method overloading

A method is a labelled job a class knows how to do; call it by name and it does that job, as many times as you like. (kaam ka naam do, jab chaho bulao)

> **Definition:** A **method** is a named block of statements, grouped together to perform one task, declared inside a class. **Method overloading** is having two or more methods in the same class with the **same name** but a **different parameter list** (number, type or order of parameters).

**Fig 2.9 · Anatomy of a method declaration**

Diagram labels: modifiers | public, static... | return type | void or a type | name(parameters) | { body }

Draw it: four boxes in a row — modifiers, return type, name(parameters), body — joined by arrows.

- **modifiers** (optional): access level (`public`, `private`,...) plus keywords like `static`.
- **return type**: `void` if the method returns nothing, otherwise the type of value it sends back with `return`.
- **method name**: a valid identifier, by convention starting with a lower-case letter.
- **parameter list**: the values the caller passes in, listed in parentheses after the name; can be empty.
- **method body**: the statements between `{ }` that do the work.
- Java has no free-standing functions: every method is declared **inside some class**.
- Two kinds by how they are called: an **instance method** needs an object (`obj.method()`) and may use instance variables; a **class (static) method** is called on the class itself (`ClassName.method()`) and cannot use instance variables unless it creates an object first.

**Fig 2.10 · Instance method vs class (static) method: who you call it through**

Diagram labels: Instance method | Called through an object: | obj.method() |. Can read/change instance variables directly. | Class (static) method | Called through the class: | ClassName.method() |. No instance variables without an object.

Draw it: two side-by-side boxes, left "Instance method: obj.method()", right "Class method: ClassName.method()".

| Method with a return type | void method |
|---|---|
| Ends with `return value;` | No `return value;` needed (a bare `return;` is allowed to exit early) |
| Call site can use the result: `int m = maxFunction(a, b);` | Call site just calls it: `grade(marks);` |
| Example below: `maxFunction` | Example below: `grade` |

Class-notes example — a method that **returns a value**, called without an object because it is `static`:

```java
public class MaxNumber {
    public static void main(String[] args) {
        int a = 56, b = 51;                    // hard-coded (notes read these from the keyboard)
        int maxc = maxFunction(a, b);         // static method called directly: no object needed
        System.out.println("Maximum Number is = " + maxc);
    }
    public static int maxFunction(int n1, int n2) {
        int max;
        if (n1 > n2)
            max = n1;
        else
            max = n2;
        return max;
    }
}
```

Output:
```
Maximum Number is = 56
```

> **Common mistake:** the notebook calls `MaxFunction(a, b)` but defines `maxFunction` — Java is case-sensitive, so the two names are different methods and `javac` reports "cannot find symbol: method MaxFunction(int,int)". The notebook's method body also mixes two different variable names, `man` and `max`, assigning one and returning the other, which separately fails as "cannot find symbol: variable max". Fixed above: the call matches `maxFunction` exactly, and only `max` is used throughout.

Class-notes example — a `void` method, also called without an object:

```java
public class Grade {
    public static void main(String[] args) {
        int marks = 92;              // hard-coded (notes read this from the keyboard)
        grade(marks);
    }
    public static void grade(int m) {   // void: nothing is returned
        if (m >= 90)
            System.out.println("Grade A");
        else if (m >= 70)
            System.out.println("Grade B");
        else if (m >= 50)
            System.out.println("Grade C");
        else
            System.out.println("Grade D");
    }
}
```

Output:
```
Grade A
```

Class-notes example — calling an **instance** method, which needs an object:

```java
public class Calc {
    public static void main(String[] args) {
        Calc obj = new Calc();          // object creation for class Calc
        int x = 20, y = 5;             // hard-coded (notes read these from the keyboard)
        obj.sum(x, y);                  // instance method: needs the object "obj"
        obj.sub(x, y);
    }
    void sum(int a, int b) {
        System.out.println("Sum is: " + (a + b));
    }
    void sub(int a, int b) {
        System.out.println("Sub is: " + (a - b));
    }
}
```

Output:
```
Sum is: 25
Sub is: 15
```

**(b) Method overloading**: a class can have several methods with the same name, as long as their parameter lists differ. The compiler matches each call to the correct one by counting and typing the arguments, before the program ever runs. This is **different from method overriding** (same name, **same** parameter list, in a parent/child pair, resolved while the program runs) — see 2.10 Polymorphism.

**Fig 2.11 · Two ways to overload sum(): change the type of the parameters, or change how many there are**

Diagram labels: sum() overloaded | By changing TYPE | sum(int,int) | sum(float,float) | By changing COUNT | sum(int,int,int)

Draw it: root "sum() overloaded", two branches "By changing TYPE" and "By changing COUNT", two leaves under each.

- **Overloading by changing the data type** of the arguments: `sum(int, int)` and `sum(float, float)`.
- **Overloading by changing the number** of arguments: `sum(int, int)` and `sum(int, int, int)`.
- Java matches the **name first**, then the **number and type** of arguments, to pick the right overload.
- **Return type alone** cannot overload a method: `int f()` and `double f()` together are a compile error.

```java
public class Calculate {
    void sum(int a, int b) {              // version 1: two ints
        System.out.println("sum is: " + (a + b));
    }
    void sum(float a, float b) {          // version 2: two floats (overloaded by TYPE)
        System.out.println("sum is: " + (a + b));
    }
    public static void main(String[] args) {
        Calculate cal = new Calculate();
        cal.sum(8, 5);           // sum(int, int) is called
        cal.sum(4.6f, 3.8f);     // sum(float, float) is called
    }
}
```

Output:
```
sum is: 13
sum is: 8.4
```

```java
public class Calsum {
    void sum(int a, int b) {                // version 1: 2 parameters
        System.out.println(a + b);
    }
    void sum(int a, int b, int c) {         // version 2: 3 parameters (overloaded by COUNT)
        System.out.println(a + b + c);
    }
    public static void main(String[] args) {
        Calsum obj = new Calsum();
        obj.sum(10, 10, 10);     // sum() with 3 parameters
        obj.sum(20, 20);         // sum() with 2 parameters
    }
}
```

Output:
```
30
40
```

> **Mnemonic** overload by **T-C**: Type of arguments, Count of arguments (name and return type never decide it).

> **Quick recall** Method = modifiers + return type + name(parameters) + body; instance method needs an object, static method does not. Overloading = same name, different parameter list, matched by the compiler; different from overriding (2.10).

### 2.7 Constructors and their types

A constructor is the setup step that runs automatically the moment an object is born, like filling a form while opening a bank account. (object bante hi apne aap chalta hai)

> **Definition:** A **constructor** is a special member of a class that has the **same name as the class**, has **no return type** (not even `void`), and is called automatically by `new` to initialise a newly created object.

**Fig 2.12 · Types of constructors in Java**

Diagram labels: Constructors | Default | (added by compiler) | No-arg | (written by us) | Parameterized | Copy | (user-written)

Draw it: root box Constructors with four boxes under it.

- **Default constructor**: if a class has **no** constructor, the compiler adds one with no parameters; fields get default values (0, `null`, `false`). It disappears as soon as you write any constructor.
- **No-arg constructor**: written by the programmer with no parameters, to set fixed starting values.
- **Parameterized constructor**: takes arguments, so each object can start with different values: `new Point(3, 4)`.
- **Copy constructor**: takes an object of the same class and copies its fields: `Point(Point p)`. Java does not provide it automatically (unlike C++); we write it ourselves.
- **Constructor overloading**: several constructors in one class that differ in parameter list; `new` picks the matching one.

> **Textbook variation:** some books call the programmer-written no-arg constructor the "default constructor" too. Strictly, the default constructor is the one the compiler supplies.

```java
class Point {
    int x, y;
    Point() { x = 0; y = 0; }    // no-arg constructor
    Point(int a, int b) {        // parameterized constructor (overloaded)
        x = a; y = b;
    }
    Point(Point p) {             // copy constructor (we write it ourselves)
        x = p.x; y = p.y;
    }
    void show(String label) {
        System.out.println(label + " = (" + x + ", " + y + ")");
    }
}

class Empty { int n; }           // no constructor: compiler adds default one

public class ConstructorTypes {
    public static void main(String[] args) {
        Point p1 = new Point();         p1.show("p1");
        Point p2 = new Point(3, 4);     p2.show("p2");
        Point p3 = new Point(p2);       p3.show("p3 (copy of p2)");
        System.out.println("Empty n = " + new Empty().n);
    }
}
```

Output:
```
p1 = (0, 0)
p2 = (3, 4)
p3 (copy of p2) = (3, 4)
Empty n = 0
```

**Class-notes example — default constructor:** a constructor with no parameters supplies default values and announces itself when the object is built.

```java
public class DefaultConstr {
    DefaultConstr() {                // constructor method: same name as class
        System.out.println("Default Constructor method called.");
    }
    public static void main(String[] args) {
        DefaultConstr dc = new DefaultConstr();    // constructor runs automatically here
    }
}
```

Output:
```
Default Constructor method called.
```

**Class-notes example — parameterized constructor:** different values passed in at `new` time give each object its own data.

```java
public class Students {
    int id;
    String name;

    Students(int i, String n) {      // parameterized constructor
        id = i;
        name = n;
    }
    void display() {
        System.out.println(id + " " + name);
    }
    public static void main(String[] args) {
        Students s1 = new Students(521, "Madhu");
        Students s2 = new Students(512, "Hari");
        s1.display();
        s2.display();
    }
}
```

Output:
```
521 Madhu
512 Hari
```

**Constructor chaining**: one constructor calling another. `this(...)` calls another constructor of the **same** class; `super(...)` calls the **parent** constructor. Either must be the first statement, so a constructor can use only one of them. If neither is written, the compiler inserts `super()`, so the parent part is always built first.

**Fig 2.13 · Constructor chaining: calls go down to the parent, bodies finish from parent back to child**

Diagram labels: new Employee() | Employee() calls this(25000) | Employee(int) calls super() | Person() body runs | Employee(int) body runs | Employee() body runs | Object ready

Draw it: vertical flowchart of 7 boxes, ovals at start and end, shade the Person() box.

```java
class Person {
    Person() {
        System.out.println("1. Person() runs first");
    }
}

class Employee extends Person {
    int salary;

    Employee() {
        this(25000);             // this(): calls another constructor of SAME class
        System.out.println("3. Employee() finishes last");
    }
    Employee(int s) {
        super();                 // super(): calls parent constructor, must be 1st line
        salary = s;
        System.out.println("2. Employee(int) salary = " + salary);
    }
}

public class ChainDemo {
    public static void main(String[] args) {
        new Employee();
    }
}
```

Output:
```
1. Person() runs first
2. Employee(int) salary = 25000
3. Employee() finishes last
```

**Class-notes example — constructor overloading:** two constructors with a different number of parameters; `new` matches by the argument list, exactly like method overloading.

**Fig 2.14 · Constructor overloading: each call is matched to the constructor whose parameter list fits**

Diagram labels: Sum(...) overloaded | Sum(int, int) | new Sum(10, 11) | Sum(int, int, int) | new Sum(10, 20, 30)

Draw it: root box "Sum(...) overloaded", two boxes below it, one per constructor with its matching call written under it.

```java
public class Sum {
    int a, b, c;

    Sum(int x, int y) {                // constructor with 2 parameters
        a = x;
        b = y;
    }
    Sum(int x, int y, int z) {         // constructor with 3 parameters (overloaded)
        a = x;
        b = y;
        c = z;
    }
    void display() {
        System.out.println("Sum is " + (a + b + c));
    }
    public static void main(String[] args) {
        Sum s1 = new Sum(10, 11);          // matches the 2-parameter constructor
        Sum s2 = new Sum(10, 20, 30);      // matches the 3-parameter constructor
        s1.display();
        s2.display();
    }
}
```

Output:
```
Sum is 21
Sum is 60
```

> **Common mistake:** forgetting that an unset field still compiles. In `Sum s1 = new Sum(10, 11)`, field `c` is never assigned by the 2-parameter constructor, so it keeps its default value `0` — that is why `10 + 11 + 0 = 21`, not an error.

**Rules of constructors**

- Name must be **exactly the class name**; no return type.
- Cannot be `static`, `final` or `abstract`; access modifiers are allowed (a `private` constructor blocks outside object creation).
- `this()` or `super()` must be the **first statement**; not both.
- Constructors are **not inherited**, so they cannot be overridden, but they can be overloaded.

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

A child inherits the family surname and property, and can add things of its own. (baap ka sab bete ko milta hai, beta apna bhi jod sakta hai)

> **Definition: Inheritance** is the mechanism by which one class (subclass / child) acquires the fields and methods of another class (superclass / parent) using the `extends` keyword. It represents an **IS-A** relationship and provides code reusability.

**Fig 2.15 · Dog extends Animal: Dog IS-A Animal (arrow points from child to parent)**

Diagram labels: Dog | subclass / child | extends (IS-A) | Animal | superclass / parent

Draw it: two boxes, arrow from child to parent, write "extends" on the arrow.

- Syntax: `class Child extends Parent {... }`. A class can extend **only one** class.
- **Reusability**: write common code once in the parent; children reuse it. (code dobara nahi likhna)
- **IS-A test**: "Dog is an Animal" makes sense, so inheritance fits.
- Child inherits non-private members; **private** members and **constructors** are not inherited.
- Every class that extends nothing implicitly extends **java.lang.Object**, the root of all classes.
- A `final` class (e.g. `String`) cannot be extended.

**The super keyword** has three uses:

| Use | Syntax | Purpose |
|---|---|---|
| Parent's variable | `super.value` | When child has a field with the same name |
| Parent's method | `super.show()` | Call parent version of an overridden method |
| Parent's constructor | `super(args)` | Initialise parent part; first line of child constructor |

> **Mnemonic** super **V-M-C**: Variable, Method, Constructor.

```java
class Animal {                   // parent (super) class
    String name = "Animal";
    void eat() {
        System.out.println(name + " is eating");
    }
}

class Dog extends Animal {       // child (sub) class: Dog IS-A Animal
    Dog() {
        name = "Tommy";          // inherited field
    }
    void bark() {
        System.out.println(name + " is barking");
    }
}

public class SingleInherit {
    public static void main(String[] args) {
        Dog d = new Dog();
        d.eat();                 // inherited method
        d.bark();                // own method
    }
}
```

Output:
```
Tommy is eating
Tommy is barking
```

A child gets every **non-private** member of the parent automatically, with no re-typing. The class notes' own single-inheritance example shows this with a field instead of a method:

```java
class Employee {
    int salary = 4000;
}

class Programmer extends Employee {
    int bonus = 1000;

    public static void main(String[] args) {
        Programmer p = new Programmer();
        System.out.println("Programmer salary is: " + p.salary);  // salary: inherited, not redeclared
        System.out.println("Bonus of programmer is: " + p.bonus);
    }
}
```

Output:
```
Programmer salary is: 4000
Bonus of programmer is: 1000
```

**Fig 2.16 · What a child actually receives from the parent: everything except private members and constructors**

Diagram labels: Parent class | Child class | p.salary | above)

Draw it: two boxes side by side, Parent and Child, list what crosses over between them.

> **Common mistake:** thinking a private field is "inherited but hidden, reachable somehow". It is not reachable from the child class at all, not even indirectly, unless the parent itself exposes it through a public/protected method.

> **Quick recall** extends = inheritance = IS-A; super reaches parent's variable, method, constructor; Object is the root class.

### 2.9 Types of inheritance

Family trees come in shapes: a straight line, a ladder, one parent with many children, or a child with two parents. (shape dekh ke type pehchano)

> **Definition:** Based on how classes are connected, inheritance is of five types: **single, multilevel, hierarchical, multiple and hybrid**. With classes Java supports only the first three; multiple and hybrid inheritance are achieved through **interfaces**.

In the figures below, an arrow points from child to parent. Solid arrow = `extends`, dashed arrow = `implements`.

**Fig 2.17 · Single inheritance: one child, one parent**

Diagram labels: Animal | Dog

Draw it: two boxes one above the other, arrow up.

**Fig 2.18 · Multilevel inheritance: a chain, grandparent to parent to child**

Diagram labels: Vehicle | Car | ElectricCar

Draw it: three boxes in a column, arrows up between them.

```java
class Vehicle {
    void start() { System.out.println("Vehicle starts"); }
}

class Car extends Vehicle {              // level 1
    void drive() { System.out.println("Car drives"); }
}

class ElectricCar extends Car {          // level 2
    void charge() { System.out.println("ElectricCar charges"); }
}

public class MultilevelDemo {
    public static void main(String[] args) {
        ElectricCar e = new ElectricCar();
        e.start();     // from grandparent
        e.drive();     // from parent
        e.charge();    // its own
    }
}
```

Output:
```
Vehicle starts
Car drives
ElectricCar charges
```

**Fig 2.19 · Hierarchical inheritance: many children of one parent**

Diagram labels: Account | Savings | Current

Draw it: one box on top, two boxes below, both arrows up to the top box.

```java
class Account {
    void info() { System.out.println("Bank account"); }
}

class Savings extends Account {          // child 1
    void rate() { System.out.println("Savings: interest 4%"); }
}

class Current extends Account {          // child 2 of the SAME parent
    void rate() { System.out.println("Current: no interest"); }
}

public class HierarchicalDemo {
    public static void main(String[] args) {
        Savings s = new Savings();
        Current c = new Current();
        s.info(); s.rate();
        c.info(); c.rate();
    }
}
```

Output:
```
Bank account
Savings: interest 4%
Bank account
Current: no interest
```

**Fig 2.20 · Multiple inheritance: one child, two parents (in Java only through interfaces)**

Diagram labels: Camera | MusicPlayer | Smartphone

Draw it: two boxes on top, one box below, dashed arrows up to both.

**Fig 2.21 · Hybrid inheritance: hierarchical on top plus multiple at the bottom**

Diagram labels: A | B (interface) | C (interface) | D (class)

Draw it: a diamond of four boxes A, B, C, D; top arrows solid, bottom arrows dashed.

**Why multiple inheritance with classes is not supported: the diamond problem**

**Fig 2.22 · Diamond problem: D gets two different show() methods and the call becomes ambiguous**

Diagram labels: A: show() | B: show() v1 | C: show() v2 | D: which show()?

Draw it: same diamond as Fig 2.21, write show() in each box and a question mark in D.

- If `class D extends B, C` were allowed and both override `show()`, then `new D().show()` would be **ambiguous**. (kaunsa show chalega? confusion)
- To keep the language **simple and unambiguous**, Java allows only one superclass: `extends B, C` is a compile error.
- Interfaces avoid this because a class writes the method body itself; if two interfaces give the same `default` method, the class **must override** it.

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

Four lock levels on a member: only me, only my colony, my family anywhere, or everyone. (kitna khula rakhna hai, modifier decide karta hai)

> **Definition:** An **access modifier** fixes the accessibility (scope) of a class, field, method or constructor. Java has four: **private**, **default** (no keyword written), **protected** and **public**, from most to least restrictive.

**Fig 2.23 · Access modifiers, narrowest to widest: private inside default inside protected inside public**

Diagram labels: public: everywhere | protected: package + subclass elsewhere | default: same package only | private: same class only

Draw it: four nested rectangles, each ~35px bigger on every side; label each in the gap above the next one; shade the innermost.

- **private**: usable only inside the **same class**. Used to hide data (encapsulation).
- **default** (write nothing): usable anywhere in the **same package**, but not outside it, not even by a subclass in another package.
- **protected**: usable in the same package, and in a **subclass in a different package**, but only through inheritance.
- **public**: usable **everywhere**, the widest scope.
- `private` and `protected` can be applied to a data member, method or constructor. They **cannot be applied to a top-level class**; a top-level class is only default or public.

| Modifier | Within class | Within package | Outside package, by subclass | Outside package |
|---|---|---|---|---|
| private | Y | N | N | N |
| default | Y | Y | N | N |
| protected | Y | Y | Y | N |
| public | Y | Y | Y | Y |

> **Mnemonic** widening scope **C-P-S-E**: Class only (private) → Package (default) → Subclass elsewhere too (protected) → Everyone (public).

**(a) private** is not accessible outside its own class, not even from code that holds an object of it:

```java
class A {
    private int data = 40;

    private void msg() {
        System.out.println("Hello Java");
    }
}

public class Simple {
    public static void main(String[] args) {
        A obj = new A();
        System.out.println(obj.data);
        obj.msg();
    }
}
```

**Compile error (real javac message):**

Output:
```
Simple.java:12: error: data has private access in A
        System.out.println(obj.data);
                              ^
Simple.java:13: error: msg() has private access in A
        obj.msg();
           ^
2 errors
```

> **Common mistake:** the notes write this line as `System.out.println(" obj.data);`; a stray quote before `obj` leaves the string unterminated, so javac stops at "unclosed string literal" and never even reaches the private-access lesson. Removing the extra quote (`System.out.println(obj.data);`, as above) gives the two real private-access errors that this example is actually meant to teach.

**(b) default**: two classes with no `package` line sit in the same (unnamed) package, so default access already works between them:

```java
class Adef {
    void msg() {
        System.out.println("Hello");
    }
}

public class DefaultDemo {
    public static void main(String args[]) {
        Adef obj = new Adef();
        obj.msg();
    }
}
```

Output:
```
Hello
```

Move `Adef` into its own package and reach it from a different package, and default access fails even with an import:

Save `Adef.java` inside a folder named `pack1`:

```java
package pack1;
class Adef {
    void msg() {
        System.out.println("Hello");
    }
}
```

Save `Bdef.java` inside a folder named `pack2`:

```java
package pack2;
import pack1.Adef;
class Bdef {
    public static void main(String args[]) {
        Adef obj = new Adef();
        obj.msg();
    }
}
```

**Compile error (real javac message)** for `javac -d. pack1\Adef.java` then `javac -d. pack2\Bdef.java`:

Output:
```
pack2\Bdef.java:2: error: Adef is not public in pack1; cannot be accessed from outside package
import pack1.Adef;
            ^
pack2\Bdef.java:5: error: Adef is not public in pack1; cannot be accessed from outside package
        Adef obj = new Adef();
        ^
pack2\Bdef.java:5: error: Adef is not public in pack1; cannot be accessed from outside package
        Adef obj = new Adef();
                       ^
3 errors
```

> **Common mistake:** the notes write the import as `import pack.*;` while the package actually declared is `pack1`; that typo alone gives "package pack does not exist". Fixing the package name is not enough to make it work: `Adef` is default-access, so it stays invisible outside `pack1` no matter how it is imported. The real, intended error is the "not public in pack1" message above.

**(c) protected** is not usable from an unrelated class in another package, but is usable from a **subclass** in another package:

Save `ProtectA.java` inside a folder named `pack`:

```java
package pack;
public class ProtectA {
    protected void msg() {
        System.out.println("Hello");
    }
}
```

Save `ProtectB.java` inside a folder named `mypack`:

```java
package mypack;
import pack.*;
class ProtectB extends ProtectA {
    public static void main(String args[]) {
        ProtectB obj = new ProtectB();
        obj.msg();
    }
}
```

Output:
```
javac -d. pack\ProtectA.java
javac -d. mypack\ProtectB.java
java mypack.ProtectB

Hello
```

**(d) public** is the widest scope: usable from any package with a plain import:

Save `X.java` inside a folder named `pack`:

```java
package pack;
public class X {
    public void msg() {
        System.out.println("Hello");
    }
}
```

Save `Y.java` inside a folder named `mypack`:

```java
package mypack;
import pack.X;
class Y {
    public static void main(String args[]) {
        X obj = new X();
        obj.msg();
    }
}
```

Output:
```
javac -d. pack\X.java
javac -d. mypack\Y.java
java mypack.Y

Hello
```

> **Quick recall** private < default < protected < public, in scope; only default/public may sit on a top-level class; protected reaches another package only through a subclass.

### 2.11 The super keyword

"super" is how a child calls back to its parent's house when its own copy of something is in the way. (khud ka hone par bhi, parent wala chahiye to super lagao)

> **Definition: super** is a reference to the immediate parent class. It is used to access a field of the parent that the child has hidden, to call a method of the parent that the child has overridden, and to invoke a constructor of the parent.

**Fig 2.24 · A Bike object actually keeps both copies of speed; plain "speed" resolves to the child's own, "super.speed" reaches down to the hidden parent copy**

Diagram labels: speed = 100 (own) | speed = 50 (parent) | speed | super.speed

Draw it: two boxes stacked (own speed on top, parent speed below), an arrow labelled "speed" into the top one and "super.speed" into the bottom one.

- **super.variable**: reaches the parent's field when the child has declared a field with the **same name** (field hiding, not overriding — fields are never overridden in Java).
- **super.method()**: calls the parent's version of a method the child has **overridden**.
- **super(args)**: calls a constructor of the parent class; it must be the **first statement** of the child's constructor.
- super always means the **immediate** parent, even in a longer chain (grandparent members need the parent to relay them).

> **Mnemonic** super **V-M-C**: Variable, Method, Constructor.

(a) Accessing the parent's variable and calling the parent's method:

```java
class Vehicle {
    int speed = 50;

    void message() {
        System.out.println("Welcome to Vehicle class");
    }
}

class Bike extends Vehicle {
    int speed = 100;               // hides Vehicle's speed, does not delete it

    void message() {                // overrides Vehicle's message()
        System.out.println("Welcome to Bike class");
    }

    void display() {
        System.out.println("Bike speed is: " + speed);              // own field
        System.out.println("Vehicle avg speed is: " + super.speed);  // parent field
        message();               // invoke local (overriding) method
        super.message();         // invoke parent method
    }
}

public class SuperFieldMethod {
    public static void main(String[] args) {
        Bike b = new Bike();
        b.display();
    }
}
```

Output:
```
Bike speed is: 100
Vehicle avg speed is: 50
Welcome to Bike class
Welcome to Vehicle class
```

| Call inside display() | Resolves to |
|---|---|
| `speed` | Bike's own field (100) — the compile-time type decides field access |
| `super.speed` | Vehicle's hidden field (50) |
| `message()` | Bike's overriding version (dynamic dispatch) |
| `super.message()` | Vehicle's original version, forced |

(b) Invoking the parent's constructor with `super()`:

**Fig 2.25 · super() hands control to the parent constructor first; the child's own body finishes only after the parent's is done**

Diagram labels: new Car() | Car() calls super() | Vehicle() body runs → "Vehicle is created" | Car() body resumes → "Car is created" | Object ready

Draw it: a vertical flowchart of 5 boxes, ovals at start/end, shade the "Vehicle() body runs" box.

```java
class Vehicle {
    Vehicle() {
        System.out.println("Vehicle is created");
    }
}

public class Car extends Vehicle {
    Car() {
        super();                  // invoke parent class constructor; must be first line
        System.out.println("Car is created");
    }

    public static void main(String[] args) {
        Car c = new Car();
    }
}
```

Output:
```
Vehicle is created
Car is created
```

> **Common mistake:** forgetting that `super()` (or `this()`) must be the very first statement of a constructor. Even without writing it, the compiler silently inserts a no-argument `super()` as the first line, which is why the parent always finishes constructing before the child's own body runs.

> **Quick recall** super.field → parent's hidden field; super.method() → parent's overridden method; super(args) → parent's constructor, must be first line.

### 2.12 The final keyword

"final" is Java's way of saying "this is locked, do not touch." (ek baar final, phir badlega nahi)

> **Definition: final** is a non-access modifier used to restrict the user. It can be applied to a **variable** (its value cannot be changed once initialised), a **method** (it cannot be overridden by a subclass) or a **class** (it cannot be extended/inherited by any class).

**Fig 2.26 · The three places final can appear and what each one locks**

Diagram labels: final variable | value fixed after initialisation — behaves like a constant | final method | body fixed — a subclass cannot override it | final class | class fixed — no subclass, cannot be extended

Draw it: three boxes in a row, shade all three, one line of text under each.

- **final variable**: usually written in `UPPER_CASE` by convention (it is a constant); must be given a value either at declaration or in the constructor, and never re-assigned after that.
- **final method**: can still be **inherited and called** normally by a subclass — only **overriding** it is blocked.
- **final class**: its methods can still be called and its objects created as usual — only being the **parent of another class** is blocked. `String` is a well-known final class.
- A `final` variable that is **not** given a value at declaration (given one later, exactly once, e.g. in every constructor) is sometimes called a **blank final** variable; the notes for this unit do not go into that case.

| Applied to | What it prevents | Still allowed |
|---|---|---|
| Variable | Re-assigning the value after it is initialised | Reading the value anywhere it is visible |
| Method | A subclass overriding it (same signature, own body) | A subclass inheriting it and calling it as-is |
| Class | Any other class extending it (`extends`) | Creating objects of it, calling its methods |

> **Mnemonic** final **V-M-C**: stops a Value from changing, a Method from being overridden, a Class from being extended.

**(a) final variable** — the class notes' own Bike-style example, a speed limit that must not change:

```java
class Glamour {
    final int speedLimit = 100;   // final variable

    void run() {
        speedLimit = 400;
    }

    public static void main(String[] args) {
        Glamour obj = new Glamour();
        obj.run();
    }
}
```

**Compile error (real javac message):**

Output:
```
Glamour.java:5: error: cannot assign a value to final variable speedLimit
        speedLimit = 400;
        ^
1 error
```

> **Common mistake:** the notes declare the field `speedLimit` (capital L) but the re-assignment line reads `Speedlimit = 400;` (capital S, lowercase l) — a different, undeclared identifier. Java is case-sensitive, so javac never even reaches the final-variable rule; it stops one step earlier with "cannot find symbol: variable Speedlimit". Using the **same** spelling everywhere (as above) gives the error the example is actually meant to teach: "cannot assign a value to final variable speedLimit".

A final variable is perfectly usable — only re-assignment is blocked; reading it works exactly like any other field:

```java
class Bike3 {
    final int SPEED_LIMIT = 90;   // final variable used as a constant

    void show() {
        System.out.println("Speed limit is: " + SPEED_LIMIT);
    }
}

public class FinalConstDemo {
    public static void main(String[] args) {
        Bike3 b = new Bike3();
        b.show();                 // read is fine; only re-assignment is blocked
    }
}
```

Output:
```
Speed limit is: 90
```

**(b) final method** — the class notes' Bike/Hero example, a run() that must not be overridden:

```java
class Bike {
    final void run() {                 // final method
        System.out.println("running");
    }
}

class Hero extends Bike {
    void run() {                       // attempting to override a final method
        System.out.println("running safely with 60mph");
    }

    public static void main(String[] args) {
        Hero obj = new Hero();
        obj.run();
    }
}
```

**Compile error (real javac message):**

Output:
```
Hero.java:8: error: run() in Hero cannot override run() in Bike
    void run() {
         ^
  overridden method is final
1 error
```

**(c) final class** — the class notes' Bike/Honda example, a class that must not be extended:

```java
final class Bike {                     // final class
    void run() {
        System.out.println("running safely with 60kmph");
    }
}

class Honda extends Bike {             // attempting to inherit a final class
    public static void main(String[] args) {
        Honda obj = new Honda();
        obj.run();
    }
}
```

**Compile error (real javac message):**

Output:
```
Honda.java:7: error: cannot inherit from final Bike
class Honda extends Bike {
                    ^
1 error
```

**Fig 2.27 · A final class blocks inheritance at compile time, before the program can even build**

Diagram labels: final class Bike | class Honda extends Bike | javac: cannot inherit from final Bike | Compile stops here

Draw it: a vertical flowchart of 4 boxes, ovals at start/end, shade the "cannot inherit" box.

> **Quick recall** final on a variable = constant (no re-assign); final on a method = no overriding; final on a class = no extending; in all three cases, normal use (read / call / instantiate) still works.

### 2.13 Containership (composition, HAS-A)

A bike is not an engine, but a bike has an engine inside it. (IS-A nahi, HAS-A)

> **Definition: Containership** (composition / aggregation) is a relationship in which a class contains an object of another class as its data member. It represents a **HAS-A** relationship and reuses code by delegating work to the contained object.

**Fig 2.28 · Containership: an Engine object lives inside every Bike object**

Diagram labels: Bike | model | Engine engine | Bike HAS-A Engine

Draw it: one big box Bike, a smaller shaded box Engine inside it, write HAS-A below.

- Implemented by declaring a **reference field** of another class: `Engine engine;`
- The outer class **delegates** work: `engine.start()`.
- **Loose coupling**: the engine can be replaced without changing the class hierarchy.
- Textbooks split it into **composition** (part cannot exist without whole, strong) and **aggregation** (part can exist separately, weak).
- Rule of thumb: prefer HAS-A when "X is a Y" sounds wrong.

```java
class Engine {
    int cc;
    Engine(int cc) { this.cc = cc; }
    void start() { System.out.println(cc + " cc engine started"); }
}

class Bike {
    String model;
    Engine engine;                  // Bike HAS-A Engine (containership)

    Bike(String model, int cc) {
        this.model = model;
        engine = new Engine(cc);    // contained object created inside
    }
    void ride() {
        engine.start();             // work delegated to the contained object
        System.out.println(model + " is running");
    }
}

public class BikeEngine {
    public static void main(String[] args) {
        new Bike("Pulsar", 150).ride();
    }
}
```

Output:
```
150 cc engine started
Pulsar is running
```

| Inheritance (IS-A) | Containership (HAS-A) |
|---|---|
| Child is a kind of parent | Class contains an object of another class |
| Keyword `extends` | Reference field + `new` |
| Dog IS-A Animal | Bike HAS-A Engine |
| Fixed at compile time, tight coupling | Part can be changed, loose coupling |
| Parent methods used directly | Methods used through the object (`engine.start()`) |

> **Quick recall** Containership = object inside object = HAS-A; inheritance = extends = IS-A.

### 2.14 Polymorphism: overloading and overriding

One word, many forms: "pay" works differently for UPI, card and cash, but you just say pay. (ek naam, kai roop)

> **Definition: Polymorphism** is the ability of one method name (or reference) to take many forms. In Java it is of two kinds: **compile-time** polymorphism, achieved by method overloading, and **run-time** polymorphism, achieved by method overriding with dynamic method dispatch.

**Fig 2.29 · Types of polymorphism in Java**

Diagram labels: Polymorphism | Compile-time | (static binding) | Method overloading | Run-time | (dynamic binding) | Method overriding

Draw it: root Polymorphism, two children (compile-time, run-time), one leaf under each.

**(a) Compile-time polymorphism: method overloading**

- **Overloading**: same method name, **different parameter list** (number, type or order) in the same class.
- The **compiler** picks the version by matching the arguments, so it is decided before the program runs.
- **Return type alone** cannot overload: `int f()` and `double f()` is an error.
- Java does not allow user-defined operator overloading (only built-in `+` joins strings).

```java
class Calculator {
    int add(int a, int b) {              // 2 int parameters
        return a + b;
    }
    int add(int a, int b, int c) {       // different NUMBER of parameters
        return a + b + c;
    }
    double add(double a, double b) {     // different TYPE of parameters
        return a + b;
    }
}

public class OverloadDemo {
    public static void main(String[] args) {
        Calculator c = new Calculator();
        System.out.println(c.add(2, 3));       // compiler picks add(int,int)
        System.out.println(c.add(2, 3, 4));    // picks add(int,int,int)
        System.out.println(c.add(2.5, 1.5));   // picks add(double,double)
    }
}
```

Output:
```
5
9
4.0
```

**(b) Run-time polymorphism: method overriding and dynamic method dispatch**

- **Overriding**: child class gives its own body for a method with the **same signature** as the parent's.
- **Dynamic method dispatch**: a parent-type reference can hold a child object (`Payment p = new UpiPayment();`); the JVM calls the method of the **actual object** at run time, not of the reference type.
- `@Override` annotation asks the compiler to check that a method really overrides.

**Fig 2.30 · Dynamic method dispatch: the object type, not the reference type, decides which method runs**

Diagram labels: p.pay(200) | p is Payment type | run time | object is UpiPayment | UpiPayment.pay() runs

Draw it: three boxes in a row with arrows: call, actual object, method that runs.

```java
class Payment {
    void pay(int amt) { System.out.println("Paying Rs." + amt); }
}

class UpiPayment extends Payment {
    @Override
    void pay(int amt) { System.out.println("Paying Rs." + amt + " by UPI"); }
}

class CardPayment extends Payment {
    @Override
    void pay(int amt) { System.out.println("Paying Rs." + amt + " by card"); }
}

public class DispatchDemo {
    public static void main(String[] args) {
        Payment p;                   // parent-type reference
        p = new UpiPayment();
        p.pay(200);                  // decided at RUN time: UpiPayment's pay
        p = new CardPayment();
        p.pay(500);                  // same call, now CardPayment's pay
        p = new Payment();
        p.pay(50);
    }
}
```

Output:
```
Paying Rs.200 by UPI
Paying Rs.500 by card
Paying Rs.50
```

**The class notes' own overriding example** — a plain override, no multi-class dispatch juggling:

```java
class Vehicle {
    void run() {
        System.out.println("Vehicle is running");
    }
}

public class Bike2 extends Vehicle {
    void run() {                        // same name, same parameters as Vehicle's run()
        System.out.println("Bike is running safely");
    }
    public static void main(String[] args) {
        Bike2 obj = new Bike2();
        obj.run();                       // only the overridden version executes
    }
}
```

Output:
```
Bike is running safely
```

> **Common mistake:** the notes add here, "when you write two or more classes in a single file, the file is named upon the class that contains the main method." The precise rule is about **public**, not about `main`: if one class in the file is `public`, the file must be named after THAT class, whether or not it has `main`; only when **no** class in the file is public can the file take any name at all (you then simply run whichever class has `main`). `Bike2.java` above is named after its public class `Bike2`, which also happens to hold `main` — that overlap is what makes the two rules look identical in a single example.

**Rules of method overriding**

- Same **name** and same **parameter list** as the parent method.
- **Return type** same, or a subclass of it (covariant return).
- Access cannot be **more restrictive** (a `public` method cannot become `private`).
- `final`, `static` and `private` methods **cannot be overridden** (a static method with the same signature only hides the parent's).
- Needs inheritance (IS-A); constructors cannot be overridden.

> **Common mistake:** the notes' rule here is "static or final method cannot be overridden." Add `private` to that same list. There is also a sharper point hiding inside this rule: if a subclass declares a `static` method with the exact signature of a `static` method in its parent, that is **method hiding**, not overriding — Java decides which one runs from the **reference type** at compile time, unlike genuine overriding, which is decided from the **object type** at run time. Proof below.

**Fig 2.31 · Overriding is resolved from the object; hiding is resolved from the reference**

Diagram labels: Overriding (instance methods) | Which body runs is decided by the OBJECT type, at run time | Hiding (static methods)

Draw it: two boxes side by side, left "Overriding: object decides", right "Hiding: reference decides".

```java
class Parent2 {
    static void greet() { System.out.println("Parent2 static greet"); }
}

class Child2 extends Parent2 {
    static void greet() { System.out.println("Child2 static greet"); }  // HIDES, does not override
}

public class HidingDemo {
    public static void main(String[] args) {
        Parent2 p = new Child2();
        p.greet();                // resolved by p's REFERENCE type (Parent2), not its object type
        Child2.greet();
    }
}
```

Output:
```
Parent2 static greet
Child2 static greet
```

- `p` is declared `Parent2` but refers to a `Child2` object; because `greet()` is `static`, Java uses `p`'s **declared** type, so `Parent2`'s `greet()` runs. Compare this with `DispatchDemo` above, where the instance method `pay()` used the object's real type instead of the reference type.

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

Binding is just: which body gets wired up to a method call. Decide it while reading the code (compiler), or decide it while the program is actually running (JVM)? (binding = call ko uske body se jodna)

> **Definition: Binding** is the process of connecting a method call to its actual body (method definition). **Static binding** (early binding) happens at compile time and is used for overloaded methods; **dynamic binding** (late binding) happens at run time and is used for overridden methods.

**Fig 2.32 · Two types of binding in Java**

Diagram labels: Binding | Static binding | (early) | Compile time | method overloading | Dynamic binding | (late) | Run time | method overriding

Draw it: root Binding, two children (static, dynamic), one leaf under each naming when it happens.

- **Static binding** is done by the **compiler**: when several overloaded methods share a name, the compiler looks at the arguments in the call and wires up the matching method there and then.
- **Dynamic binding** is done by the **JVM**: when a method is overridden, the same call can reach different bodies depending on which object is actually sitting behind the reference; that object exists only at run time, so only the JVM can make this decision.
- Static binding is also called **early binding**; dynamic binding is also called **late binding**.
- This is the same split as compile-time vs run-time polymorphism (Fig 2.29) seen from the compiler/JVM's point of view instead of the programmer's.

**1. Static binding** — resolved by the compiler, for overloaded methods:

```java
public class Animal {
    void eat() {                       // method without arguments
        System.out.println("animal is eating");
    }
    void eat(String food) {            // overloaded: method with a String argument
        System.out.println("dog is eating... " + food);
    }
    public static void main(String[] args) {
        Animal a = new Animal();
        a.eat();                        // compiler binds this to eat() at compile time
        a.eat("Biscuits");               // compiler binds this to eat(String) at compile time
    }
}
```

Output:
```
animal is eating
dog is eating... Biscuits
```

- Both calls are wired up while `javac` reads the source: the number and type of arguments in `a.eat()` and `a.eat("Biscuits")` are enough to pick a method, with no need to know what `a` points to at run time.

**2. Dynamic binding** — resolved by the JVM, for overridden methods:

```java
class Animal {
    void eat() {
        System.out.println("Animal is eating...");
    }
}

public class Dog extends Animal {
    void eat() {                        // same name + same parameters: overriding
        System.out.println("dog is eating...");
    }
    public static void main(String[] args) {
        Animal a = new Dog();
        a.eat();                          // reference type Animal, object type Dog: Dog's eat() runs
        Animal a1 = new Animal();
        a1.eat();                          // object type Animal: Animal's eat() runs
        Dog d = new Dog();
        d.eat();                          // object type Dog: Dog's eat() runs
    }
}
```

Output:
```
dog is eating...
Animal is eating...
dog is eating...
```

**Fig 2.33 · Dynamic binding: the JVM looks at the object behind the reference before choosing eat()**

Diagram labels: a.eat() | a is Animal type | run time | object is Dog | Dog.eat() runs

Draw it: three boxes in a row with arrows: the call, the actual object, the method that runs.

- `a` and `a1` are declared with the **same type** (`Animal`), yet `a.eat()` and `a1.eat()` print different lines — the only difference is the object each one actually refers to, which the JVM checks at run time. That is dynamic binding.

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

"Every shape has an area" is true, but you cannot compute the area of just "a shape"; each real shape must say how. (adhoora class, bacche poora karein)

> **Definition:** An **abstract class** is a class declared with the `abstract` keyword that cannot be instantiated and may contain abstract methods. An **abstract method** is a method declared without a body (`abstract double area();`) that every concrete subclass must override.

**Fig 2.34 · Abstract class declares area(); each subclass supplies the body**

Diagram labels: abstract Figure | abstract area() | Rect | area() = l * b | Round | area() = 3.14 * r * r

Draw it: shaded root box with "abstract", two child boxes each with its own formula.

- **Abstraction** (the general idea) means hiding implementation detail and showing only functionality — sending an SMS or paying by UPI, you just type and send; the delivery mechanics stay hidden. (andar kya ho raha hai, dekhne ki zarurat nahi) An **abstract class** is one of Java's two tools for achieving it (the other is the interface, next topic).
- **Cannot create an object**: `new Figure()` is a compile error, but a reference `Figure f = new Rect(4, 5);` is allowed.
- Can have **both** abstract and concrete methods, fields, a constructor, and even a `main()` method. (kuch ready, kuch baaki)
- If a class has even **one abstract method**, the class must be declared abstract.
- A subclass must override **all** abstract methods, or itself be declared abstract.
- An abstract class with **zero abstract methods** is legal too (unusual, but the compiler does not complain) — though the whole point of declaring one is usually to hold at least one abstract method.
- Gives **partial abstraction** (0 to 100 percent) and a common base for run-time polymorphism.
- `abstract` cannot combine with `final`, `static` or `private` on a method.

```java
abstract class Figure {
    String name;
    Figure(String n) { name = n; }       // abstract class CAN have a constructor
    abstract double area();              // no body: child must override it
    void print() { System.out.println(name + " area = " + area()); }  // concrete
}
class Rect extends Figure {
    double l, b;
    Rect(double l, double b) { super("Rectangle"); this.l = l; this.b = b; }
    double area() { return l * b; }
}
class Round extends Figure {
    double r;
    Round(double r) { super("Circle"); this.r = r; }
    double area() { return 3.14 * r * r; }
}

public class AbstractDemo {
    public static void main(String[] args) {
        // Figure f = new Figure("x");   error: Figure is abstract
        Figure f1 = new Rect(4, 5);   f1.print();
        Figure f2 = new Round(2);     f2.print();
    }
}
```

Output:
```
Rectangle area = 20.0
Circle area = 12.56
```

**A second example from the notes** — an abstract class mixing one abstract method with an ordinary (parameterised) method:

**Fig 2.35 · Animal fixes eat(String) for every subclass but leaves sound() for each one to define**

Diagram labels: abstract Animal | abstract sound() | eat(String food) — concrete | Lion | sound() = "Roar!"

Draw it: shaded root box "abstract Animal" listing both methods, one child box Lion.

```java
abstract class Animal {
    abstract void sound();                 // abstract method: no body
    void eat(String food) {                // concrete (normal) method, takes a parameter
        System.out.println("this animal likes " + food);
    }
}

public class Lion extends Animal {
    void sound() {
        System.out.println("Lions Roar! Roar!");
    }
    public static void main(String[] args) {
        Lion l = new Lion();
        l.sound();               // Lion's own body
        l.eat("flesh");           // inherited concrete method
    }
}
```

Output:
```
Lions Roar! Roar!
this animal likes flesh
```

- `Animal` is abstract only because of `sound()`; `eat(String food)` already has a full body and is inherited by `Lion` unchanged, exactly like a normal parent-child method.
- `Lion` becomes a normal, instantiable class the moment it supplies a body for the one abstract method it inherited.

> **Quick recall** abstract class: no objects, may mix abstract (bodyless) + normal methods, fields, constructors, even main(); child must override every abstract method to become instantiable; abstraction is the general idea, abstract class is one Java tool for it.

### 2.17 Interface and multiple inheritance

An interface is a contract, like a phone charging port standard: any company's phone that implements it must provide those pins. (interface = wada, class ko nibhana padega)

> **Definition:** An **interface** is a reference type declared with the `interface` keyword that contains abstract methods (and constants) specifying what a class must do. A class uses `implements` to accept the contract and must provide bodies for all its abstract methods. A class can implement **many interfaces**, which is how Java achieves multiple inheritance.

**Fig 2.36 · Which keyword joins which kind of type**

Diagram labels: class to class | extends |, only one | class to interface | implements |, many allowed | interface to interface

Draw it: three boxes side by side, write the pair on top and the keyword below.

- Methods are **public abstract** by default; variables are **public static final** (constants).
- No constructors, no object creation: `new Camera()` is an error.
- Implementing methods must be declared **public** in the class.
- Java 8 added **default methods** (with a body, e.g. `volume()`) and static methods in interfaces; Java 9 added private methods.
- **Multiple inheritance**: `class Smartphone implements Camera, MusicPlayer` (Fig 2.20). A class can extend one class and implement many interfaces together: `class A extends B implements X, Y`.
- An interface `extends` other interfaces, not `implements` them, and — unlike a class — it may extend **more than one** interface at a time.
- A field inside an interface must be **initialised at the point of declaration**, since it is implicitly `final` and can never be assigned later: `int MAX = 100;`
- If a class implements an interface but leaves even one abstract method without a body, that class itself must be declared `abstract` — the same rule that governs abstract classes (2.15).

**Fig 2.37 · One interface extending two interfaces at once: Amphibious inherits fly() and swim(), and adds walk() of its own**

Diagram labels: Amphibious | extends Flyable, Swimmable | Flyable | fly() | Swimmable | swim()

Draw it: shaded root box Amphibious, two child boxes Flyable and Swimmable joined below it.

Program: multiple inheritance through interfaces, with a default method.

```java
interface Camera {
    void click();                        // public abstract by default
}

interface MusicPlayer {
    void play();
    default void volume() {              // Java 8 default method (has a body)
        System.out.println("Volume set to 50");
    }
}

class Smartphone implements Camera, MusicPlayer {   // multiple inheritance
    public void click() { System.out.println("Photo clicked"); }
    public void play()  { System.out.println("Song playing"); }
}

public class InterfaceDemo {
    public static void main(String[] args) {
        Smartphone s = new Smartphone();
        s.click();
        s.play();
        s.volume();
        Camera c = s;  c.click();        // interface-type reference
    }
}
```

Output:
```
Photo clicked
Song playing
Volume set to 50
Photo clicked
```

Program: an interface can declare **constants** (implicitly `public static final`), used directly by an implementing class or through the interface name.

```java
interface Constants {
    int MAX = 100;                // implicitly public static final; must be initialised
}

class Config implements Constants {
    void show() {
        System.out.println("MAX = " + MAX);   // used directly, like an inherited constant
    }
}

public class InterfaceConstants {
    public static void main(String[] args) {
        Config c = new Config();
        c.show();
        System.out.println("Direct access: " + Constants.MAX);   // through the interface name
    }
}
```

Output:
```
MAX = 100
Direct access: 100
```

Program: **interface extending interfaces** — `Amphibious` extends both `Flyable` and `Swimmable` (Fig 2.37); a class implementing `Amphibious` must supply a body for all three abstract methods.

```java
interface Flyable {
    void fly();
}

interface Swimmable {
    void swim();
}

interface Amphibious extends Flyable, Swimmable {   // interface extending TWO interfaces
    void walk();
}

class Duck implements Amphibious {                  // must implement all THREE abstract methods
    public void fly()  { System.out.println("Duck flies"); }
    public void swim() { System.out.println("Duck swims"); }
    public void walk() { System.out.println("Duck walks"); }
}

public class InterfaceExtendsDemo {
    public static void main(String[] args) {
        Duck d = new Duck();
        d.fly();
        d.swim();
        d.walk();
    }
}
```

Output:
```
Duck flies
Duck swims
Duck walks
```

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

Packages are folders for classes, like keeping college notes in separate subject folders so two files named "Unit1" never clash. (classes ka folder)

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

The notes draw the built-in tree one level deeper — each sub-package holding its own classes:

**Fig 2.39 · java is the main package; lang, util, awt are its sub-packages; each sub-package has its own classes**

Diagram labels: java | lang | System | String | util | ArrayList | Map | awt | Button

Draw it: root java, three children lang/util/awt, 1-2 class names under each.

**Creating a user-defined package**

- Write **package name;** as the **first statement** of the source file.
- Package name = **folder name**; `college.exam` means folder `college/exam`. Use lowercase.
- Compile with **javac -d. File.java**: `-d` tells javac where to put the class file and it creates the package folder automatically (`.` = current folder). The syntax is really `javac -d <directory> <file>`, so `-d` can equally name any other path, e.g. `javac -d d:/madhu File.java`.
- Classes used from outside the package must be **public**.

**Fig 2.40 · Folder layout after javac -d. Greet.java: the class file goes into a folder named after the package**

Diagram labels: project/ | Greet.java | mypack/ | Greet.class | UsePack.java

Draw it: root project/, three children, and Greet.class under mypack/.

Step 1: file `project/Greet.java`, the package member:

```java
package mypack;                       // must be the first statement

public class Greet {                  // public so other packages can use it
    public void hello(String name) {
        System.out.println("Hello " + name);
    }
}
```

Step 2: file `project/UsePack.java`, a class outside the package that imports it:

```java
import mypack.Greet;                  // single-type import (or: import mypack.*;)

public class UsePack {
    public static void main(String[] args) {
        Greet g = new Greet();
        g.hello("Riya");
    }
}
```

Step 3: commands, run from inside `project/`. The first creates folder `mypack` holding `Greet.class`; the last runs the program, which prints `Hello Riya`.

```java
javac -d. Greet.java
javac UsePack.java
java UsePack
```

**Fig 2.41 · Steps to create and use a package**

Diagram labels: Greet.java | package mypack; | javac -d. | mypack/Greet.class | import | UsePack runs

Draw it: three boxes in a row, label the arrows "javac -d." and "import".

**Running a class that is itself inside a package** — `UsePack` above is an outside class that only imports the package; the notes also show the other case, where the class you run IS the package member. Then you launch it with the package's **fully qualified name**:

```java
package mypack;

public class Simple {
    public static void main(String[] args) {
        System.out.println("Welcome to package");
    }
}
```

```java
javac -d. Simple.java
java mypack.Simple
```

Output:
```
Welcome to package
```

- No plain `java Simple` here — `Simple.class` now lives inside folder `mypack`, so the JVM needs **package name. class name** to find it.

**Ways to use a class from another package** — three methods:

**Fig 2.42 · The three ways to reach a class in another package**

Diagram labels: 1. Fully qualified name | No import; write pack.A every time you use it | 2. Import one class | import pack.A; | then just write A | 3. Import all with * | import pack.*; | — every class, but not sub-packages

Draw it: three boxes in a row, numbered 1-2-3, one line of syntax under each.

| Way | Syntax | Imports |
|---|---|---|
| 1. Fully qualified name | `pack.A obj = new pack.A();` | No import statement needed at all |
| 2. Single-type import | `import pack.A;` | Only that one class |
| 3. On-demand (wildcard) import | `import pack.*;` | All public classes of the package (not its sub-packages) |

**Method 1 — fully qualified name, no import at all:**

`A.java` (package `pack`):

```java
package pack;

public class A {
    public void msg() {
        System.out.println("Hello");
    }
}
```

`B.java` (package `mypack`, a different package):

```java
package mypack;

public class B {
    public static void main(String[] args) {
        pack.A obj = new pack.A();     // fully qualified name: no import line needed
        obj.msg();
    }
}
```

```java
javac -d. A.java
javac -d. B.java
java mypack.B
```

Output:
```
Hello
```

- Because every use of `A` is written out in full as `pack.A`, the compiler never needs an `import` line to find it. This method is mainly used when two packages have a class with the **same name** (e.g. both `java.util` and `java.sql` have a `Date` class) — writing the full name each time removes the ambiguity.

**Method 2 — import just the one class you need:** this is exactly the `Greet` / `UsePack` example already verified above — `import mypack.Greet;` brings in only that class, and the rest of the file simply writes `Greet`.

**Method 3 — import all classes of a package with `*`:**

`Animals.java` (package `animals`):

```java
package animals;

class Animals {
    public void display() {
        System.out.println("All are the animals in the world");
    }
}
```

`Humans.java` (same package `animals`, extends Animals):

```java
package animals;

public class Humans extends Animals {
    public void msg() {
        System.out.println("class A animals are Humans");
    }
    public void msgB() {
        System.out.println("Humans are animals with intelligence");
    }
}
```

`World.java` (package `world`, imports all of `animals`):

```java
package world;

import animals.*;                   // every public class of animals

public class World {
    public static void main(String[] args) {
        Humans obj = new Humans();
        obj.display();
        obj.msg();
        obj.msgB();
    }
}
```

```java
javac -d. Animals.java
javac -d. Humans.java
javac -d. World.java
java world.World
```

Output:
```
All are the animals in the world
class A animals are Humans
Humans are animals with intelligence
```

Note the reach of `animals.*` above: it pulls in every class of `animals`, but if `animals` had a sub-package `animals.wild`, that sub-package would need its own separate `import` — a wildcard import never reaches into sub-packages (more on this right below).

**Subpackages** — a package inside a package. It exists just to categorise a package further, and is named `packagename.subpackagename` (dot-separated), e.g. `pack.subpack`:

**Fig 2.43 · pack.subpack is a folder subpack sitting inside folder pack**

Diagram labels: pack/ | subpack/ | Simple.class

Draw it: root pack/, one child subpack/, one leaf Simple.class.

```java
package pack.subpack;

public class Simple {
    public static void main(String[] args) {
        System.out.println("Hello subpackage");
    }
}
```

```java
javac -d. Simple.java
java pack.subpack.Simple
```

Output:
```
Hello subpackage
```

- `javac -d.` now creates **two** nested folders, `pack/subpack/`, and drops `Simple.class` in the inner one — the dot in the package name becomes a folder boundary, same as before.
- Importing `pack.*` does **not** pull in `pack.subpack` — subpackages are never included by a wildcard import (the same point the "common mistake" note near the end of this section makes about `java.util.Scanner`); a sub-package must be imported on its own.

**Setting CLASSPATH** — needed when your `.java` source and the compiled `.class` file must live in different folders or drives, so that `javac`/`java` know where else to look:

**Fig 2.44 · CLASSPATH tells java where to look when the class file is not in the current folder**

Diagram labels: D:\Madhu | S.java | C:\classes | pack\S.class | classpath | java runs from D:\Madhu; class file lives in C:\classes

Draw it: two boxes left and right, dashed arrow between them labelled "classpath".

`S.java`, sitting in folder `D:\Madhu`:

```java
package pack;

public class S {
    public static void main(String[] args) {
        System.out.println("This is example of setting classpath");
    }
}
```

Compile straight into a different drive/folder, then set CLASSPATH to that folder before running:

```java
D:\Madhu> javac -d C:\classes S.java
D:\Madhu> set classpath=C:\classes;.;
D:\Madhu> java pack.S
```

Output:
```
This is example of setting classpath
```

- Verified the underlying mechanism directly: with no CLASSPATH set, running `java pack.S` from `D:\Madhu` fails with `Could not find or load main class pack.S`, because the class file is not there and not on the current folder; once CLASSPATH points at `C:\classes`, the same command finds `pack\S.class` and runs it.
- Adding `.;` to the CLASSPATH value (as above) keeps the current folder searchable too, so classes that ARE alongside you still run normally.

**How many public classes can one package hold?**

> **Common mistake:** "In Java there can be only one public class in a package" is WRONG. The real rule is **one public class per SOURCE FILE**, and that file must be named after it. A package can hold as many public classes as you like — just keep each one in its own file, all saved under the same package name.

**Fig 2.45 · Two public classes in one package: same package name, two separate files**

Diagram labels: package madhu | Alpha | Alpha.java | public class | Beta | Beta.java

Draw it: one big outer box "package madhu", two boxes inside it side by side, Alpha and Beta.

`Alpha.java`:

```java
package madhu;

public class Alpha {
    public void show() {
        System.out.println("Class Alpha in package madhu");
    }
}
```

`Beta.java`:

```java
package madhu;

public class Beta {
    public static void main(String[] args) {
        Alpha a = new Alpha();      // same package: no import needed
        a.show();
        System.out.println("Class Beta in package madhu");
    }
}
```

```java
javac -d. Alpha.java
javac -d. Beta.java
java madhu.Beta
```

Output:
```
Class Alpha in package madhu
Class Beta in package madhu
```

- `Alpha` and `Beta` are both `public`, both in package `madhu`, and both compile and run fine — because each has its OWN file named after it. This is also the earlier `A.java`/`B.java` Method-1 example's shape, just within a single package instead of two.
- Classes in the **same** package never need an `import` to use each other — `Beta` uses `Alpha` directly.

**Access protection across packages** (Yes = accessible):

| Accessed from | private | default | protected | public |
|---|---|---|---|---|
| Same class | Yes | Yes | Yes | Yes |
| Same package, subclass | No | Yes | Yes | Yes |
| Same package, non-subclass | No | Yes | Yes | Yes |
| Other package, subclass | No | No | Yes | Yes |
| Other package, non-subclass | No | No | No | Yes |

> **Mnemonic** Yes-count down the columns is **1-3-4-5**: private 1 row, default 3, protected 4, public all 5.

- **Advantages**: avoids name conflicts, groups related classes, access control, reusability, easier maintenance.
- `java.lang` is imported **automatically** in every program.
- Order in a file is always **package** statement, then **import** statement(s), then class declarations — never the other way round:

```java
package statement;    // 1st
import statement;     // 2nd
class statement;      // 3rd
```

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

An ATM that shows "Card not valid" and returns to the menu is better than one that shuts down in the middle of a cash withdrawal. (galat hone par bhi system chalta rahe)

> **Definition:** An **exception** is an abnormal condition that arises during program execution and breaks the normal flow of instructions. **Exception handling** is the mechanism that detects such a condition, transfers control to code written for it, and lets the program recover or stop cleanly.

**Fig 3.1 · Throwable splits into Error and Exception; RuntimeException is one kind of Exception**

Diagram labels: Throwable | root of all errors and exceptions | Error | serious JVM or system problems | OutOfMemoryError | StackOverflowError | Exception | problems the program can handle | RuntimeException | unchecked | IOException | checked | InterruptedException

Draw it: one box on top (Throwable), two boxes under it (Error, Exception), then the leaves under each.

- **Error**: a serious problem of the JVM or the system, for example running out of memory or endless recursion. A program is not expected to catch it.
- **Exception**: a problem the program can foresee and handle, for example wrong input, a missing file or an index beyond the end of an array.
- Exceptions happen at **run time**. A missing semicolon is a **compile-time** error: javac rejects the file, so no program runs and it is not an exception.
- A **logical error** gives a wrong answer without throwing anything (an average computed with the wrong formula). Exception handling cannot find it.
- Without a handler, the JVM's **default exception handler** prints the exception name, the message and the stack trace, then ends the program. The stack trace lists the method calls active at the moment of the error.
- With a handler, the program can show a clear message, close a file, retry, or continue with the next statement.

**Fig 3.2 · What happens to an exception when the program has no handler**

Diagram labels: Program running | Statement throws an exception | No matching catch block found | JVM default handler prints the exception and stack trace | Program stops

Draw it: vertical flowchart of five boxes, ovals at the start and the end, shade the default-handler box.

Program with no handler. The division by zero is not caught, so the default handler runs.

```java
public class DefaultHandlerDemo {
    public static void main(String[] args) {
        System.out.println("Start");
        int a = 10;
        int b = 0;
        int c = a / b;                  // ArithmeticException thrown here
        System.out.println("Result " + c);   // never reached
        System.out.println("End");           // never reached
    }
}
```

Output:
```
Start
Exception in thread "main" java.lang.ArithmeticException: / by zero
	at DefaultHandlerDemo.main(DefaultHandlerDemo.java:6)
```

|  | Error | Exception |
|---|---|---|
| Cause | Serious JVM or system condition | Condition in the program or its environment |
| Typical examples | OutOfMemoryError, StackOverflowError | ArithmeticException, IOException |
| Can the program recover? | Usually no | Often yes, where the code can respond |
| Should the program catch it? | Not normally | Yes, where it can help |

The five keywords of exception handling, shown in Fig 3.3.

**Fig 3.3 · The five exception keywords and what each one does**

Diagram labels: try | Block of code that may throw an exception. | catch | finally | throw | Raises one exception object, in the body of a method. | throws

Draw it: five boxes in a grid, keyword as the bold title, one line of text under it.

|  | Checked exception | Unchecked exception |
|---|---|---|
| Parent class | Exception (but not RuntimeException) | RuntimeException and its subclasses (Error and its subclasses are unchecked too) |
| Checked by the compiler? | Yes: must be caught, or declared with `throws` | No: the program compiles without a handler |
| Examples | IOException, FileNotFoundException, ClassNotFoundException, InterruptedException | ArithmeticException, NullPointerException, ArrayIndexOutOfBoundsException, NumberFormatException |
| Usual cause | Outside conditions: files, networks, sleeping threads | A programming slip or bad data |

Program using all five keywords. This is the pattern for the "explain the keywords and write a program" question.

```java
public class FiveKeywordsDemo {
    static void withdraw(int amount) throws Exception {   // throws: declares it
        if (amount > 1000) {
            throw new Exception("Limit exceeded");   // throw: raises it
        }
        System.out.println("Withdrawn " + amount);
    }

    public static void main(String[] args) {
        try {                                  // try: guarded code
            withdraw(500);
            withdraw(5000);
            System.out.println("not printed");
        } catch (Exception e) {                 // catch: handles the exception
            System.out.println("Caught: " + e.getMessage());
        } finally {                            // finally: always runs
            System.out.println("Finally runs");
        }
    }
}
```

Output:
```
Withdrawn 500
Caught: Limit exceeded
Finally runs
```

> **Mnemonic T-C-F-T-T**: Try, Catch, Finally, Throw, Throws. Throw and throws differ by one letter: throw is a statement in the body, throws is in the method header.

> **Common mistake:** calling a missing semicolon an exception. It is a compile-time error. Also, a catch block handles its own type and its subclasses only: `catch (IOException e)` does not catch an ArithmeticException.

> **Quick recall** Exception = run-time problem the program can handle. Error = serious JVM problem, not normally handled. Five keywords: try, catch, finally, throw, throws. No handler: the default handler prints the stack trace and the program stops.

### 3.2 try, catch and finally

A trapeze artist works inside a safety net: the act is the try block, the net is the catch block, and the cleanup after the act is the finally block. (rassi par kartab, net wahi catch, aur finally = baad ki safai)

> **Definition:** A **try** block holds the statements that may throw an exception. A **catch** block names one exception type and holds the code that runs when that type is thrown inside the try block. A **finally** block holds code that runs after the try and catch blocks, whether or not an exception occurred.

**Fig 3.4 · Control flow of try, catch and finally: the finally block runs on both paths**

Diagram labels: try block | Exception? | yes | catch block | no | finally block | next statement

Draw it: try box at top, a diamond "Exception?", yes to the right into catch, no straight down; catch joins finally; then next statement.

- Syntax: `try {... } catch (ExceptionType name) {... } finally {... }`. A try block must be followed by at least one catch block, or by a finally block, or both.
- When an exception is thrown, the rest of the try block is skipped and control jumps to the matching catch block.
- When no exception occurs, every statement of the try block runs and the catch block is skipped.
- The catch parameter holds the exception object. `e.getMessage()` returns its detail message, here `/ by zero`.
- **finally** runs in both cases. It is the place for cleanup such as closing a file or releasing a lock. It also runs when the try or catch block contains a return statement, before the method returns.
- Only `System.exit()` or a crash of the JVM stops a finally block from running.
- Statements after the whole try statement run normally once the catch block finishes.

Program: an exception is caught and the program continues.

```java
public class TryCatchDemo {
    public static void main(String[] args) {
        int a = 10;
        int b = 0;
        try {
            int c = a / b;                        // exception here
            System.out.println("c = " + c);       // skipped
        } catch (ArithmeticException e) {
            System.out.println("Caught: " + e.getMessage());
        }
        System.out.println("Program continues");
    }
}
```

Output:
```
Caught: / by zero
Program continues
```

Program: finally runs after a normal division and after a failed one.

```java
public class TryFinallyDemo {
    static void divide(int a, int b) {
        try {
            System.out.println("Result = " + (a / b));
        } catch (ArithmeticException e) {
            System.out.println("Error: " + e.getMessage());
        } finally {
            System.out.println("finally block for " + a + " / " + b);
        }
    }

    public static void main(String[] args) {
        divide(12, 4);
        divide(12, 0);
    }
}
```

Output:
```
Result = 3
finally block for 12 / 4
Error: / by zero
finally block for 12 / 0
```

| Block | When it runs | Required? |
|---|---|---|
| try | Always entered first | Yes |
| catch | Only when a matching exception is thrown | Yes, unless a finally block is given |
| finally | Always, after try and catch, exception or not | Optional |

> **Common mistake:** expecting the statement after the faulty line, inside the same try block, to run. In TryCatchDemo the line `System.out.println("c = " + c)` is skipped, because control jumped to the catch block.

> **Quick recall** try holds the risky code; catch runs for its own type only; finally always runs; after the whole statement the program continues.

### 3.3 Multiple catch blocks and nested try

A college office has separate counters for fees, ID cards and hostel. Each complaint goes to the counter that handles that kind of complaint. (har problem ka alag counter)

> **Definition:** A try block can be followed by **several catch blocks**, one for each exception type; the first catch whose type matches the thrown exception runs. A **nested try** is a try statement placed inside another try block.

**Fig 3.5 · How Java picks one catch block; if the type does not match, the next catch is checked, and an exception with no match moves up to the caller**

Diagram labels: Exception thrown inside the try block | Type matches? | That catch block runs | Remaining catch blocks are skipped | Program continues after the try statement

Draw it: vertical flowchart, oval at the top, a diamond for the type test, highlight the box where the catch runs, oval at the bottom.

- Syntax: `try {... } catch (A e) {... } catch (B e) {... }`. Java checks the catch blocks from top to bottom.
- **Multiple throw statements**: one method can throw different types in different branches, for example `throw new ArithmeticException(...)` in one if and `throw new IllegalArgumentException(...)` in another. A single try with several catch blocks then handles each type separately.
- **Order rule**: a subclass must be caught before its superclass. ArithmeticException and ArrayIndexOutOfBoundsException are both subclasses of RuntimeException, so `catch (Exception e)` goes last.
- Wrong order is a compile-time error. javac reports: `exception ArithmeticException has already been caught`.
- **Multi-catch** (Java 7 onward): `catch (NumberFormatException | ArithmeticException e)` uses one block for two types. The alternatives cannot be related by subclassing, and the parameter e is implicitly final, so it cannot be reassigned.
- **Nested try**: the inner try is checked first. If no inner catch matches, the exception moves to the catch blocks of the outer try (Fig 3.6).
- An exception thrown inside a catch block is not handled by the catch blocks of the same try. It goes to the outer try, if there is one.

**Fig 3.6 · Nested try: the innermost matching catch gets the exception first**

Diagram labels: Outer try block | catch (ArrayIndexOutOfBoundsException e) | Inner try block | catch (ArithmeticException e) | Statement that fails

Draw it: three stacked rows, the outer try as the top row, the inner try inside it, the failing statement at the bottom.

Program: one loop, three catch blocks in the correct order.

```java
public class MultiCatchDemo {
    public static void main(String[] args) {
        int[] marks = {40, 0, 25};
        for (int i = 0; i < 4; i++) {
            try {
                System.out.println("100 / marks[" + i + "] = " + (100 / marks[i]));
            } catch (ArithmeticException e) {                  // subclass first
                System.out.println("Division by zero at index " + i);
            } catch (ArrayIndexOutOfBoundsException e) {
                System.out.println("No element at index " + i);
            } catch (Exception e) {                          // superclass last
                System.out.println("Some other error");
            }
        }
    }
}
```

Output:
```
100 / marks[0] = 2
Division by zero at index 1
100 / marks[2] = 4
No element at index 3
```

Program: multi-catch with one block for two types. Input strings are converted, then divided.

```java
public class MultiCatchPipeDemo {
    public static void main(String[] args) {
        String[] inputs = {"25", "abc", "7"};
        int[] divisors = {5, 1, 0};
        for (int i = 0; i < inputs.length; i++) {
            try {
                int n = Integer.parseInt(inputs[i]);
                System.out.println(n + " / " + divisors[i] + " = " + (n / divisors[i]));
            } catch (NumberFormatException | ArithmeticException e) {   // one block, two types
                System.out.println("Bad step " + i + ": " + e.getMessage());
            }
        }
    }
}
```

Output:
```
25 / 5 = 5
Bad step 1: For input string: "abc"
Bad step 2: / by zero
```

Program: nested try. The inner catch handles the division; the array error passes to the outer catch.

```java
public class NestedTryDemo {
    public static void main(String[] args) {
        int[] data = {10, 20};
        try {                                       // outer try
            try {                                   // inner try
                System.out.println("Inner: " + (data[0] / 0));
            } catch (ArithmeticException e) {
                System.out.println("Inner catch: " + e.getMessage());
            }
            System.out.println("Inner: " + data[5]);          // no inner catch matches
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Outer catch: " + e.getMessage());
        }
        System.out.println("After both try blocks");
    }
}
```

Output:
```
Inner catch: / by zero
Outer catch: Index 5 out of bounds for length 2
After both try blocks
```

|  | Multiple catch | Multi-catch | Nested try |
|---|---|---|---|
| Syntax | Several catch blocks after one try | One catch with `A \| B e` | A try statement inside a try block |
| Use | Different handling for each type | Same handling for several types | Separate error zones with their own handlers |
| Rule | Subclass before superclass | Types not related by subclassing | Inner catch gets the exception first |

> **Mnemonic Narrow first, Exception last**: put the most specific type at the top of the catch list and Exception at the bottom.

> **Common mistake:** putting `catch (Exception e)` first. Every later catch becomes unreachable, and javac stops with "has already been caught".

> **Quick recall** Several catch blocks: first match wins, subclass before superclass. Multi-catch: `A | B e`, unrelated types only. Nested try: inner catch first, unmatched exception goes to the outer try.

### 3.4 throw, throws and throwing objects

A smoke detector does not put out the fire. It raises a signal, and the people who are trained to respond take over. (throw = alarm bajana, catch = jo sunkar kaam sambhale)

> **Definition: throw** is a statement that creates an exception object and hands it to the JVM, so that normal flow stops and the nearest matching catch takes over. **throws** is a clause in a method header that declares the checked exceptions the method may pass on to its caller.

**Fig 3.7 · An exception travels up the chain of method calls until a matching catch is found**

Diagram labels: Method B | throw new IOException(...) | not caught | Method A | no catch, so it passes up | main | catch block runs

Draw it: three boxes in a row, labelled arrows between them, shade the last box (main) where the catch sits.

- Syntax: `throw new IllegalArgumentException("Age cannot be negative");`. The operand must be an object of Throwable or of one of its subclasses.
- Control leaves the current method at the throw statement. Lines after it in the same method do not run.
- **throws** goes in the method header: `static void readFile(String name) throws IOException`. It is required for checked exceptions.
- A caller of such a method must catch the exception or declare it with throws again. Otherwise javac reports: `unreported exception...; must be caught or declared to be thrown`.
- Unchecked exceptions need no throws clause. Writing one is allowed but not required.
- **Rethrow**: a catch block can pass the same exception object up again with `throw e;`, for example after logging it.
- The message given to the constructor is stored in the object and returned by `getMessage()`.

Program: an unchecked exception thrown by our own code.

```java
public class ThrowDemo {
    static void checkAge(int age) {
        if (age < 0) {
            throw new IllegalArgumentException("Age cannot be negative: " + age);
        }
        System.out.println("Age " + age + " is valid");
    }

    public static void main(String[] args) {
        checkAge(21);
        try {
            checkAge(-4);
        } catch (IllegalArgumentException e) {
            System.out.println("Caught: " + e.getMessage());
        }
    }
}
```

Output:
```
Age 21 is valid
Caught: Age cannot be negative: -4
```

Program: a checked exception. The method header declares it, and main catches it.

```java
import java.io.IOException;

public class ThrowsDemo {
    static void readFile(String name) throws IOException {
        System.out.println("Reading " + name);
        throw new IOException("Disk not ready for " + name);
    }

    public static void main(String[] args) {
        try {
            readFile("marks.txt");
        } catch (IOException e) {
            System.out.println("Handled: " + e.getMessage());
        }
    }
}
```

Output:
```
Reading marks.txt
Handled: Disk not ready for marks.txt
```

Program: rethrow. level2 logs the error and passes the same object up to main.

```java
public class RethrowDemo {
    static void level2(int n) {
        try {
            int r = 100 / n;
            System.out.println("100 / " + n + " = " + r);
        } catch (ArithmeticException e) {
            System.out.println("level2 logs: " + e.getMessage());
            throw e;                         // rethrow the same object
        }
    }

    public static void main(String[] args) {
        try {
            level2(4);
            level2(0);
        } catch (ArithmeticException e) {
            System.out.println("main handles: " + e.getMessage());
        }
    }
}
```

Output:
```
100 / 4 = 25
level2 logs: / by zero
main handles: / by zero
```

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

Each kind of trouble has its own class name, so the name in an error message already says what went wrong. (naam hi batata hai kya galat hua)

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

- The class name is what the default handler prints in `Exception in thread "main"...`.
- Most built-in exception classes are in **java.lang**, which is imported automatically. IOException and its subclasses are in **java.io**.
- Use `getMessage()` for text shown to the user, and `printStackTrace()` while debugging.
- The trace printed by `printStackTrace()` goes to standard error. In a terminal it can appear apart from the normal output.

Program: one trigger for each method. The third catch ends with printStackTrace(), so its output comes last.

```java
public class ExcMethodsDemo {
    public static void main(String[] args) {
        try {
            int x = 10 / 0;
        } catch (ArithmeticException e) {
            System.out.println("getMessage(): " + e.getMessage());
            System.out.println("toString(): " + e.toString());
        }
        try {
            int[] marks = new int[3];
            marks[5] = 90;
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("getMessage(): " + e.getMessage());
            System.out.println("toString(): " + e);
        }
        try {
            int y = 7 / 0;
        } catch (ArithmeticException e) {
            e.printStackTrace();
        }
    }
}
```

Output:
```
getMessage(): / by zero
toString(): java.lang.ArithmeticException: / by zero
getMessage(): Index 5 out of bounds for length 3
toString(): java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 3
java.lang.ArithmeticException: / by zero
	at ExcMethodsDemo.main(ExcMethodsDemo.java:17)
```

> **Mnemonic M-T-P**: getMessage gives the Message, toString gives the Type plus the message, printStackTrace prints the Path of calls.

> **Common mistake:** saying that getMessage() returns the class name. It returns only the detail message. The class name comes from toString(), and that is why its output starts with `java.lang.`

> **Quick recall** Built-in exception classes: unchecked (RuntimeException family) and checked (IOException family, ClassNotFoundException, InterruptedException). Methods: getMessage, toString, printStackTrace.

### 3.6 User-defined exceptions

A bank has its own rules, such as "a withdrawal may not exceed the balance". The program gives that rule its own named error. (apne rule ke liye apna error class)

> **Definition:** A **user-defined exception** is a class written by the programmer to describe an error that is specific to the program's rules. It extends `Exception` (a checked exception) or `RuntimeException` (an unchecked exception).

**Fig 3.10 · The four steps of a user-defined exception, from the class to the handler**

Diagram labels: Write class InvalidAgeException extends Exception | Constructor takes a message and calls super(message) | Rule check does throw new InvalidAgeException(...) | Caller uses try and catch, or throws in its header | Handler prints e.getMessage()

Draw it: vertical flowchart of five boxes, ovals at the start and end, shade the throw box.

1. Extend `Exception` for a checked exception, or `RuntimeException` for an unchecked one. The class name should end with Exception.
2. Write a constructor that takes a String and calls `super(message)`, so the message is stored.
3. In the method that checks the rule, raise it with `throw new InvalidAgeException("...")`.
4. Catch it by its type in the caller, or declare it with `throws` in the method header.

**Fig 3.11 · A custom exception travels from the rule check to the catch block exactly like a built-in one**

Diagram labels: checkAge(15) | throw new InvalidAgeException | throws in header | main | call inside try | matched by type | catch block | prints getMessage()

Draw it: three boxes in a row with two labelled arrows, shade the catch box.

- A custom exception has the same behaviour as a built-in one: it is thrown, propagates up the call chain and is caught by type.
- If the class extends Exception, the method that throws it must declare `throws`, and the caller must catch it or declare it too.
- If the class extends RuntimeException, no throws clause is needed. Use it for programming mistakes that should not happen in correct code.
- The class can carry extra fields, such as the amount that was asked for, and its constructor can build the message from them.
- The class can be declared in the same source file as main. A source file may contain only one public class, and the file must be named after it; other classes in the file are non-public.

|  | extends Exception | extends RuntimeException |
|---|---|---|
| Compiler forces catch or throws | Yes | No |
| throws needed in the method header | Yes | No |
| Typical use | Rule violations the caller should handle, such as age or balance | Programming errors that correct code should never raise |

Program: a checked custom exception for an age rule.

```java
class InvalidAgeException extends Exception {
    InvalidAgeException(String msg) {
        super(msg);                        // stores the message
    }
}

public class AgeCheckDemo {
    static void checkAge(int age) throws InvalidAgeException {
        if (age < 18) {
            throw new InvalidAgeException("Age " + age + " is below 18");
        }
        System.out.println("Age " + age + " accepted");
    }

    public static void main(String[] args) {
        try {
            checkAge(20);
            checkAge(15);
        } catch (InvalidAgeException e) {
            System.out.println("Caught: " + e.getMessage());
        }
    }
}
```

Output:
```
Age 20 accepted
Caught: Age 15 is below 18
```

Program: a custom exception with a field in its message, used as a bank rule.

```java
class InsufficientBalanceException extends Exception {
    InsufficientBalanceException(String msg) {
        super(msg);
    }
}

public class BankDemo {
    static int balance = 5000;

    static void withdraw(int amount) throws InsufficientBalanceException {
        if (amount > balance) {
            throw new InsufficientBalanceException("Requested " + amount + ", balance " + balance);
        }
        balance = balance - amount;
        System.out.println("Withdrawn " + amount + ", balance now " + balance);
    }

    public static void main(String[] args) {
        try {
            withdraw(2000);
            withdraw(4000);
        } catch (InsufficientBalanceException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
```

Output:
```
Withdrawn 2000, balance now 3000
Error: Requested 4000, balance 3000
```

> **Mnemonic E-S-T-C**: Extend the class, call Super(message), Throw it in the rule check, Catch it by type.

> **Common mistake:** forgetting `super(msg)`. The exception still works, but `getMessage()` returns null. Another mistake: a checked custom exception thrown without `throws` in the header. javac then reports "unreported exception...; must be caught or declared to be thrown".

> **Quick recall** Extend Exception (checked) or RuntimeException (unchecked). Constructor calls super(msg). Raise with throw new. Catch by type, or declare with throws.

### 3.7 Process, thread and multithreading

A process is a whole program that is running. A thread is one path of work inside that program. (process = poora program chalta hua, thread = us program ke andar ek kaam ka raasta)

> **Definition:** A **process** is a program in execution, with its own memory and resources. A **thread** is a light-weight unit of execution inside a process. **Multithreading** is running two or more threads of one program so that they make progress at the same time, sharing the memory of that process.

**Fig 3.12 · A process holds several threads; each thread has its own stack, all threads share the process memory**

Diagram labels: Process (one running program) | Thread 1 | own stack | own program counter | Thread 2 | Thread 3 | Shared by all threads | code, data, heap, open files

Draw it: one large box for the process, three small boxes inside it for the threads, one wide box at the bottom for the shared part.

- A **process** has its own address space. Two processes cannot read each other's variables directly.
- Threads of the **same process** share code, data, heap and open files, so they can use the same variables.
- Each thread has its own **stack**, its own **program counter** (the next instruction to run) and its own registers.
- **Multitasking** means the operating system runs several tasks by switching the CPU between them.
- Java programs use **thread-based** multitasking inside one program, through the `Thread` class and the `Runnable` interface in `java.lang`.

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

**Why multithreading** is used:

- **Responsive programs**: one thread can wait for a download while another keeps the screen responding.
- **Economy**: a thread is cheaper to create and switch than a process.
- **Shared memory**: threads exchange data through common variables.
- **CPU use**: on a multi-core CPU, threads can run in parallel on different cores.

Your program's code starts running in one thread, the `main` thread. The JVM creates it, and it runs the `main()` method. The JVM also runs a few background system threads, for example for garbage collection. `Thread.currentThread()` returns the thread that is running the code now.

Program: the main thread, its name, its priority and whether it is still alive.

```java
public class MainThreadDemo {
    public static void main(String[] args) {
        Thread t = Thread.currentThread();       // the thread that runs main
        System.out.println("Name: " + t.getName());
        System.out.println("Priority: " + t.getPriority());
        System.out.println("Alive: " + t.isAlive());
        t.setName("Boss");                       // a thread can be renamed
        System.out.println("Renamed to: " + Thread.currentThread().getName());
    }
}
```

Output:
```
Name: main
Priority: 5
Alive: true
Renamed to: Boss
```

> **Common mistake:** Threads run concurrently, not always in parallel. On a single core, the operating system switches between threads very quickly, so only one thread runs at any instant. Real parallel running needs more than one core.

> **Quick recall** Process = own memory, one program running. Thread = path of work inside a process, shares its memory. Multithreading = several threads of one program. Program code starts in the main thread; the JVM also runs background system threads.

### 3.8 Life cycle of a thread

A thread is created, waits for its turn on the CPU, runs, may go to sleep or wait, and finally ends. (janam, intezaar, kaam, ruk jaana, khatam)

> **Definition:** The **life cycle of a thread** is the sequence of states a thread passes through from its creation to its termination. The textbook states are **newborn, runnable, running, blocked and dead**.

**Fig 3.14 · Life cycle of a thread: start, CPU, blocked and dead states with the events that move a thread between them**

Diagram labels: NEWBORN | new Thread() | RUNNABLE | ready queue | RUNNING | on the CPU | DEAD | terminated | BLOCKED | waiting for event | start() | CPU given | time slice over, yield() | sleep(), wait(), I/O | run() ends | sleep time over / | notify, I/O done

Draw it: four boxes in a row (NEWBORN, RUNNABLE, RUNNING, DEAD), one box BLOCKED under RUNNING, arrows with labels as shown, a curved arrow from RUNNING back to RUNNABLE.

**The states**

- **Newborn**: the thread object exists (after `new Thread(...)`) but `start()` has not been called.
- **Runnable**: `start()` has been called. The thread waits in the ready queue for the CPU.
- **Running**: the scheduler has given the CPU to the thread, and `run()` is executing.
- **Blocked**: the thread cannot run for now, because it called `sleep()` or `wait()`, is waiting for I/O, or is waiting for a lock.
- **Dead**: `run()` has returned, or an uncaught exception ended it. A dead thread cannot be started again.

**Events that move a thread**

1. `start()` moves it from newborn to runnable.
2. The scheduler gives the CPU: runnable to running.
3. The time slice ends, or the thread calls `yield()`: running back to runnable.
4. `sleep()`, `wait()` or an I/O request: running to blocked.
5. The sleep time ends, `notify()` arrives, or the I/O finishes: blocked back to runnable.
6. `run()` ends: running to dead.

> **Mnemonic Never Run Right Before Dying**: New, Runnable, Running, Blocked, Dead, in that order.

**Java's own names for the states** are the constants of the enum `Thread.State`. The textbook states map to them like this:

| Textbook state | Thread.State in Java | When it happens |
|---|---|---|
| Newborn | `NEW` | After `new Thread()`, before `start()` |
| Runnable | `RUNNABLE` | After `start()`, waiting for the CPU |
| Running | `RUNNABLE` | Executing on the CPU; Java does not show running and runnable separately |
| Blocked, timed | `TIMED_WAITING` | `sleep(ms)`, `wait(ms)`, `join(ms)` |
| Blocked, untimed | `WAITING` | `wait()` or `join()` with no time limit |
| Blocked for a lock | `BLOCKED` | Trying to enter a `synchronized` section held by another thread |
| Dead | `TERMINATED` | `run()` has finished |

Program: the state is printed at three fixed points. The thread sleeps for half a second, and `main` checks that it is asleep before printing.

```java
class SleepyThread extends Thread {
    public void run() {
        try {
            Thread.sleep(500);                   // enters TIMED_WAITING here
        } catch (InterruptedException e) {
            System.out.println("Interrupted");
        }
        System.out.println("Thread finished its work");
    }
}

public class LifeCycleDemo {
    public static void main(String[] args) throws InterruptedException {
        SleepyThread t = new SleepyThread();
        System.out.println("After new: " + t.getState());
        t.start();
        while (t.getState()!= Thread.State.TIMED_WAITING) {
            // spin until the thread is asleep
        }
        System.out.println("While asleep: " + t.getState());
        t.join();                                // main waits until t is dead
        System.out.println("After join: " + t.getState());
    }
}
```

Output:
```
After new: NEW
While asleep: TIMED_WAITING
Thread finished its work
After join: TERMINATED
```

> **Example: trace of LifeCycleDemo**

> 1. `new SleepyThread()`: the state is NEW.

> 2. `start()`: the thread becomes runnable, then calls `sleep(500)`, so it is TIMED_WAITING.

> 3. `main` spins until TIMED_WAITING, then prints it.

> 4. After about 500 ms the thread prints its message and ends. `join()` returns and the state is TERMINATED.

> Output: NEW, then TIMED_WAITING, then the thread message, then TERMINATED. RUNNABLE is not printed because the loop prints only when the state is TIMED_WAITING: it spins through RUNNABLE without printing anything.

> **Common mistake:** calling `start()` twice on the same thread object throws `IllegalThreadStateException`. Create a new object for each new thread. Calling `run()` directly does not start a thread either (see 3.9).

> **Quick recall** New, runnable, running, blocked, dead. `start()` leaves newborn, `run()` ending leaves running for dead. Java names: NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, TERMINATED.

### 3.9 Creating threads: Thread class and Runnable interface

A thread needs two things: the code it runs, which is `run()`, and a thread object that runs it. Java gives two ways to join them. (kaam kya karna hai aur kaun karega, dono ko jodna)

> **Definition:** A thread is created in one of two ways. Either the class **extends the Thread class** and overrides `run()`, or the class **implements the Runnable interface** and its object is passed to a `Thread` constructor. In both cases the thread starts only when `start()` is called.

**Fig 3.15 · The two ways to create a thread; both end with start()**

Diagram labels: Create a thread | Way 1: extend Thread | Way 2: implement Runnable

Draw it: one root box Create a thread, two child boxes Way 1 and Way 2, one code line under each child.

**Way 1: extending Thread**

- The class inherits `start()`, `join()`, `getName()` and the other `Thread` methods.
- The code that the thread runs goes in the **run()** method, which the class overrides.
- Java allows only one superclass, so a class that extends `Thread` cannot extend any other class.

**Way 2: implementing Runnable**

- **Runnable** has one method, `run()`. The class only describes the work.
- The work is handed to a thread with `new Thread(task)`, or `new Thread(task, "name")` to give a name.
- The same task object can be given to several Thread objects.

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

**Runnable** is generally the better choice, for the two reasons in the table: the class stays free to extend another class, and the work stays separate from the thread. This is the answer to the question "which one is advantageous?" in the past papers.

**Common methods of the Thread class**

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

Program 1, **extends Thread**: two thread objects of one class. Each `start()` is followed by `join()`, so the output is always in the same order.

```java
class CountThread extends Thread {
    String label;

    CountThread(String label) {
        this.label = label;
    }

    public void run() {                          // code that the new thread runs
        for (int i = 1; i <= 3; i++) {
            System.out.println(label + " count " + i);
        }
    }
}

public class ThreadClassDemo {
    public static void main(String[] args) throws InterruptedException {
        CountThread first = new CountThread("First");
        CountThread second = new CountThread("Second");
        first.start();                           // starts a new thread
        first.join();                            // main waits for first to finish
        second.start();
        second.join();
        System.out.println("Both threads finished");
    }
}
```

Output:
```
First count 1
First count 2
First count 3
Second count 1
Second count 2
Second count 3
Both threads finished
```

Program 2, **implements Runnable**: the task is passed to a Thread object, which is given the name Worker-1.

```java
class PrintTask implements Runnable {
    public void run() {
        System.out.println("Task runs in " + Thread.currentThread().getName());
    }
}

public class RunnableDemo {
    public static void main(String[] args) throws InterruptedException {
        PrintTask task = new PrintTask();
        Thread worker = new Thread(task, "Worker-1");   // Thread wraps the Runnable
        worker.start();
        worker.join();
        System.out.println("Main is " + Thread.currentThread().getName());
    }
}
```

Output:
```
Task runs in Worker-1
Main is main
```

Program 3, **start() against run()**: the same thread object is run once as a method call and once with start().

```java
class ShowName extends Thread {
    ShowName() {
        super("Worker-A");                       // name given to the Thread
    }

    public void run() {
        System.out.println("run() executed by " + Thread.currentThread().getName());
    }
}

public class StartRunDemo {
    public static void main(String[] args) throws InterruptedException {
        ShowName t = new ShowName();
        t.run();                                 // ordinary method call: runs in main
        t.start();                               // new thread: run() runs in Worker-A
        t.join();
        System.out.println("End of main");
    }
}
```

Output:
```
run() executed by main
run() executed by Worker-A
End of main
```

> **Common mistake:** `t.run()` does not create a thread. It runs in the thread that made the call. Only `start()` creates a new thread.

> **Common mistake:** two `start()` calls without a `join()` give threads that run side by side. Their lines may come out in either order, so the output is not fixed. The programs here call `join()` to keep the order fixed.

> **Quick recall** Extend Thread and override run(), or implement Runnable and pass it to new Thread(). Only start() creates a new thread. Runnable is preferred: it keeps the work separate and leaves the class free to extend another class.

### 3.10 Thread priority

Priority is a number that tells the scheduler which runnable thread to prefer. It is a hint, not an order. (priority = pehchaan ka sanket, pakka hukm nahi)

> **Definition: Thread priority** is an integer from 1 to 10 given to a thread. The thread scheduler uses it as a hint when it chooses which runnable thread gets the CPU next. Higher numbers mean higher priority.

**Fig 3.18 · Priority scale: 1 is the lowest, 10 the highest, 5 is the default for a new thread**

Diagram labels: MIN | NORM | MAX | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | default

Draw it: a horizontal line, ten small ticks numbered 1 to 10, the three named points MIN, NORM and MAX marked above it.

- Range: 1 to 10. The constants are `Thread.MIN_PRIORITY` = 1, `Thread.NORM_PRIORITY` = 5 and `Thread.MAX_PRIORITY` = 10.
- **setPriority(int)** sets the priority. **getPriority()** returns it.
- A value outside 1 to 10 makes `setPriority()` throw `IllegalArgumentException`.
- A new thread gets the priority of the thread that creates it. Threads created in `main` therefore start at 5, unless they are changed.
- Priority is a **hint** to the scheduler. The operating system decides the actual order, so a program must not depend on priority for its correct result.
- On a busy CPU, a higher priority thread may get more CPU time. It is not guaranteed.

> **Mnemonic One, Five, Ten**: MIN = 1, NORM = 5, MAX = 10 (ek, paanch, das).

Program: the priorities are set and read from `main`. The output is the same on every run. The program does not start the threads, because the order in which threads run cannot be fixed in a program that prints from them.

```java
class PriorityWork implements Runnable {
    public void run() {
        // nothing to do: only the priority is shown
    }
}

public class PriorityDemo {
    public static void main(String[] args) {
        System.out.println("main priority: " + Thread.currentThread().getPriority());
        Thread high = new Thread(new PriorityWork(), "High");
        Thread low = new Thread(new PriorityWork(), "Low");
        high.setPriority(Thread.MAX_PRIORITY);   // 10
        low.setPriority(Thread.MIN_PRIORITY);    // 1
        System.out.println(high.getName() + " priority: " + high.getPriority());
        System.out.println(low.getName() + " priority: " + low.getPriority());
        try {
            high.setPriority(11);                // outside the range 1 to 10
        } catch (IllegalArgumentException e) {
            System.out.println("11 is not allowed");
        }
        System.out.println("High still has " + high.getPriority());
    }
}
```

Output:
```
main priority: 5
High priority: 10
Low priority: 1
11 is not allowed
High still has 10
```

> **Common mistake:** a thread with priority 10 does not always run first, and two threads with the same priority do not take fixed turns. Priority is only a hint.

> **Quick recall** Priority 1 to 10, default 5 (NORM_PRIORITY). setPriority() sets, getPriority() reads, out of range gives IllegalArgumentException. Priority is a hint, not a guarantee.

### 3.11 Synchronization

When two threads change the same data at the same time, one update can be lost. Synchronization lets only one thread at a time run the code that touches that data. (ek waqt mein ek hi thread andar, baaki bahar intezaar mein)

> **Definition: Synchronization** is the control of access to shared data so that only one thread at a time executes a given block of code on an object. Each object has one **lock**, also called its **monitor**. A thread must hold that lock to enter a synchronized method or block.

**Race condition.** A race condition happens when the result depends on the timing of the threads. The statement `count++` is three steps: read the value, add 1, write the value back. If two threads interleave these steps, both can read the same old value, and one increment is lost.

**Fig 3.19 · Lost update: both threads read 5, so two increments leave the counter at 6**

Diagram labels: Thread A | Thread B | time | A reads counter = 5 | B reads counter = 5 | A writes counter = 6 | B writes counter = 6 | counter = 6, should be 7

Draw it: two columns headed Thread A and Thread B, four boxes in time order (reads, reads, writes, writes), one result box at the bottom.

> **Example: lost update, step by step (counter starts at 5)**

> 1. Thread A reads counter: 5.

> 2. Thread B reads counter: 5. A has not written yet.

> 3. A adds 1 and writes 6.

> 4. B adds 1 to its copy of 5 and writes 6, overwriting A.

> Two increments were done, but the counter is 6. The correct value is 7, so one update is lost.

**The two forms of synchronization**

- A **synchronized method** locks the whole method body on the object: `synchronized void increment() {... }`.
- A **synchronized block** locks only the statements inside its braces, on the object named in the brackets: `synchronized (obj) {... }`.
- The lock is released when the method or block ends, including when an exception leaves it.
- Every access to the shared data must be inside synchronized code that uses the same lock. Code that reads the data outside the lock can still see a wrong value.

**Fig 3.20 · Lock life cycle for one synchronized section, from entry to release**

Diagram labels: Thread reaches synchronized code | Gets the lock (monitor) of the object | Runs the code alone; other threads wait at the door | Lock released when the block or method ends | Next waiting thread gets the lock

Draw it: a vertical chain of five boxes, start and end boxes as ovals, the middle box highlighted.

| Basis | synchronized method | synchronized block |
|---|---|---|
| Syntax | `synchronized void m() {... }` | `synchronized (obj) {... }` |
| Lock object | The object itself (this) for an instance method | Any object named in the brackets |
| Locked code | The whole method body | Only the statements inside the braces |
| Use | Simple, when the whole method touches shared data | Keeps the lock short, or locks a chosen object |

Program 1, **synchronized method**: two threads each call `increment()` 1000 times on one shared object. The total is always 2000.

```java
class SharedCounter {
    int count = 0;
    synchronized void increment() { count++; }    // one thread at a time
}

class CounterThread extends Thread {
    SharedCounter shared;
    CounterThread(SharedCounter shared) { this.shared = shared; }
    public void run() { for (int i = 0; i < 1000; i++) shared.increment(); }
}

public class SyncCounterDemo {
    public static void main(String[] args) throws InterruptedException {
        SharedCounter c = new SharedCounter();
        CounterThread t1 = new CounterThread(c), t2 = new CounterThread(c);
        t1.start(); t2.start();
        t1.join(); t2.join();
        System.out.println("Final count: " + c.count);
    }
}
```

Output:
```
Final count: 2000
```

Program 2, **synchronized block**: the same job, with the lock taken inside `run()` on the shared Tally object.

```java
class Tally {
    int total = 0;
}

class TallyThread extends Thread {
    Tally tally;
    TallyThread(Tally tally) { this.tally = tally; }
    public void run() {
        for (int i = 0; i < 1000; i++) {
            synchronized (tally) { tally.total++; }    // lock the Tally object
        }
    }
}

public class SyncBlockDemo {
    public static void main(String[] args) throws InterruptedException {
        Tally t = new Tally();
        TallyThread a = new TallyThread(t), b = new TallyThread(t);
        a.start(); b.start();
        a.join(); b.join();
        System.out.println("Total: " + t.total);
    }
}
```

Output:
```
Total: 2000
```

Without `synchronized`, updates can be lost, so the same program can print less than 2000. How often this happens is unpredictable, so no output for that version is pasted here.

> **Common mistake:** locking on different objects does not protect anything. If thread A locks one Tally object and thread B locks another, the two threads never wait for each other. Both must lock the same object.

> **Quick recall** Race condition = result depends on timing; count++ is read, add, write. Synchronized method locks the whole method, synchronized block locks chosen statements. Both use the object's lock (monitor), released on exit.

### 3.12 Producer-consumer problem

One thread makes items, another thread uses them, and both share one slot. They must take turns: no taking from an empty slot, no overwriting a full one. (banane wala aur use karne wala, ek hi jagah par, bari bari se)

> **Definition:** The **producer-consumer problem** is the problem of coordinating a producer thread, which puts items into a shared buffer, and a consumer thread, which takes items out. The producer must wait when the buffer is full, the consumer must wait when it is empty, and each must wake the other when it changes the buffer.

**Fig 3.21 · Single-slot buffer between a producer and a consumer**

Diagram labels: Producer thread | put() waits while full | One shared slot | take() waits while empty | Consumer thread

Draw it: three boxes left to right, Producer, the shared slot in the middle, Consumer, with a labelled arrow on each side.

- The problem has two failures: the consumer can read an empty buffer, and the producer can overwrite an item that was not taken yet.
- The buffer's methods are **synchronized**, so only one thread at a time changes it (see 3.11).
- A thread that cannot continue calls **wait()**. It releases the lock and sleeps until another thread calls **notify()** or **notifyAll()**.
- **notify()** wakes one waiting thread. **notifyAll()** wakes all of them, and is safer when several producers or consumers wait on the same object.
- `wait()`, `notify()` and `notifyAll()` belong to the `Object` class. They must be called inside synchronized code, otherwise Java throws `IllegalMonitorStateException`.
- Put the `wait()` inside a `while` loop that tests the condition again after waking. A thread can wake up and still find the condition false.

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

Program: a single slot, a producer thread that puts 1 to 5, and `main` as the consumer. All prints happen inside the synchronized methods, so each "Consumed" line comes before the next "Produced" line. The output is the same on every run.

```java
class SingleSlot {
    int item; boolean full = false;              // full: true while an item waits
    synchronized void put(int v) throws InterruptedException {
        while (full) wait();                     // slot busy: wait for consumer
        item = v; full = true;
        System.out.println("Produced " + v);
        notify();                                // wake the consumer
    }
    synchronized void take() throws InterruptedException {
        while (!full) wait();                    // slot empty: wait for producer
        full = false;
        System.out.println("Consumed " + item);
        notify();                                // wake the producer
    }
}
class ProducerThread extends Thread {
    SingleSlot slot;
    ProducerThread(SingleSlot slot) { this.slot = slot; }
    public void run() {
        try {
            for (int i = 1; i <= 5; i++) slot.put(i);
        } catch (InterruptedException e) { System.out.println("Producer interrupted"); }
    }
}
public class ProdConsDemo {
    public static void main(String[] args) throws InterruptedException {
        SingleSlot slot = new SingleSlot();
        ProducerThread p = new ProducerThread(slot);
        p.start();
        for (int i = 1; i <= 5; i++) slot.take();    // main thread is the consumer
        p.join();
        System.out.println("All 5 items done");
    }
}
```

Output:
```
Produced 1
Consumed 1
Produced 2
Consumed 2
Produced 3
Consumed 3
Produced 4
Consumed 4
Produced 5
Consumed 5
All 5 items done
```

A single slot is the simplest case. A real buffer has several slots, and the same wait and notify steps apply.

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

A Java program gets data from outside (keyboard, file, network) and sends data outside (screen, file, network). Each route is a stream, a pipe with data flowing one way. (stream = nali, data ek hi direction me jata hai)

> **Definition: I/O** (input and output) is the transfer of data between a program and an external source or destination. A **stream** is a sequence of data that flows from a source to a destination in one direction. Java provides the classes for it in the **java.io** package.

**Fig 4.1 · Input stream carries data into the program; output stream carries data out of it**

Diagram labels: Source | keyboard, file, network | input stream | Java program | reads, processes, writes | output stream | Destination | screen, file, network

Draw it: three boxes in a row (Source, Java program, Destination) joined by two arrows. Write input stream on the left arrow and output stream on the right arrow.

- **Input** means data coming into the program. **Output** means data going out of the program to a device or a place.
- One stream works in one direction only. To read and write a file you need an input stream and an output stream.
- Typical sources and destinations: the keyboard, the monitor, a text or binary file, a network connection, another program.
- Java needs I/O for these jobs: accepting user input, displaying results, reading and creating files, storing application data, moving data between systems, and saving and restoring objects.
- **java.io** holds the classes for file handling, byte streams, character streams, buffering, data I/O and object serialization. **java.nio** is the newer package with buffers, channels, paths and asynchronous I/O. This unit covers java.io.

The working of a stream, step by step:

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

**Buffer** is the key speed idea. A program that writes one character at a time to a disk is slow, so the stream collects the data in a buffer and sends it in larger blocks.

**Fig 4.3 · A buffer collects small writes and sends them in one block**

Diagram labels: Program | write() calls | fills | Buffer | temporary memory | flush() or close() | Destination | file or screen

Draw it: three boxes in a row, Program, Buffer (the middle box, highlighted), Destination. Label the two arrows.

> **Example**

> Copy a file: the source file is read through an input stream, and the copy is written through an output stream.

> Two streams are needed, one per direction.

> One stream per direction, always.

> **Mnemonic** Input = Read (data comes in), Output = Write (data goes out). The program is always the middle box.

> **Common mistake:** A stream is not a file. A file is one possible source or destination. The keyboard, the network and another program are sources too.

> **Quick recall** I/O moves data between a program and a source or destination. A stream carries it one way, through a buffer when needed, and must be closed. Input stream = in to the program, output stream = out of the program.

### 4.2 Types of streams and stream classes

Java has two families of streams: one for raw bytes and one for text characters. Pick the family by the kind of data, then pick the class by the job. (binary = byte streams, text = character streams)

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

The four abstract base classes and their main methods. Each concrete class you use extends one of these.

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

Class hierarchy, byte side. Fig 4.5 is the input side and Fig 4.6 the output side.

**Fig 4.5 · InputStream hierarchy**

Diagram labels: InputStream | FileInputStream | FilterInputStream | base of the filter classes | BufferedInputStream | DataInputStream | ByteArrayInputStream | ObjectInputStream | PipedInputStream | SequenceInputStream

Draw it: InputStream on top. Six children in one row. Under FilterInputStream (the second child) draw two boxes.

**Fig 4.6 · OutputStream hierarchy**

Diagram labels: OutputStream | FileOutputStream | FilterOutputStream | base of the filter classes | BufferedOutputStream | DataOutputStream | PrintStream | ByteArrayOutputStream | ObjectOutputStream | PipedOutputStream

Draw it: OutputStream on top, five children, and three boxes under FilterOutputStream.

Class hierarchy, character side:

**Fig 4.7 · Reader hierarchy**

Diagram labels: Reader | BufferedReader | readLine() | InputStreamReader | bytes to characters | FileReader | CharArrayReader | StringReader | PipedReader

Draw it: Reader on top, five children in a row, FileReader under InputStreamReader.

**Fig 4.8 · Writer hierarchy**

Diagram labels: Writer | BufferedWriter | OutputStreamWriter | characters to bytes | FileWriter | CharArrayWriter | StringWriter | PrintWriter | PipedWriter

Draw it: Writer on top, six children in a row, FileWriter under OutputStreamWriter.

Important concrete classes, one line each:

- **FileInputStream / FileOutputStream**: read or write bytes of a file.
- **BufferedInputStream / BufferedOutputStream**: the same bytes through an internal buffer, which is faster.
- **DataInputStream / DataOutputStream**: read and write Java primitive types (int, float, double, boolean, char, long) in binary form.
- **ObjectInputStream / ObjectOutputStream**: read and write whole objects (serialization, topic 4.8).
- **InputStreamReader**: the bridge from bytes to characters. **FileReader** is a shortcut for reading a text file.
- **BufferedReader**: reads text quickly and returns a whole line with readLine().
- **FileWriter**: writes characters to a text file. **BufferedWriter** buffers it, and newLine() writes a line break.
- **PrintWriter**: writes formatted text with print, println and printf.
- **StringReader / StringWriter** and the ByteArray classes work in memory, with no file.
- **PrintStream**: the type of System.out and System.err.

Program: byte stream and character stream, both in memory, so no file is needed.

```java
import java.io.*;

public class ByteCharDemo {
    public static void main(String[] args) throws IOException {
        // Byte stream: reads 8-bit bytes
        ByteArrayInputStream bin = new ByteArrayInputStream("Java".getBytes());
        int b;
        System.out.print("Bytes: ");
        while ((b = bin.read())!= -1) {
            System.out.print(b + " ");
        }
        System.out.println();
        // Character stream: reads 16-bit chars
        StringReader sr = new StringReader("Hi");
        int c;
        System.out.print("Chars: ");
        while ((c = sr.read())!= -1) {
            System.out.print((char) c + " ");
        }
        System.out.println();
    }
}
```

Output:
```
Bytes: 74 97 118 97
Chars: H i
```

> **Example**

> "Java".getBytes() gives the bytes 74, 97, 118, 97 (the ASCII codes of J, a, v, a).

> read() returns each byte as an int. The loop stops when it gets -1 (end of data).

> Byte stream output: 74 97 118 97. Character stream output: H i.

> **Mnemonic** Names that end in `Stream` handle bytes. Names that end in `Reader` or `Writer` handle characters.

> **Common mistake:** The class notes draw DataInputStream under BufferedInputStream, and DataOutputStream under BufferedOutputStream. That is wrong. The Data and Buffered classes are sibling subclasses of FilterInputStream and FilterOutputStream (Fig 4.5 and Fig 4.6).

> **Common mistake:** read() returns an int, not a char. Cast it with (char) before printing it as a letter. Printing it without the cast shows the code, for example 65 for A.

> **Quick recall** Byte streams (InputStream, OutputStream) move 8-bit binary data. Character streams (Reader, Writer) move 16-bit text. Buffered classes add a buffer, Data classes handle primitive types, and InputStreamReader bridges bytes to characters.

### 4.3 The predefined streams

Every Java program starts with three streams already open. You never create them; you only use them. (ready-made nali: keyboard se input, screen par output aur error)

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

- **System** is in java.lang, so no import is needed to write System.out or System.err.
- **System.in** is connected to the keyboard by default. Its methods read bytes, so for text input you wrap it (see topic 4.4).
- **System.out** and **System.err** both print to the screen by default, but they are separate streams. Error messages sent to System.err can be redirected on their own, while normal output keeps going to the screen.
- In this JDK the object behind System.in is a `java.io.BufferedInputStream`. The static type is InputStream, which is the type the class notes use. The program below prints the runtime class.

Program: the three streams, with the error line printed last.

```java
public class PredefinedDemo {
    public static void main(String[] args) {
        // the class of each predefined stream object
        System.out.println("System.in is an object of " + System.in.getClass().getName());
        System.out.println("System.out is an object of " + System.out.getClass().getName());
        // error output goes to System.err
        System.err.println("This line goes to System.err");
    }
}
```

Output:
```
System.in is an object of java.io.BufferedInputStream
System.out is an object of java.io.PrintStream
This line goes to System.err
```

> **Mnemonic** I, O, E: In is the keyboard, Out is the screen, Error is the error output.

> **Common mistake:** System.in is an input stream, so it has read() methods that return bytes. It has no nextLine() or readLine(). Those come from the wrapper classes (BufferedReader, Scanner) built on top of it.

> **Quick recall** System.in (InputStream, keyboard), System.out (PrintStream, screen), System.err (PrintStream, error output). All three open automatically, and System is in java.lang.

### 4.4 Reading from and writing to the console

Keyboard input in Java comes in four sizes: one byte, one line, one token, or one password. Pick the tool by what you want back. (byte, line, token, password)

> **Definition: Console input** is reading data typed at the keyboard. The ways are **System.in.read()** (one byte), a **BufferedReader** around System.in (whole lines), a **Scanner** (typed tokens and lines, from java.util) and a **Console** (java.io, mainly for passwords). **Console output** uses System.out with print, println and printf.

**Fig 4.10 · Four ways to read keyboard input, each returns a different amount of data**

Diagram labels: Reading from the keyboard | System.in.read() | one byte | BufferedReader | readLine(), one line | Scanner | next, nextInt, nextLine | Console | readLine, readPassword

Draw it: one root box, four leaf boxes under it. Write the method and the amount it reads in each leaf.

#### (a) System.in.read(): one byte at a time

- It returns an **int** holding the byte value. Cast it with `(char)` to see the letter.
- It returns -1 at end of input.
- It reads one byte per call, so it is not practical for whole words. It throws IOException, so the method needs `throws IOException` or a try block.

Input typed: A

```java
import java.io.*;

public class ConsoleReadByte {
    public static void main(String[] args) throws IOException {
        System.out.println("Enter a character:");
        int ch = System.in.read();          // reads ONE byte, returns int
        System.out.println("Character: " + (char) ch);
    }
}
```

Output:
```
Enter a character:
Character: A
```

#### (b) BufferedReader with InputStreamReader: whole lines

- **InputStreamReader** converts the bytes of System.in into characters.
- **BufferedReader** wraps it, buffers the data and gives **readLine()**, which returns one whole line as a String. It returns null at end of input.
- readLine() always returns a String. For a number, convert it with `Integer.parseInt()`.
- readLine() throws IOException.

Input typed: Amit, then 20

```java
import java.io.*;

public class ConsoleBufferedReader {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        System.out.println("Enter your name:");
        String name = br.readLine();                 // whole line as String
        System.out.println("Enter your age:");
        int age = Integer.parseInt(br.readLine());   // String to int
        System.out.println("Welcome " + name + ", next year you will be " + (age + 1));
    }
}
```

Output:
```
Enter your name:
Enter your age:
Welcome Amit, next year you will be 21
```

#### (c) Scanner: tokens and lines

- Import it with `import java.util.Scanner;`. Scanner(System.in) throws no checked exception. Scanner(File), used for files, throws FileNotFoundException, which is checked.
- **next()** reads one token, up to the next space. **nextLine()** reads the rest of the current line, spaces included, and can return an empty string.
- **nextInt()**, nextFloat(), nextDouble(), nextBoolean() and nextLong() read one typed value.
- After nextInt() the Enter key (newline) is still in the input. A nextLine() call then reads that empty newline. Fix: call nextLine() once more to eat it (Fig 4.11).

**Fig 4.11 · Why the first nextLine() after nextInt() returns an empty string**

Diagram labels: User types 20, then Enter | nextInt() reads 20 and stops before the newline | The newline stays in the input | Extra nextLine() reads the empty rest of that line | Next nextLine() reads New Delhi | Done

Draw it: two ovals (start and end), four boxes in a column between them, the second box highlighted.

Input typed: Amit Kumar, then 20, then New Delhi

```java
import java.util.Scanner;

public class ConsoleScannerDemo {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String first = sc.next();            // one token: "Amit"
        String rest = sc.nextLine();         // rest of the same line: " Kumar"
        System.out.println("next(): [" + first + "]");
        System.out.println("rest of line: [" + rest + "]");
        int age = sc.nextInt();              // leaves the newline behind
        sc.nextLine();                       // eat the leftover newline
        String city = sc.nextLine();         // whole line
        System.out.println("age: " + age + ", city: " + city);
        sc.close();
    }
}
```

Output:
```
next(): [Amit]
rest of line: [ Kumar]
age: 20, city: New Delhi
```

| Method | Reads | Returns |
|---|---|---|
| next() | one token (up to whitespace) | String |
| nextLine() | rest of the line, spaces included | String |
| nextInt() | one integer token | int |
| nextFloat() / nextDouble() | one decimal token | float / double |
| nextBoolean() / nextLong() | one boolean / long token | boolean / long |

> **Common mistake:** Without the extra nextLine() in the program above, the output is `age: 20, city: ` with an empty city. The newline after 20 was read as the city.

#### (d) Console: passwords and prompts

- **System.console()** returns a Console object, or null when the program is not attached to an interactive terminal. For example, it is null when input and output are redirected (as in the output below), and it can be null inside some IDEs (the class notes mention this).
- **readLine(prompt)** shows the prompt and returns a String.
- **readPassword(prompt)** returns a char[] and does not show the typed characters. A char[] can be overwritten after use. A String stays in memory until the garbage collector removes it.
- Always check for null before using the Console.

```java
import java.io.Console;

public class ConsoleFallbackDemo {
    public static void main(String[] args) {
        Console con = System.console();
        if (con == null) {
            System.out.println("Console is not available (not a terminal)");
            return;
        }
        String name = con.readLine("Enter name: ");
        char[] pass = con.readPassword("Enter password: ");
        con.printf("Welcome %s, password has %d characters%n", name, pass.length);
    }
}
```

Output:
```
Console is not available (not a terminal)
```

The output above is the fallback that runs when System.console() is null. In a real terminal, the program shows Enter name:, reads the name, then reads the password without showing it, and prints the welcome line.

#### (e) Which input method to use

| Method | Package | Reads | Checked exception | Typical use |
|---|---|---|---|---|
| System.in.read() | java.io | one byte | IOException | single characters |
| BufferedReader.readLine() | java.io | one line | IOException | text lines, long input |
| Scanner | java.util | tokens and lines | none for Scanner(System.in); Scanner(File) throws FileNotFoundException | numbers and words |
| Console | java.io | one line or password | none | passwords, real terminal only |

> **Mnemonic** Byte, Line, Token, Password: System.in.read() gets a byte, BufferedReader gets a line, Scanner gets a token, Console gets a password.

#### (f) Console output: print, println and printf

- **print()** writes the value and leaves the cursor on the same line.
- **println()** writes the value and moves to the next line.
- **printf()** writes formatted text. It adds a newline only if the format has %n.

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

```java
public class PrintfDemo {
    public static void main(String[] args) {
        String name = "Rahul";
        int age = 20;
        double marks = 85.567;
        System.out.print("Hello ");            // no newline
        System.out.print("Java");
        System.out.println();                  // ends the line
        System.out.println("Hello again");
        System.out.printf("Name: %s%nAge: %d%nMarks: %.2f%n", name, age, marks);
        System.out.printf("Char: %c, Bool: %b, Hex of 255: %x%n", 'A', true, 255);
    }
}
```

Output:
```
Hello Java
Hello again
Name: Rahul
Age: 20
Marks: 85.57
Char: A, Bool: true, Hex of 255: ff
```

> **Example**

> Value 85.567 with %.2f: keep two digits after the point, 85.56.

> The third digit is 7, which is 5 or more, so round up.

> Output 85.57.

> **Common mistake:** printf("%d", 85.5) compiles but fails at run time with IllegalFormatConversionException (d!= java.lang.Double). Use %f or %.2f for a double, and %d only for an integer.

> **Quick recall** Keyboard: System.in.read() gives one byte, BufferedReader.readLine() one line, Scanner next and nextInt tokens (add nextLine() after nextInt()), Console a password. Output: print no newline, println newline, printf formatted with %n for a newline.

### 4.5 The File class

A File object is only a path name. Making the object does not make a file on disk. (object = naam ka tag, file = disk par asli cheez)

> **Definition:** The **File** class (package `java.io`) represents a file or a directory path. It gives information about that path and can create or delete the entry. It does not read or write the data inside the file; the stream classes do that.

**Fig 4.13 · A File object is a path; the file appears on disk only when createNewFile() or an output stream creates it**

Diagram labels: new File("notes.txt") | object in memory only | createNewFile() | notes.txt | file on disk

Draw it: three boxes in a row, the first labelled "object in memory only", an arrow labelled createNewFile(), then the box "notes.txt on disk".

- **Constructors**: `File(String pathname)`, `File(String parent, String child)` and `File(File parent, String child)`. The path can be relative (`notes.txt`, taken from the folder where the program runs) or absolute (a full path from the root).
- **Creating the object creates nothing**. `exists()` is false for a new object whose file was never made.
- **createNewFile()** makes an empty file and returns `true`. If the file is already there it returns `false` and changes nothing, so it never overwrites data.
- Most methods return a **boolean** (true or false). `length()` returns a `long`, the size in bytes; it gives 0 for an empty or missing file.
- `delete()` removes a file or an **empty** directory. A folder that still holds files cannot be deleted; `delete()` returns false.
- `list()` returns a `String[]` with the names inside a directory. For a plain file it returns `null`.
- `createNewFile()` throws the checked `IOException`, so the method using it must declare `throws IOException` or catch it.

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

Program 1: create, check and delete one file.

```java
// ready to run: needs no input and creates notes.txt itself
import java.io.*;

public class FileMethodsDemo {
    public static void main(String[] args) throws IOException {
        File f = new File("notes.txt");           // only the object, no file yet
        System.out.println("Exists before: " + f.exists());
        System.out.println("Created: " + f.createNewFile());
        System.out.println("Created again: " + f.createNewFile());
        System.out.println("Name: " + f.getName());
        System.out.println("Is file: " + f.isFile());
        System.out.println("Is directory: " + f.isDirectory());
        System.out.println("Length: " + f.length() + " bytes");
        System.out.println("Can read: " + f.canRead());
        System.out.println("Can write: " + f.canWrite());
        System.out.println("Deleted: " + f.delete());
        System.out.println("Exists after: " + f.exists());
    }
}
```

Output:
```
Exists before: false
Created: true
Created again: false
Name: notes.txt
Is file: true
Is directory: false
Length: 0 bytes
Can read: true
Can write: true
Deleted: true
Exists after: false
```

> **Example**

> Line 1 is false because the object was made but no file exists yet.

> Line 3 is false because createNewFile() finds notes.txt already there and does nothing.

> The length is 0 because the file was created empty and nothing was written.

> A File object describes a path; the disk changes only when a method such as createNewFile() or delete() runs.

Program 2: a folder with one file. The file is listed, then removed before the folder, because a folder must be empty to be deleted.

```java
// ready to run: creates the folder mydir and removes it again
import java.io.*;

public class DirListDemo {
    public static void main(String[] args) throws IOException {
        File dir = new File("mydir");
        System.out.println("Made folder: " + dir.mkdir());
        System.out.println("Is directory: " + dir.isDirectory());
        File f = new File(dir, "one.txt");          // path = mydir/one.txt
        f.createNewFile();
        String[] names = dir.list();                // names inside the folder
        System.out.println("Entries: " + names.length);
        for (String n: names) {
            System.out.println("  " + n);
        }
        System.out.println("Delete folder while not empty: " + dir.delete());
        System.out.println("Delete file: " + f.delete());
        System.out.println("Delete folder: " + dir.delete());
    }
}
```

Output:
```
Made folder: true
Is directory: true
Entries: 1
  one.txt
Delete folder while not empty: false
Delete file: true
Delete folder: true
```

> **Common mistake:** thinking `new File("data.txt")` creates data.txt, or that `delete()` throws an error for a folder that is not empty. The object is only a path, and a failed delete returns false without an exception.

> **Quick recall** File = path plus file-system information (exists, length, list, delete). Creating the object creates nothing; createNewFile() makes an empty file; the data itself is read and written by streams.

### 4.6 Reading and writing files with byte streams

A byte stream moves the file one byte at a time, so the same code works for text, images or a PDF. (byte = 8 bits, file ka kachcha data)

> **Definition:** A **byte stream** reads or writes data as 8-bit bytes. For files the classes are `FileInputStream` (input) and `FileOutputStream` (output). The data streams `DataInputStream` and `DataOutputStream` add typed reading and writing of `int`, `double`, `boolean` and `String`.

**Fig 4.15 · Writing with a byte stream: open, write the bytes, close**

Diagram labels: Start | Open FileOutputStream("name") | creates the file, or overwrites it | write(byte) or write(byte[]) | close() | Stop

Draw it: vertical flowchart, oval Start at the top, three boxes (Open, write, close), oval Stop at the bottom; shade the write box.

- **FileOutputStream("name")** creates the file, or overwrites it if it exists. `FileOutputStream("name", true)` appends instead.
- **write(int b)** writes one byte. Only the low 8 bits of the int are used, so `write(65)` writes the byte of 'A'.
- **write(byte[] b)** writes the whole array; `write(byte[] b, int off, int len)` writes `len` bytes from position `off`.
- A String must be turned into bytes first: `"text".getBytes()` returns a `byte[]`.
- **FileInputStream("name")** opens a file for reading. A missing file throws `FileNotFoundException`, a subclass of `IOException`.
- **read()** returns the next byte as an int from 0 to 255, and **-1** at the end of the file. The value -1 is outside 0 to 255, so it can never be real data.
- `read(byte[] b)` fills the array and returns how many bytes it read, or -1 at the end.
- `close()` releases the file. FileOutputStream does not buffer, so `flush()` does nothing useful on it; flush() matters for buffered streams such as BufferedOutputStream.

**Fig 4.16 · Reading loop: read() gives one byte per call; if the value is not -1, print it and read again; at -1 close the stream**

Diagram labels: Start | Open FileInputStream | ch = read() | ch == -1? | print (char) ch | close() | Stop | no | yes

Draw it: a column of Start, Open, read, a diamond for the -1 test, close and Stop; a box print (char) ch to the right of the diamond with a no arrow, and a loop arrow from it back up to the read box.

**Fig 4.17 · File copy: bytes flow from the source through a buffer array into the copy**

Diagram labels: source.txt | existing file | FileInputStream | read(buffer) | byte[1024] buffer | FileOutputStream | write(buffer, 0, n) | copy.txt | new file

Draw it: five boxes in a row, left to right, with arrows; mark the middle box as the buffer.

Program 1: write "Hi" and then one byte with `write(65)`, read the bytes back and show each value.

```java
// ready to run: creates bytes.txt itself, no input
import java.io.*;

public class ByteWriteReadDemo {
    public static void main(String[] args) throws IOException {
        FileOutputStream fout = new FileOutputStream("bytes.txt");
        fout.write("Hi".getBytes());          // 2 bytes: 72 and 105
        fout.write(65);                       // 1 byte: 65 is 'A'
        fout.close();

        FileInputStream fin = new FileInputStream("bytes.txt");
        int ch;
        while ((ch = fin.read())!= -1) {     // -1 means end of file
            System.out.println((char) ch + " = " + ch);
        }
        fin.close();
    }
}
```

Output:
```
H = 72
i = 105
A = 65
```

**Fig 4.18 · A data stream wraps a byte stream and turns typed values into bytes**

Diagram labels: Program data | int, double, boolean, String | DataOutputStream / DataInputStream | writeInt(), writeDouble(), writeBoolean(), writeUTF() | FileOutputStream / FileInputStream | raw bytes, one at a time or as an array | File on disk | binary bytes, not readable as plain text

Draw it: four stacked bars from top to bottom: Program data, DataOutputStream / DataInputStream, FileOutputStream / FileInputStream, File on disk.

Program 2: copy a file. The program creates the source file first, then copies it in blocks of up to 1024 bytes.

```java
// ready to run: creates source.txt itself, then copies it
import java.io.*;

public class ByteCopyDemo {
    public static void main(String[] args) throws IOException {
        FileOutputStream out = new FileOutputStream("source.txt");
        out.write("Byte streams copy any file.".getBytes());
        out.close();

        FileInputStream in = new FileInputStream("source.txt");
        FileOutputStream copy = new FileOutputStream("copy.txt");
        byte[] buffer = new byte[1024];
        int n;
        int total = 0;
        while ((n = in.read(buffer))!= -1) {  // n = bytes actually read
            copy.write(buffer, 0, n);          // write only those n bytes
            total += n;
        }
        in.close();
        copy.close();
        System.out.println("Bytes copied: " + total);
        System.out.println("Copy size: " + new File("copy.txt").length() + " bytes");
    }
}
```

Output:
```
Bytes copied: 27
Copy size: 27 bytes
```

Program 3: a data stream writes an int, a double, a boolean and a String. The program reads them back in the same order.

```java
// ready to run: creates data.bin itself, no input
import java.io.*;

public class DataStreamDemo {
    public static void main(String[] args) throws IOException {
        DataOutputStream dout = new DataOutputStream(new FileOutputStream("data.bin"));
        dout.writeInt(101);                    // 4 bytes
        dout.writeDouble(90.5);                // 8 bytes
        dout.writeBoolean(true);               // 1 byte
        dout.writeUTF("Rahul");                // 2-byte length + 5 bytes of text
        dout.close();

        DataInputStream din = new DataInputStream(new FileInputStream("data.bin"));
        int roll = din.readInt();              // same order as written
        double marks = din.readDouble();
        boolean passed = din.readBoolean();
        String name = din.readUTF();
        din.close();
        System.out.println("Roll: " + roll);
        System.out.println("Marks: " + marks);
        System.out.println("Passed: " + passed);
        System.out.println("Name: " + name);
        System.out.println("File size: " + new File("data.bin").length() + " bytes");
    }
}
```

Output:
```
Roll: 101
Marks: 90.5
Passed: true
Name: Rahul
File size: 20 bytes
```

| Method (output) | Bytes written | Matching read method |
|---|---|---|
| `writeInt()` | 4 | `readInt()` |
| `writeDouble()` | 8 | `readDouble()` |
| `writeBoolean()` | 1 | `readBoolean()` |
| `writeUTF()` | 2 (length) + number of bytes of the text | `readUTF()` |
| FileOutputStream `write(int)` | 1 (only the low 8 bits) | FileInputStream `read()` |

> **Example**

> Size of data.bin in Program 3: int 4 + double 8 + boolean 1 + writeUTF "Rahul" (2 + 5) = 4 + 8 + 1 + 7.

> Total = 20 bytes.

> The file is 20 bytes long, and the program prints "File size: 20 bytes".

> **Mnemonic Four, Eight, One**: writeInt takes 4 bytes, writeDouble takes 8 bytes, writeBoolean takes 1 byte.

> **Common mistake:** writing `byte b = (byte) fin.read();`. A real byte value of 255 becomes -1 after the cast, so the loop stops early. Keep the result in an `int`, as the program does.

> **Common mistake:** reading data types in a different order from the writing order (for example readDouble before readInt). The values come out wrong, or an EOFException is thrown.

> **Quick recall** FileOutputStream.write sends bytes; FileInputStream.read returns 0 to 255 per call and -1 at end of file. DataOutputStream writes int (4), double (8), boolean (1), UTF (2 + length); read them back in the same order.

### 4.7 Reading and writing files with character streams

A character stream takes text as characters, so a String goes straight into the file with no byte conversion. (character = ek akshar, Reader = padhne wala, Writer = likhne wala)

> **Definition:** A **character stream** reads or writes 16-bit Unicode characters. The abstract classes are `Reader` (input) and `Writer` (output), and they work in characters. The bytes of a file are turned into characters, and back, by the bridge classes `InputStreamReader` and `OutputStreamWriter`. `FileReader` and `FileWriter` use these bridge classes inside, with the platform's default encoding. The file classes are `FileReader` and `FileWriter`; `BufferedReader`, `BufferedWriter` and `PrintWriter` add buffering and extra methods.

**Fig 4.19 · Wrapping: the program talks to BufferedWriter, which passes text to FileWriter, which writes bytes to the disk**

Diagram labels: Program | write(String) | BufferedWriter | keeps text in a buffer | FileWriter | chars to bytes | student.txt | file on disk

Draw it: four boxes in a row, left to right, arrows between them; write the small labels under the boxes.

- **FileWriter("name")** creates the file, or **overwrites** it. `FileWriter("name", true)` is **append mode**: new text goes after the old text (Fig 4.20).
- `write(String)` writes text. FileWriter has no newline method, so put `\n` inside the string.
- **FileReader("name")** with `read()` returns one character at a time as an int, and -1 at the end. It reads characters, not lines.
- **BufferedWriter** holds text in memory and writes it in larger pieces. `newLine()` writes the line separator of the platform (\n on Linux, \r\n on Windows).
- **BufferedReader.readLine()** returns one line without its line terminator, and **null** at the end of the file.
- **PrintWriter** offers `print()`, `println()` and `printf()`, the same as System.out. Its methods do not throw IOException; an error only sets a flag that `checkError()` reports. The constructor `PrintWriter(String)` does throw the checked FileNotFoundException.
- **Scanner(File)** reads a file in tokens: `hasNextLine()` and `nextLine()` for lines, `next()` and `nextInt()` for single items. The constructor throws the checked FileNotFoundException, so the method must declare or catch it.
- **Close the writer.** A BufferedWriter or FileWriter keeps some text in memory. If close() is not called, that text may never reach the file. `flush()` pushes the buffer out without closing. It matters for buffered writers such as BufferedWriter and PrintWriter; a FileOutputStream does not buffer, so its flush() does nothing useful.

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

Important: use byte streams for binary data and character streams for text. Choosing the correct stream keeps the data intact.

**Fig 4.20 · Overwrite and append modes of FileWriter**

Diagram labels: Overwrite (default) | Append

Draw it: two boxes side by side; in the left one show a file with old text replaced, in the right one old text followed by new text.

Program 1: write two lines, append a third line, then read the whole file back character by character.

```java
// ready to run: creates student.txt itself, no input
import java.io.*;

public class CharWriteAppendDemo {
    public static void main(String[] args) throws IOException {
        FileWriter fw = new FileWriter("student.txt");       // creates or overwrites
        fw.write("Student Name: Rahul\n");
        fw.write("Course: Java\n");
        fw.close();

        fw = new FileWriter("student.txt", true);            // true = append mode
        fw.write("Result: Pass\n");
        fw.close();

        FileReader fr = new FileReader("student.txt");
        int ch;
        while ((ch = fr.read())!= -1) {                     // one character per call
            System.out.print((char) ch);
        }
        fr.close();
    }
}
```

Output:
```
Student Name: Rahul
Course: Java
Result: Pass
```

**Fig 4.21 · try-with-resources: the resource named in the brackets is closed when the block ends**

Diagram labels: Start | Use the resource: write, newLine | Stop

Draw it: vertical flowchart, oval Start and Stop, three boxes between; shade the middle box.

Program 2: write two lines with a BufferedWriter, then read them with a BufferedReader in a readLine loop.

```java
// ready to run: creates data.txt itself, no input
import java.io.*;

public class BufferedFileDemo {
    public static void main(String[] args) throws IOException {
        BufferedWriter bw = new BufferedWriter(new FileWriter("data.txt"));
        bw.write("Java I/O");
        bw.newLine();                         // platform line separator
        bw.write("Buffered Writer Example");
        bw.newLine();
        bw.close();                           // flushes the buffer to the file

        BufferedReader br = new BufferedReader(new FileReader("data.txt"));
        String line;
        int count = 0;
        while ((line = br.readLine())!= null) {   // null = end of file
            count++;
            System.out.println(count + ": " + line);
        }
        br.close();
    }
}
```

Output:
```
1: Java I/O
2: Buffered Writer Example
```

Program 3: PrintWriter inside try-with-resources writes a formatted record, then a Scanner reads the file line by line.

```java
// ready to run: creates result.txt itself, no input
import java.io.*;
import java.util.Scanner;

public class PrintWriterDemo {
    public static void main(String[] args) throws IOException {
        try (PrintWriter pw = new PrintWriter("result.txt")) {
            pw.println("Name: Amit");
            pw.println("Roll No: 101");
            pw.printf("Marks: %.2f%n", 92.5);     // %n = line separator
        }                                         // pw is closed here
        Scanner sc = new Scanner(new File("result.txt"));
        while (sc.hasNextLine()) {
            System.out.println(sc.nextLine());
        }
        sc.close();
    }
}
```

Output:
```
Name: Amit
Roll No: 101
Marks: 92.50
```

Program 4: read a name and marks from the keyboard, write them to myfile.txt, then show the file. The input line is typed in the terminal; the checker feeds it from data-stdin.

Input typed: Amit, then 88

```java
// reads two lines from the keyboard (console input is in section 4.4)
import java.io.*;

public class KeyboardToFileDemo {
    public static void main(String[] args) throws IOException {
        BufferedReader kb = new BufferedReader(new InputStreamReader(System.in));
        System.out.println("Enter name:");
        String name = kb.readLine();
        System.out.println("Enter marks:");
        String marks = kb.readLine();
        BufferedWriter bw = new BufferedWriter(new FileWriter("myfile.txt"));
        bw.write("Name: " + name);
        bw.newLine();
        bw.write("Marks: " + marks);
        bw.newLine();
        bw.close();
        BufferedReader fr = new BufferedReader(new FileReader("myfile.txt"));
        String line;
        while ((line = fr.readLine())!= null) {
            System.out.println(line);
        }
        fr.close();
    }
}
```

Output:
```
Enter name:
Enter marks:
Name: Amit
Marks: 88
```

Program 5: write a three-line file, then count its lines, words and characters (the newline characters are counted as characters).

```java
// ready to run: creates sample.txt itself, no input
import java.io.*;

public class LineWordCharCount {
    public static void main(String[] args) throws IOException {
        BufferedWriter bw = new BufferedWriter(new FileWriter("sample.txt"));
        bw.write("Java is object oriented\n");
        bw.write("Files store data\n");
        bw.write("Readers read lines\n");
        bw.close();
        BufferedReader br = new BufferedReader(new FileReader("sample.txt"));
        String line;
        int lines = 0, words = 0, chars = 0;
        while ((line = br.readLine())!= null) {
            lines++;
            chars += line.length() + 1;             // +1 for the \n that readLine removed
            String t = line.trim();
            if (!t.isEmpty()) words += t.split("\\s+").length;   // words = pieces between spaces
        }
        br.close();
        System.out.println("Lines: " + lines);
        System.out.println("Words: " + words);
        System.out.println("Characters: " + chars);
    }
}
```

Output:
```
Lines: 3
Words: 10
Characters: 60
```

**Fig 4.22 · Counting program: write the file, read it line by line, add up three totals**

Diagram labels: Start | Write sample.txt (3 lines), close it | readLine() until null | lines++; words += pieces; chars += length + 1 | Print the three totals | Stop

Draw it: vertical flowchart with ovals at both ends and four boxes between; shade the readLine box and write "repeat until null" beside it.

General steps of every file program (class notes, section 10.6):

**Fig 4.23 · General steps of file handling: name the file, open it with a stream, read or write, close**

Diagram labels: Start | Specify the file path | Open the file with a File object and a stream | Select the I/O stream (byte or character) | Read data, or write data | Close the stream | Stop

Draw it: vertical flowchart with ovals at Start and Stop and five boxes between; shade the Select the I/O stream box and the Read data, or write data box.

> **Example**

> Line 1 "Java is object oriented" has 23 characters and 4 words; with its newline it adds 24 to chars.

> Line 2 "Files store data" has 16 characters and 3 words; with its newline it adds 17.

> Line 3 "Readers read lines" has 18 characters and 3 words; with its newline it adds 19.

> Total: lines 3, words 4 + 3 + 3 = 10, characters 24 + 17 + 19 = 60.

> Lines: 3, Words: 10, Characters: 60, as printed by Program 5.

> **Mnemonic Plain overwrites, true appends**: FileWriter("f") erases the file; FileWriter("f", true) adds to its end.

> **Common mistake:** calling `new FileWriter("student.txt")` again in a later run. The earlier text is erased. Use the second argument `true` to keep it.

> **Common mistake:** counting every newLine() as one character. On Windows newLine() writes two characters (\r\n), so the character count changes. Program 5 writes \n directly, so each line adds exactly 1.

> **Common mistake:** using FileReader's read() to get lines. It returns one character, not one line; use BufferedReader.readLine().

> **Quick recall** FileWriter/FileReader handle chars; add true for append; BufferedWriter gives newLine(), BufferedReader gives readLine() (null at end); PrintWriter gives printf and no IOException; close (or try-with-resources) saves the buffer.

### 4.8 Object serialization

Serialization turns an object's current state into a stream of bytes, so the object can be stored in a file or sent over a network and rebuilt later. (object ko bytes mein todna, phir wapas jodna)

> **Definition: Serialization** is the process of converting the state of a Java object into a byte stream. **Deserialization** is the reverse: the byte stream is converted back into an object. A class takes part when it implements the marker interface `Serializable` (package `java.io`).

**Fig 4.24 · Serialization: the object passes through ObjectOutputStream and leaves as a byte stream**

Diagram labels: Java object | state in memory | Serializable | class allowed | ObjectOutputStream | writeObject() | byte stream | bytes | File or network

Draw it: five boxes in a row with arrows, the box names and small labels as shown; shade the byte stream box.

Uses of serialization (class notes, section 12.3):

1. Saving object state permanently.
2. Transferring objects across a network.
3. Storing objects in files.
4. Supporting caching.
5. Sending objects between Java applications.
6. Saving application sessions.
- **Serializable** is a marker interface: it declares no methods. It only tells Java that the class may be saved.
- Every object reached through a field must also be serializable. String and the wrapper classes already are. If one is not, `writeObject()` throws `NotSerializableException`.
- **ObjectOutputStream(out)** wraps a byte stream such as a FileOutputStream. `writeObject(obj)` writes the object and every object it refers to.
- **ObjectInputStream(in)** wraps a FileInputStream. `readObject()` returns an `Object`, so the result must be cast to the class.
- The stream stores no names. Objects must be read back in the same order in which they were written.
- Reading needs the class at run time. A missing class throws `ClassNotFoundException`, which is a checked exception.
- The constructor of a serializable class does not run when an object is read back. The field values come from the file.
- **transient** fields are not saved. After reading they get the default value (0, null or false).
- **static** fields are not saved, because they belong to the class and not to the object. Reading shows the value the static field has at that moment.
- **serialVersionUID** is a version number of the class, written as `private static final long serialVersionUID = 1L;`. If the class changes and the number no longer matches the file, reading throws `InvalidClassException`.

Steps to serialize and deserialize:

1. Make the class implement `Serializable`.
2. Create the object with `new`.
3. Open an `ObjectOutputStream` on a `FileOutputStream`.
4. Call `writeObject(obj)` once for each object, then `close()`.
5. Open an `ObjectInputStream` on a `FileInputStream`.
6. Call `readObject()` in the same order, cast each result, then `close()`.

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

Program 1: serialize two Student objects into student.dat, then read them back in the same order. The class notes split this into two programs (12.6 writes, 13.4 reads); here both happen in one run.

```java
// ready to run: creates student.dat itself, no input
import java.io.*;

class StudentData implements Serializable {
    int rollNo; String name; double marks;
    StudentData(int r, String n, double m) { rollNo = r; name = n; marks = m; }
}

public class SerialDemo {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("student.dat"));
        out.writeObject(new StudentData(101, "Rahul", 90.5));   // object 1
        out.writeObject(new StudentData(102, "Riya", 78.0));    // object 2
        out.close();

        ObjectInputStream in = new ObjectInputStream(new FileInputStream("student.dat"));
        StudentData a = (StudentData) in.readObject();           // same order as written
        StudentData b = (StudentData) in.readObject();
        in.close();
        System.out.println(a.rollNo + " " + a.name + " " + a.marks);
        System.out.println(b.rollNo + " " + b.name + " " + b.marks);
    }
}
```

Output:
```
101 Rahul 90.5
102 Riya 78.0
```

Program 2: a transient field and a static field. The static value is changed before reading, which shows that it is not restored from the file.

```java
// ready to run: creates acc.dat itself, no input
import java.io.*;

class BankAccount implements Serializable {
    private static final long serialVersionUID = 1L;    // version of this class
    static String bank = "Old Bank";                    // static: not saved
    String user;
    transient String pin;                               // transient: not saved
    BankAccount(String u, String p) { user = u; pin = p; }
}

public class TransientStaticDemo {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("acc.dat"));
        out.writeObject(new BankAccount("Asha", "4321"));
        out.close();
        BankAccount.bank = "New Bank";                      // change the static field
        ObjectInputStream in = new ObjectInputStream(new FileInputStream("acc.dat"));
        BankAccount a = (BankAccount) in.readObject();
        in.close();
        System.out.println("User: " + a.user);
        System.out.println("PIN: " + a.pin);                // transient: default value
        System.out.println("Bank: " + BankAccount.bank);    // static: current class value
    }
}
```

Output:
```
User: Asha
PIN: null
Bank: New Bank
```

> **Example**

> The constructor sets pin = "4321", but pin is transient, so the file holds only user = "Asha".

> After readObject(), the pin field is not in the file, so it has the default value of a String, which is null.

> bank is static, so it is not in the file; the program changed it to "New Bank" before reading, and that is the value printed.

> Output: User: Asha, PIN: null, Bank: New Bank.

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
