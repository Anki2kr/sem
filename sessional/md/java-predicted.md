BCG-301-V · BCA SEMESTER V

# Java Programming

Predicted questions · end-semester · 75 marks = 10 × 1.5 + 4 × 15 · Full notes: java-full-notes.html

## Predicted questions End-semester · 15-mark answers

Paper: Q1 = 10 × 1.5 marks over the whole syllabus, then any 4 of 6 questions × 15 marks. Each answer below is written to the 15-mark length and says what to keep when a smaller part is asked.

### Why these questions

Eight earlier papers of this subject were checked. Each predicted question is a topic that recurs in them.

| Paper | Code | Paper ID | Evidence tier |
|---|---|---|---|
| Dec 2025, BCA (General) | BCG-301-V / BCA-23-301 | 311501 | GOLD (same code as this year) |
| Dec 2022, BCA | Object Technologies & Programming Using Java, BCA-17-301 | 311501 | STRONG (same slot) |
| Dec 2023, BCA | Object Technologies & Programming Using Java, BCA-17-301 | 311501 | STRONG (same slot) |
| Dec 2024, BCA | Object Technologies & Programming Using Java, BCA-17-301 | 311501 | STRONG (same slot) |
| Dec 2025, BCA | BCA-17-301 | 311508 | STRONG |
| Dec 2025, B.Sc (MAC) | same subject | 326507 | STRONG |
| May 2023, BCA (DS) | Programming in Java, BCA-DS-212 | not given | MEDIUM |
| May 2024, BCA (DS) | Programming in Java, BCA-DS-212 | not given | MEDIUM |

- Asked in these papers but not in your syllabus, so not predicted: String class and String vs StringBuffer (5 papers).
- Also not in your syllabus: garbage collection and finalize (5 papers), autoboxing, volatile, and string programs (vowel count, sorting strings).

| Topic | Appearances (of 8 papers) |
|---|---|
| inheritance types | 8 |
| exception handling (keywords + program) | 8 |
| packages (create / import / classpath) | 8 |
| interface vs abstract class + multiple inheritance | 8 |
| thread creation and life cycle | 7 |
| constructors (types, overloading program, vs method) | 7 |
| streams and file programs | 7 |
| OOP pillars / OO vs procedure-oriented / features | 7 |
| polymorphism: overloading vs overriding | 6 |
| final keyword (Part A) | 6 |
| JVM / bytecode / JDK-JRE | 5 |
| this keyword | 5 |
| thread synchronization / priority | 5 |
| checked vs unchecked + user-defined exception | 4 |
| access modifiers | 3 |
| static methods | 3 |
| data types | 2 |
| command-line arguments | 1 |
| serialization | 1 |

> **How strong the evidence is** Topic frequency is solid: inheritance, exceptions, packages and interfaces each appear in all 8 papers. Wording is not: only one paper has this year's code, so the questions below are predictions from recurring topics, not copies of a paper.

### Predicted paper

Pattern: 3 hours, 75 marks. Q1 is 10 short parts of 1.5 marks. Attempt 4 of the 6 Part B questions, 15 marks each. Each Part B line ends with the important question below that answers it.

> **Why this shape:** the official BCA-DS scheme tells the examiner to set "one and half questions from each Unit" in Part B, so every unit gets a share. The one paper with your own code (Dec 2025, 311501) followed that loosely: of its 90 Part B marks, Unit I took 13 (JVM, features of Java), Unit II 37, Unit III 22 and Unit IV 18 (streams and serialization). The older-code papers are mostly Unit II, so they are a poor guide to the shape. This paper keeps Unit II heaviest, but gives Units I and IV a full question each.

**Part A: 10 × 1.5 marks, answer in 3-5 lines each**

1. (a) Object-oriented vs procedure-oriented; is Java purely object oriented?
2. (b) Class vs object.
3. (c) Uses of the this keyword.
4. (d) Three uses of the final keyword.
5. (e) Method overloading vs method overriding.
6. (f) Checked vs unchecked exceptions.
7. (g) run() vs start(); extends Thread vs implements Runnable.
8. (h) Thread synchronization; thread priority.
9. (i) Byte streams vs character streams.
10. (j) JVM and bytecode.

**Part B: attempt 4 of Q2 to Q7**

- Q2 (Unit I): (a) Need of the JVM; explain the JVM architecture and how bytecode makes Java platform independent (8); (b) primitive data types and Java operators (7) → Q11, Q14
- Q3 (Unit II): (a) Types of inheritance; program on multilevel inheritance with a parameterized constructor in each class (9); (b) types of constructors with an example (6) → Q1, Q6
- Q4 (Unit II): (a) Interface vs abstract class; program for multiple inheritance using interfaces (8); (b) create package pack with class Addition and use it from another class (7) → Q4, Q3
- Q5 (Unit III): (a) Exception handling with try, catch, finally, throw and throws, with a program (8); (b) checked vs unchecked exceptions; custom exception InvalidAgeException (7) → Q2, Q10
- Q6 (Unit III): (a) Thread life cycle; extends Thread vs implements Runnable; odd and even threads program (8); (b) thread synchronization with a program (7) → Q5, Q12
- Q7 (Unit IV): (a) Types of streams; program that reads from the keyboard and writes to myfile.txt (8); (b) object serialization with a program (7) → Q7, Q13

Marks per unit in this Part B: Unit I 15, Unit II 30, Unit III 30, Unit IV 15. Two strong topics are not in it and could replace a Unit II half: the four pillars of OOP (Q8; 15 marks in both Dec 2025 old-code papers) and polymorphism with overloading and overriding (Q9).

### Cue sheet — every answer in one screen

Revise from this first: each line is the skeleton of that answer — the recall points, the figure to draw, and the mnemonic. Expand it into sentences in the exam.

- **Q1. What is inheritance? Explain the different types of inheritance with examples. Write a program on multilevel inheritance with a parameterized constructor in each class.**: extends means IS-A. Single: A to B. Multilevel: A to B to C. Hierarchical: one parent, many children. Multiple and hybrid need interfaces. · **Draw:** Fig 2.17 · Fig 2.18 · Fig 2.19 · **Mnemonic S-M-H** with classes: Single, Multilevel, Hierarchical. Multiple and Hybrid need interfaces.

- **Q2. Explain the exception handling mechanism with try, catch, finally, throw and throws. Explain one try with multiple catch blocks, and write a program using all five keywords.**: try guards; catch handles its own type; finally always runs; throw raises; throws declares. Subclass catch before superclass catch. · **Draw:** Fig 3.3 · Fig 3.4 · Fig 3.5 · **Mnemonic T-C-F-T-T**: Try, Catch, Finally, Throw, Throws. Throw is a statement in the method body; throws is in the method header.

- **Q3. What is a package? Explain its types. Write the steps to create a user-defined package pack.Addition, import it in another class, and add a class to an existing package. Explain CLASSPATH and access modifiers across packages.**: package = folder of classes; package line first; javac -d. creates the folder; run with java pkg.Class. Import one class, or pkg.* (never sub-packages). CLASSPATH points to class files stored elsewhere. · **Draw:** Fig 2.38 · Fig 2.40 · Fig 2.44

- **Q4. Define an interface. How is it different from an abstract class? Write a program to demonstrate multiple inheritance using interfaces.**: Interface = contract of public abstract methods and public static final constants. A class implements many interfaces, so multiple inheritance is possible. An abstract class is extended by one class only. · **Draw:** Fig 2.36 · Fig 2.20

- **Q5. How do we create a thread in Java (Thread class and Runnable)? Explain the states of the thread life cycle. Write a program with two threads that print odd and even numbers with deterministic output. Explain run() vs start().**: Extend Thread and override run(), or implement Runnable and pass it to new Thread(). Only start() creates a new thread. States: new, runnable, running, blocked, dead. · **Draw:** Fig 3.12 · Fig 3.15 · Fig 3.14 · Fig 3.17

- **Q6. What is a constructor? Why is it needed? Explain its types, how it differs from a method, and write a program that demonstrates constructor overloading with class Room (length, breadth and area).**: Types: default, no-arg, parameterized, copy. Overload by parameters. Chain with this() or super() as the first line. Not inherited, but can be overloaded. · **Draw:** Fig 2.12 · Fig 2.14 · **Mnemonic S-N-A**: Same name as the class, No return type, Automatically called by new.

- **Q7. What is a stream? Explain the types of streams (byte and character) and the stream classes. Write programs to read data from the keyboard and write it to myfile.txt, read and display a file, and count the words in a text file.**: Byte streams move 8-bit binary data; character streams move 16-bit text. Buffered classes add a buffer; InputStreamReader bridges bytes to characters. Always close the stream. · **Draw:** Fig 4.1 · Fig 4.4 · Fig 4.19

- **Q8. Explain the four pillars of object-oriented programming (encapsulation, abstraction, inheritance, polymorphism) with examples. Differentiate object-oriented and procedure-oriented programming, and list the features of Java.**: Encapsulation hides data; abstraction hides detail; inheritance reuses code (IS-A); polymorphism gives one name many forms. Java is object oriented, with 12 buzzwords. · **Draw:** Fig 1.2 · Fig 1.3 · **Mnemonic** The 12 Java features in three groups: **SOPS** (Simple, OOP, Platform-independent, Secured); **RAPD** (Robust, Architecture-neutral, Portable, Dynamic); **IHMD** (Interpreted, High-performance, Multithreaded, Distributed).

- **Q9. Define polymorphism. Differentiate between compile-time polymorphism and run-time polymorphism. Write a program that demonstrates both method overloading and method overriding.**: Overloading = compile time, different parameters, same class. Overriding = run time, same signature, a parent reference runs the child's method. · **Draw:** Fig 2.29 · Fig 2.30 · **Mnemonic** overLOADing = LOAD more parameters (different list); overRIDing = RIDE over the parent's method (same signature).

- **Q10. Differentiate between checked and unchecked exceptions. Create a custom exception called InvalidAgeException that is thrown when the age is less than 18. Write a program to take the age input and throw and handle the custom exception.**: Checked = extends Exception, must be caught or declared. Unchecked = extends RuntimeException, no forced handling. Custom: extend, super(msg), throw new, catch by type. · **Draw:** Fig 3.10 · Fig 3.11 · **Mnemonic E-S-T-C**: Extend the class, call Super(message), Throw it in the rule check, Catch it by type.

- **Q11. What is the Java Virtual Machine? Explain its architecture. How does bytecode make Java platform independent? Differentiate between JDK, JRE and JVM.**: JDK = JRE + tools; JRE = JVM + libraries; the JVM executes bytecode. Same bytecode runs anywhere because each OS has its own JVM. · **Draw:** Fig 1.6 · Fig 1.7 · Fig 1.1

- **Q12. What is thread synchronization? Explain synchronized methods and synchronized blocks with a program. What is thread priority? Explain the producer-consumer problem using wait() and notify().**: Race condition = result depends on timing. Synchronized method locks the whole method, block locks chosen statements. Producer waits when the slot is full, consumer waits when it is empty. · **Draw:** Fig 3.19 · Fig 3.20 · Fig 3.18 · Fig 3.22 · **Mnemonic Wait lets the lock go, sleep keeps it.**

- **Q13. What is object serialization? Explain how objects are written to and read from a file, with a program. Explain the role of transient and static fields.**: Serialization = writeObject() through ObjectOutputStream; deserialization = readObject() through ObjectInputStream with a cast; the class must implement Serializable; transient is skipped; static is not stored. · **Draw:** Fig 4.24 · Fig 4.25 · Fig 4.26 · **Mnemonic Static stays, Transient skips**: neither is written to the file.

- **Q14. Explain the primitive data types in Java with their sizes and default values. Explain widening and narrowing conversions. Write a program that takes command-line arguments and prints the table of a given number in the form a*b = c.**: 8 primitive types; widening is automatic, narrowing needs a cast; command-line arguments arrive as Strings in args[]. · **Draw:** Fig 1.10 · Fig 1.11 · Fig 1.14 · **Mnemonic** widening order **B-S-I-L-F-D** (Byte, Short, Int, Long, Float, Double).

- **Q15. Write short notes on any three of the following: (a) static methods and static members, (b) the final keyword, (c) the this and super keywords, (d) access modifiers, (e) objects as method arguments and containership.**: static = one shared copy per class; final = constant, no override, no extend; this = current object; super = parent; access = private < default < protected < public. · **Draw:** Fig 2.7 · Fig 2.26 · Fig 2.6 · Fig 2.23 · Fig 2.28 · **Mnemonic** widening scope **C-P-S-E**: Class only (private), Package (default), Subclass elsewhere (protected), Everyone (public).

- **Q16. Explain one-dimensional and two-dimensional arrays in Java with a program. Explain the if-else, switch, for, while and do-while statements. Explain how to read input from the console using BufferedReader or Scanner, and print formatted output with printf.**: Arrays: declare, new, index from 0. Loops: for known count, while tests first, do-while runs once. Input: readLine gives a line, nextInt a number; printf uses %d, %f, %s. · **Draw:** Fig 1.21 · Fig 1.22 · Fig 1.19 · Fig 4.11

### Q1. What is inheritance? Explain the different types of inheritance with examples. Write a program on multilevel inheritance with a parameterized constructor in each class.

Unit 2 · 15 marks · Very likely · inheritance types appear in 8 of 8 papers; predicted Q3 (a) for 10 marks, with a constructor program.

> **Definition: Inheritance** is the way one class (the subclass or child) takes over the non-private fields and methods of another class (the superclass or parent) through the `extends` keyword. It is an **IS-A** relationship, and it gives code reuse.

**Fig 2.17 · Single inheritance: one child, one parent**

Diagram labels: Animal | Dog

Draw it: two boxes one above the other, arrow up.

**Fig 2.18 · Multilevel inheritance: a chain, grandparent to parent to child**

Diagram labels: Vehicle | Car | ElectricCar

Draw it: three boxes in a column, arrows up between them.

**Fig 2.19 · Hierarchical inheritance: many children of one parent**

Diagram labels: Account | Savings | Current

Draw it: one box on top, two boxes below, both arrows up to the top box.

- **Syntax**: `class Child extends Parent`. A class can extend only one class.
- **Single**: one parent, one child, for example `Dog extends Animal`.
- **Multilevel**: a chain of three or more classes, each extending the one above it (Fig 2.18). The lowest class receives the members of every class above it.
- **Hierarchical**: one parent with several children, each extending the same class (Fig 2.19).
- **Multiple** and **hybrid** inheritance are not supported with classes. Java achieves them through interfaces (Q4).
- A child receives every non-private member of its parent. Private members and constructors are not inherited.
- The `super` keyword reaches the parent's variable (`super.x`), method (`super.show()`) and constructor (`super(...)`, which must be the first line of the child constructor).
- A class that extends nothing extends **Object**, the root class of all classes.

| Type | Shape | With classes? | Example |
|---|---|---|---|
| Single | A <- B | Yes | Dog extends Animal |
| Multilevel | A <- B <- C | Yes | GraduateA extends StudentA extends PersonA |
| Hierarchical | A <- B and A <- C | Yes | Savings and Current extend Account |
| Multiple | A and B <- C | No, interfaces only | Smartphone implements Camera and MusicPlayer |
| Hybrid | Mix of the above | No, interfaces only | Hierarchical plus multiple |

Program: multilevel inheritance, with a parameterized constructor in each class. The parent constructor body runs before the child's body.

```java
class PersonA {
    String name;
    PersonA(String n) {
        name = n;
        System.out.println("PersonA constructor: " + name);
    }
}
class StudentA extends PersonA {
    int roll;
    StudentA(String n, int r) {
        super(n);                       // parent constructor first
        roll = r;
        System.out.println("StudentA constructor: roll " + roll);
    }
}
class GraduateA extends StudentA {
    String degree;
    GraduateA(String n, int r, String d) {
        super(n, r);                    // StudentA constructor
        degree = d;
        System.out.println("GraduateA constructor: " + degree);
    }
    void show() { System.out.println(name + " | " + roll + " | " + degree); }
}
public class MultilevelA {
    public static void main(String[] args) {
        GraduateA g = new GraduateA("Riya", 12, "BCA");
        g.show();
    }
}
```

Output:
```
PersonA constructor: Riya
StudentA constructor: roll 12
GraduateA constructor: BCA
Riya | 12 | BCA
```

- Output order: PersonA, then StudentA, then GraduateA. Each constructor passes its arguments up with `super(...)` on its first line.
- `show()` in GraduateA uses `name` and `roll`, which come from the two parent classes, with no extra code.

> **If asked for fewer marks:** 8 marks = definition, Fig 2.18 and the five-row type table. 5 marks = definition, and each type with one example (Dog extends Animal; the multilevel chain).

> **Common mistake:** calling a multilevel chain "multiple inheritance". Multilevel has one parent per class; multiple inheritance has one class with two parents.

> **Mnemonic S-M-H** with classes: Single, Multilevel, Hierarchical. Multiple and Hybrid need interfaces.

> **Quick recall** extends means IS-A. Single: A to B. Multilevel: A to B to C. Hierarchical: one parent, many children. Multiple and hybrid need interfaces.

### Q2. Explain the exception handling mechanism with try, catch, finally, throw and throws. Explain one try with multiple catch blocks, and write a program using all five keywords.

Unit 3 · 15 marks · Very likely · exception handling (keywords and program) appears in 8 of 8 papers; predicted Q6 (a) for 10 marks.

> **Definition:** An **exception** is an abnormal condition during execution that breaks the normal flow of instructions. **Exception handling** detects it, moves control to the code written for it, and lets the program recover or stop cleanly.

**Fig 3.3 · The five exception keywords and what each one does**

Diagram labels: try | Block of code that may throw an exception. | catch | finally | throw | Raises one exception object, in the body of a method. | throws

Draw it: five boxes in a grid, keyword as the bold title, one line of text under it.

**Fig 3.4 · Control flow of try, catch and finally: the finally block runs on both paths**

Diagram labels: try block | Exception? | yes | catch block | no | finally block | next statement

Draw it: try box at top, a diamond "Exception?", yes to the right into catch, no straight down; catch joins finally; then next statement.

- **try**: holds the code that may throw. It must be followed by a catch, a finally, or both.
- **catch**: names one exception type. It runs only when that type, or a subclass of it, is thrown inside the try.
- **finally**: runs after try and catch, whether or not an exception occurred. It is used for cleanup such as closing a file.
- **throw**: creates an exception object and raises it inside a method. Control leaves that method at the throw.
- **throws**: written in the method header. It declares the checked exceptions the method may pass on to its caller.
- Several catch blocks: the first matching one runs. Put the subclass first, so `catch (Exception e)` comes last.
- Multi-catch: `catch (A | B e)` handles unrelated types with one block.
- Nested try: the inner catch gets the exception first. An exception it does not match goes to the outer try.
- With no matching catch, the JVM default handler prints the exception and stack trace, and the program stops.
- Unchecked exceptions (for example ArithmeticException) need no throws clause. Checked exceptions (for example IOException) must be caught or declared.

**Fig 3.5 · How Java picks one catch block; if the type does not match, the next catch is checked, and an exception with no match moves up to the caller**

Diagram labels: Exception thrown inside the try block | Type matches? | That catch block runs | Remaining catch blocks are skipped | Program continues after the try statement

Draw it: vertical flowchart, oval at the top, a diamond for the type test, highlight the box where the catch runs, oval at the bottom.

| Keyword | Where it is written | Job |
|---|---|---|
| try | Statement | Guards the risky code |
| catch | After try | Handles one exception type |
| finally | After catch | Always runs (cleanup) |
| throw | Method body | Raises an exception object |
| throws | Method header | Declares checked exceptions passed up |

Program 1: all five keywords. `withdraw()` declares and raises an exception when the amount is over 1000.

```java
public class FiveKeywordsDemoA {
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

Program 2: one try with several catch blocks, subclass first, superclass last.

```java
public class MultiCatchDemoA {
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

> **Mnemonic T-C-F-T-T**: Try, Catch, Finally, Throw, Throws. Throw is a statement in the method body; throws is in the method header.

> **If asked for fewer marks:** 8 marks = the five keywords with a definition each, Fig 3.4, and Program 1. 5 marks = the keyword table and the rule that the subclass catch comes first.

> **Common mistake:** putting `catch (Exception e)` first. Every later catch becomes unreachable, and javac reports that the exception has already been caught.

> **Quick recall** try guards; catch handles its own type; finally always runs; throw raises; throws declares. Subclass catch before superclass catch.

### Q3. What is a package? Explain its types. Write the steps to create a user-defined package pack.Addition, import it in another class, and add a class to an existing package. Explain CLASSPATH and access modifiers across packages.

Unit 2 · 15 marks · Very likely · packages (create, import, classpath) appear in 8 of 8 papers; predicted Q5 (a) for 5 marks.

> **Definition:** A **package** is a named group of related classes, interfaces and sub-packages. It gives a namespace that avoids name clashes, access protection, and easy reuse.

**Fig 2.38 · Types of packages**

Diagram labels: Packages | Built-in | java.lang | java.util | java.io | User-defined | mypack | college.exam

Draw it: root Packages, two children Built-in and User-defined, 2-3 names under each.

- **Built-in** packages come with the Java API: java.lang (String, Math, System; imported automatically), java.util (Scanner, ArrayList), java.io (File, IOException).
- **User-defined** packages are written by the programmer, for example `pack` or `college.exam`.

**Steps to create and use a user-defined package**

1. Write `package pack;` as the first statement of the source file.
2. The package name is a folder name: the package `pack` lives in folder `pack`.
3. Declare the class `public` so that other packages can use it.
4. Compile into the package folder with `javac -d. Addition.java`. The `-d` option creates the folder and places the class file in it.
5. Import the class in another class with `import pack.Addition;`.
6. Compile and run the class that has main(), from the folder that holds the package folder.

**Fig 2.40 · Folder layout after javac -d. Greet.java: the class file goes into a folder named after the package**

Diagram labels: project/ | Greet.java | mypack/ | Greet.class | UsePack.java

Draw it: root project/, three children, and Greet.class under mypack/.

**Add a class to an existing package:** write a new.java file that starts with the same `package pack;` line, save it in the same source folder, and compile it with `javac -d. NewClass.java`. The class file joins the same package folder.

Program: the package class and a class outside it that imports it. A class inside a package cannot read a data file in this layout, so the code, the commands and the real output are shown directly.

```java
package pack;

public class Addition {
    public int add(int a, int b) {
        return a + b;
    }
}
```

```java
import pack.Addition;

public class UseAddition {
    public static void main(String[] args) {
        Addition obj = new Addition();
        System.out.println("4 + 6 = " + obj.add(4, 6));
    }
}
```

```java
javac -d. Addition.java
javac UseAddition.java
java UseAddition
```

Output:
```
4 + 6 = 10
```

**Three ways to use a class from another package**

- Fully qualified name: `pack.Addition obj = new pack.Addition();`. No import line is needed.
- Single-type import: `import pack.Addition;`, as in the program above.
- On-demand import: `import pack.*;` brings in every public class of `pack`, but never its sub-packages.

**Fig 2.44 · CLASSPATH tells java where to look when the class file is not in the current folder**

Diagram labels: D:\Madhu | S.java | C:\classes | pack\S.class | classpath | java runs from D:\Madhu; class file lives in C:\classes

Draw it: two boxes left and right, dashed arrow between them labelled "classpath".

- **CLASSPATH** tells java and javac where to find class files that are not in the current folder. Example: `set classpath=C:\classes;.;`. The dot keeps the current folder searchable.
- Order inside a file: package statement first, then import statements, then class declarations.

**Access modifiers across packages** (Yes = accessible)

| Accessed from | private | default | protected | public |
|---|---|---|---|---|
| Same class | Yes | Yes | Yes | Yes |
| Same package, subclass | No | Yes | Yes | Yes |
| Same package, non-subclass | No | Yes | Yes | Yes |
| Other package, subclass | No | No | Yes | Yes |
| Other package, non-subclass | No | No | No | Yes |

> **If asked for fewer marks:** 8 marks = definition, the steps, and the pack.Addition program. 5 marks = definition and the steps with the javac -d command and the import line.

> **Common mistake:** "one public class per package". The rule is one public class per source file, saved under its own name. A package can hold many public classes.

> **Quick recall** package = folder of classes; package line first; javac -d. creates the folder; run with java pkg.Class. Import one class, or pkg.* (never sub-packages). CLASSPATH points to class files stored elsewhere.

### Q4. Define an interface. How is it different from an abstract class? Write a program to demonstrate multiple inheritance using interfaces.

Unit 2 · 15 marks · Very likely · interface vs abstract class and multiple inheritance appear in 8 of 8 papers; predicted Q5 (b) for 10 marks.

> **Definition:** An **interface** is a reference type declared with the `interface` keyword. It lists methods that a class must provide. A class accepts it with `implements`, and a class can implement many interfaces.

**Fig 2.36 · Which keyword joins which kind of type**

Diagram labels: class to class | extends |, only one | class to interface | implements |, many allowed | interface to interface

Draw it: three boxes side by side, write the pair on top and the keyword below.

- **Abstract class**: declared with `abstract`; cannot be instantiated; can have abstract methods (no body) and concrete methods, fields and constructors.
- **Interface**: methods are public and abstract by default; variables are public static final constants and must be initialised where they are declared.
- An interface has no constructors and cannot be instantiated.
- A class that implements an interface must give a body to every abstract method, and declare each one public.
- If a class leaves even one abstract method without a body, the class itself must be declared abstract.
- From Java 8, an interface can have default and static methods with bodies. From Java 9, it can have private methods.
- An interface can extend more than one interface. A class can extend one class and implement many interfaces.

| Abstract class | Interface |
|---|---|
| Keyword `abstract class` | Keyword `interface` |
| Abstract and concrete methods | Abstract methods (plus default and static since Java 8) |
| Any kind of variables | Only public static final constants |
| Can have constructors | No constructors |
| Child uses `extends`; only one | Class uses `implements`; many |
| Partial abstraction | Full abstraction (before Java 8) |
| Closely related classes (IS-A) | A capability many classes share (can-do) |

Why a class cannot extend two classes: with `class D extends B, C`, a call to a method that B and C both define would be ambiguous (the diamond problem). Interfaces avoid this, because the implementing class writes the method body itself.

**Fig 2.20 · Multiple inheritance: one child, two parents (in Java only through interfaces)**

Diagram labels: Camera | MusicPlayer | Smartphone

Draw it: two boxes on top, one box below, dashed arrows up to both.

Program: `Smartphone` implements two interfaces, so it gets the multiple inheritance that Java allows. `Camera` has an abstract method, and `MusicPlayer` has a default method.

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

class SmartphoneA implements Camera, MusicPlayer {   // multiple inheritance
    public void click() { System.out.println("Photo clicked"); }
    public void play()  { System.out.println("Song playing"); }
}

public class InterfaceDemoA {
    public static void main(String[] args) {
        SmartphoneA s = new SmartphoneA();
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

> **If asked for fewer marks:** 10 marks = definition, the difference table and the program. 5 marks = definition and the difference table.

> **Common mistake:** writing `void click()` without `public` in the implementing class. It reduces the access level, so the program does not compile.

> **Quick recall** Interface = contract of public abstract methods and public static final constants. A class implements many interfaces, so multiple inheritance is possible. An abstract class is extended by one class only.

### Q5. How do we create a thread in Java (Thread class and Runnable)? Explain the states of the thread life cycle. Write a program with two threads that print odd and even numbers with deterministic output. Explain run() vs start().

Unit 3 · 15 marks · Very likely · thread creation and life cycle appear in 7 of 8 papers; predicted Q7 (a) for 8 marks.

> **Definition:** A **thread** is a path of execution inside a process. A class creates one by extending `Thread` and overriding `run()`, or by implementing `Runnable` and passing the object to a `Thread`. Either way the thread starts only when `start()` is called.

**Fig 3.12 · A process holds several threads; each thread has its own stack, all threads share the process memory**

Diagram labels: Process (one running program) | Thread 1 | own stack | own program counter | Thread 2 | Thread 3 | Shared by all threads | code, data, heap, open files

Draw it: one large box for the process, three small boxes inside it for the threads, one wide box at the bottom for the shared part.

**Fig 3.15 · The two ways to create a thread; both end with start()**

Diagram labels: Create a thread | Way 1: extend Thread | Way 2: implement Runnable

Draw it: one root box Create a thread, two child boxes Way 1 and Way 2, one code line under each child.

- **Process**: a program in execution with its own memory. Threads of one process share its memory, and each has its own stack and program counter.
- **Way 1**: extend Thread and override `run()`. Java allows only one superclass, so the class cannot extend anything else.
- **Way 2**: implement Runnable, then `new Thread(task)`. The class stays free to extend another class, and one task object can serve several threads.
- **New**: after `new Thread()`, before `start()`.
- **Runnable**: after `start()`, waiting in the ready queue for the CPU.
- **Running**: the scheduler gives the CPU to the thread, and `run()` executes.
- **Blocked**: the thread called `sleep()` or `wait()`, is waiting for I/O, or waits for a lock.
- **Dead**: `run()` has returned, or an uncaught exception ended it. A dead thread cannot be started again.
- **join()**: the calling thread waits until the target thread is dead.

**Fig 3.14 · Life cycle of a thread: start, CPU, blocked and dead states with the events that move a thread between them**

Diagram labels: NEWBORN | new Thread() | RUNNABLE | ready queue | RUNNING | on the CPU | DEAD | terminated | BLOCKED | waiting for event | start() | CPU given | time slice over, yield() | sleep(), wait(), I/O | run() ends | sleep time over / | notify, I/O done

Draw it: four boxes in a row (NEWBORN, RUNNABLE, RUNNING, DEAD), one box BLOCKED under RUNNING, arrows with labels as shown, a curved arrow from RUNNING back to RUNNABLE.

| Basis | extends Thread | implements Runnable |
|---|---|---|
| Superclass | Uses the only superclass slot | Free to extend another class |
| Task and thread | One object is both | Task is separate from the thread |
| One task, many threads | Not possible | Possible |

Program 1: two threads print odd and even numbers. A shared lock with wait() and notifyAll() makes the threads take turns, so the output is always 1 to 10 in order.

```java
public class OddEvenA {
    static int counter = 1;                 // next number to print
    static final int LIMIT = 10;
    static final Object lock = new Object();

    static class PrinterA extends Thread {
        int parity;                         // 1 = odd, 0 = even
        PrinterA(String name, int parity) { super(name); this.parity = parity; }
        public void run() {
            synchronized (lock) {
                while (counter <= LIMIT) {
                    if (counter % 2 == parity) {
                        System.out.println(getName() + ": " + counter++);
                        lock.notifyAll();
                    } else {
                        try { lock.wait(); } catch (InterruptedException e) { return; }
                    }
                }
                lock.notifyAll();
            }
        }
    }
    public static void main(String[] args) throws InterruptedException {
        PrinterA odd = new PrinterA("Odd", 1);
        PrinterA even = new PrinterA("Even", 0);
        odd.start(); even.start();
        odd.join(); even.join();
        System.out.println("Both threads finished");
    }
}
```

Output:
```
Odd: 1
Even: 2
Odd: 3
Even: 4
Odd: 5
Even: 6
Odd: 7
Even: 8
Odd: 9
Even: 10
Both threads finished
```

Program 2: run() vs start(). `run()` is an ordinary call in main; `start()` creates a new thread.

```java
class ShowNameA extends Thread {
    ShowNameA() {
        super("Worker-A");                       // name given to the Thread
    }

    public void run() {
        System.out.println("run() executed by " + Thread.currentThread().getName());
    }
}

public class StartRunDemoA {
    public static void main(String[] args) throws InterruptedException {
        ShowNameA t = new ShowNameA();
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

**Fig 3.17 · start() creates a new thread; run() is only a normal method call**

Diagram labels: start() | Creates a new thread. The JVM then calls | run() | on that new thread. | An ordinary method call. It runs

Draw it: two cards side by side, titled start() and run(), two lines of text under each.

> **If asked for fewer marks:** 8 marks = the two ways, the life cycle states with their events, and run() vs start(). 5 marks = the life cycle states and the run() vs start() difference.

> **Common mistake:** calling `start()` twice on one thread object throws IllegalThreadStateException. Create a new object for each thread. Calling `run()` directly does not start a thread.

> **Quick recall** Extend Thread and override run(), or implement Runnable and pass it to new Thread(). Only start() creates a new thread. States: new, runnable, running, blocked, dead.

### Q6. What is a constructor? Why is it needed? Explain its types, how it differs from a method, and write a program that demonstrates constructor overloading with class Room (length, breadth and area).

Unit 2 · 15 marks · Very likely · constructors (types, overloading program, vs method) appear in 7 of 8 papers; predicted Q3 (b) for 5 marks.

> **Definition:** A **constructor** is a special member of a class. It has the same name as the class, has no return type, and is called automatically by `new` to initialise the new object.

**Fig 2.12 · Types of constructors in Java**

Diagram labels: Constructors | Default | (added by compiler) | No-arg | (written by us) | Parameterized | Copy | (user-written)

Draw it: root box Constructors with four boxes under it.

- **Why it is needed**: it sets up the object at the moment it is created, so every object starts in a valid state.
- **Default constructor**: supplied by the compiler only when the class has no constructor. Fields get default values (0, null, false). It disappears once you write any constructor.
- **No-arg constructor**: written by the programmer, with no parameters, to set fixed starting values.
- **Parameterized constructor**: takes arguments, so each object can start with different values.
- **Copy constructor**: takes an object of the same class and copies its fields. Java does not create one automatically.
- **Constructor overloading**: several constructors in one class with different parameter lists. `new` picks the one that matches the arguments (Fig 2.14).
- **Chaining**: `this(...)` calls another constructor of the same class; `super(...)` calls the parent constructor. Either must be the first statement.

**Fig 2.14 · Constructor overloading: each call is matched to the constructor whose parameter list fits**

Diagram labels: Sum(...) overloaded | Sum(int, int) | new Sum(10, 11) | Sum(int, int, int) | new Sum(10, 20, 30)

Draw it: root box "Sum(...) overloaded", two boxes below it, one per constructor with its matching call written under it.

| Constructor | Method |
|---|---|
| Name is the class name | Any valid name |
| No return type | Must have a return type (or void) |
| Called automatically by `new` | Called by the programmer |
| Runs once per object | Can be called many times |
| Not inherited | Inherited by subclasses |

Program 1: constructor overloading with class Room. Three constructors match the three calls by their arguments.

```java
public class RoomA {
    double length;
    double breadth;

    RoomA() {                              // no arguments: 10 x 10 room
        length = 10;
        breadth = 10;
    }
    RoomA(double side) {                   // one argument: square room
        length = side;
        breadth = side;
    }
    RoomA(double length, double breadth) { // two arguments: rectangle
        this.length = length;
        this.breadth = breadth;
    }
    double area() {
        return length * breadth;
    }
    public static void main(String[] args) {
        RoomA r1 = new RoomA();
        RoomA r2 = new RoomA(5);
        RoomA r3 = new RoomA(4, 6.5);
        System.out.println("Room 1 area = " + r1.area());
        System.out.println("Room 2 area = " + r2.area());
        System.out.println("Room 3 area = " + r3.area());
    }
}
```

Output:
```
Room 1 area = 100.0
Room 2 area = 25.0
Room 3 area = 26.0
```

Program 2: the four types in one class, including a copy constructor.

```java
class PointA {
    int x, y;
    PointA() { x = 0; y = 0; }    // no-arg constructor
    PointA(int a, int b) {        // parameterized constructor (overloaded)
        x = a; y = b;
    }
    PointA(PointA p) {             // copy constructor (we write it ourselves)
        x = p.x; y = p.y;
    }
    void show(String label) {
        System.out.println(label + " = (" + x + ", " + y + ")");
    }
}

class EmptyA { int n; }           // no constructor: compiler adds default one

public class ConstructorTypesA {
    public static void main(String[] args) {
        PointA p1 = new PointA();         p1.show("p1");
        PointA p2 = new PointA(3, 4);     p2.show("p2");
        PointA p3 = new PointA(p2);       p3.show("p3 (copy of p2)");
        System.out.println("Empty n = " + new EmptyA().n);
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

> **If asked for fewer marks:** 5 marks = definition, the constructor vs method table, and Program 1. 8 marks = add the types list, Fig 2.12 and chaining.

> **Common mistake:** thinking an overloaded constructor must set every field. An unassigned field keeps its default value, such as 0, and the program still compiles.

> **Mnemonic S-N-A**: Same name as the class, No return type, Automatically called by new.

> **Quick recall** Types: default, no-arg, parameterized, copy. Overload by parameters. Chain with this() or super() as the first line. Not inherited, but can be overloaded.

### Q7. What is a stream? Explain the types of streams (byte and character) and the stream classes. Write programs to read data from the keyboard and write it to myfile.txt, read and display a file, and count the words in a text file.

Unit 4 · 15 marks · Very likely · streams and file programs appear in 7 of 8 papers; predicted Q7 (b) for 7 marks.

> **Definition:** A **stream** is a sequence of data that flows from a source to a destination in one direction. Java provides its stream classes in the **java.io** package.

**Fig 4.1 · Input stream carries data into the program; output stream carries data out of it**

Diagram labels: Source | keyboard, file, network | input stream | Java program | reads, processes, writes | output stream | Destination | screen, file, network

Draw it: three boxes in a row (Source, Java program, Destination) joined by two arrows. Write input stream on the left arrow and output stream on the right arrow.

**Fig 4.4 · Two families of streams, each with an input base class and an output base class**

Diagram labels: Java I/O streams | Byte streams | 8-bit, binary data | InputStream | OutputStream | Character streams | 16-bit, text data | Reader | Writer

Draw it: one box on top, two boxes below (Byte streams, Character streams), two leaf boxes under each.

- **Byte streams** handle 8-bit data, such as images, audio and PDF. Base classes: InputStream and OutputStream.
- **Character streams** handle 16-bit Unicode text. Base classes: Reader and Writer.
- Names ending in Stream are byte streams; names ending in Reader or Writer are character streams.
- **InputStreamReader** and **OutputStreamWriter** are the bridges from bytes to characters and back.
- **FileReader** and **FileWriter** read and write text files. **FileWriter("name", true)** appends instead of overwriting.
- **BufferedReader** reads whole lines with `readLine()`, and returns null at the end of the file.
- **BufferedWriter** keeps text in a buffer; `newLine()` writes a platform line break.
- **Close the stream**: buffered text may never reach the file if close() is not called.

| Basis | Byte streams | Character streams |
|---|---|---|
| Data unit | Byte (8 bits) | Character (16-bit Unicode) |
| Base classes | InputStream, OutputStream | Reader, Writer |
| Typical use | Images, audio, PDF | Text documents |
| Examples | FileInputStream, FileOutputStream | FileReader, FileWriter |
| Buffered versions | BufferedInputStream | BufferedReader, BufferedWriter |

**Fig 4.19 · Wrapping: the program talks to BufferedWriter, which passes text to FileWriter, which writes bytes to the disk**

Diagram labels: Program | write(String) | BufferedWriter | keeps text in a buffer | FileWriter | chars to bytes | student.txt | file on disk

Draw it: four boxes in a row, left to right, arrows between them; write the small labels under the boxes.

Program 1: byte stream and character stream, both in memory.

```java
import java.io.*;

public class ByteCharDemoA {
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

Program 2: keyboard to file, then read the file back and display it. The two typed lines are fed as input (Amit, then 88).

```java
// reads two lines from the keyboard (console input is in section 4.4)
import java.io.*;

public class KeyboardToFileDemoA {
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

Program 3: count lines, words and characters of a text file. The program writes the file first.

```java
// ready to run: creates sample.txt itself, no input
import java.io.*;

public class LineWordCharCountA {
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

> **If asked for fewer marks:** 7 marks = the byte vs character table and Program 2. 8 marks = add the stream classes list and Program 3.

> **Common mistake:** printing `read()` without a cast. It returns an int, so cast it with `(char)` to see letters.

> **Quick recall** Byte streams move 8-bit binary data; character streams move 16-bit text. Buffered classes add a buffer; InputStreamReader bridges bytes to characters. Always close the stream.

### Q8. Explain the four pillars of object-oriented programming (encapsulation, abstraction, inheritance, polymorphism) with examples. Differentiate object-oriented and procedure-oriented programming, and list the features of Java.

Unit 1 · 15 marks · Very likely · OOP pillars, OO vs procedure-oriented and features appear in 7 of 8 papers; predicted Q2 for 15 marks.

> **Definition: Object-oriented programming** organises a program as objects that hold data and behaviour together. Four pillars support it: encapsulation, abstraction, inheritance and polymorphism.

**Fig 1.2 · Levels of programming languages**

Diagram labels: Object-Oriented (e.g. Java) | code organised as objects: data + behaviour together | Procedural / Structured (e.g. C) | a collection of functions, top-down design | Assembly Language | mnemonics such as MOV, ADD | Machine Language | raw 0s and 1s the CPU runs directly

Draw it: 4 stacked boxes, "Object-Oriented" on top down to "Machine Language (0,1)" at the bottom.

| Pillar | Meaning | Example |
|---|---|---|
| **Encapsulation** | Binding data and code together into one unit | Private fields and methods wrapped inside one class; `private` hides data from other classes |
| **Abstraction** | Hiding internal details and showing only functionality | An abstract class Figure with abstract `area()`; the caller does not see how each shape computes it |
| **Inheritance** | A class takes the properties and behaviour of a parent class | `Dog extends Animal`: Dog IS-A Animal |
| **Polymorphism** | One name, many forms | Overloading (same name, different parameters) and overriding (child redefines the parent method) |

- **Encapsulation**: the `private` modifier allows use only inside the same class, which hides the data.
- **Abstraction**: an abstract class or an interface shows what an object does, not how. Abstraction is the general idea; abstract class and interface are Java's two tools for it.
- **Inheritance**: write common code once in the parent and reuse it in children. Java supports single, multilevel and hierarchical inheritance with classes.
- **Polymorphism**: overloading is decided at compile time; overriding is decided at run time by the actual object.
- Java is object-oriented, but not purely so: its 8 primitive types (section 1.4) are not objects.

| Procedure-oriented (C) | Object-oriented (Java) |
|---|---|
| Focuses on the process | Focuses on the data |
| Top-down approach | Bottom-up approach |
| Each function is a module | Each class is a module |
| No security for data | Data is protected by encapsulation |
| Less reusability | More reusability through inheritance |
| Harder to debug and extend | Easier to debug and extend |

**Fig 1.3 · Key architectural features of the Java platform**

Diagram labels: Simple & OOP | Easy syntax, no pointers, pure object model | Platform Independent | WORA: bytecode runs everywhere | Secure & Robust | Bytecode verifier & garbage collection | Architecture Neutral | Fixed primitive data type sizes | Multithreaded | Built-in thread support for concurrency | High Performance / JIT | Just-In-Time compiler speeds up loop execution

Draw it: a 3x2 grid of feature boxes highlighting simple, platform independent, robust, secure, multithreaded, and JIT compiler.

> **Mnemonic** The 12 Java features in three groups: **SOPS** (Simple, OOP, Platform-independent, Secured); **RAPD** (Robust, Architecture-neutral, Portable, Dynamic); **IHMD** (Interpreted, High-performance, Multithreaded, Distributed).

> **If asked for fewer marks:** 8 marks = the four pillars with examples and the OO vs procedure table. 5 marks = the four pillars in one line each and the features mnemonic.

> **Common mistake:** saying polymorphism means only overriding. Overloading is compile-time polymorphism; overriding is run-time polymorphism.

> **Quick recall** Encapsulation hides data; abstraction hides detail; inheritance reuses code (IS-A); polymorphism gives one name many forms. Java is object oriented, with 12 buzzwords.

### Q9. Define polymorphism. Differentiate between compile-time polymorphism and run-time polymorphism. Write a program that demonstrates both method overloading and method overriding.

Unit 2 · 15 marks · Very likely · Dec 2025 BCA (General) 311508, Q4, same question (15 marks). Dec 2025 B.Sc (MAC) 326507 Q4 asks the Shape, Circle and Rectangle program (run-time polymorphism). Polymorphism, overloading vs overriding is asked in 6 of the 8 papers.

> **Definition: Polymorphism** is the ability of one name (a method name or a reference) to take many forms. Java has two kinds: **compile-time polymorphism**, achieved by method overloading, and **run-time polymorphism**, achieved by method overriding.

**Fig 2.29 · Types of polymorphism in Java**

Diagram labels: Polymorphism | Compile-time | (static binding) | Method overloading | Run-time | (dynamic binding) | Method overriding

Draw it: root Polymorphism, two children (compile-time, run-time), one leaf under each.

**Compile-time polymorphism (method overloading)**:

  - Same method name with a **different parameter list** (number, type or order) in the same class.
  - The compiler matches each call to the right version from the arguments, before the program runs.
  - Return type alone cannot overload: `int f()` and `double f()` in one class is a compile error.

**Run-time polymorphism (method overriding)**:

  - A child class gives its own body to a method with the **same signature** as the parent's.
  - **Dynamic method dispatch**: `Shape s = new Circle(2);`. The reference type is Shape, but the JVM calls the method of the actual object (Circle) while the program runs.
  - Needs inheritance (IS-A). The `@Override` annotation makes the compiler check the override.

**Fig 2.30 · Dynamic method dispatch: the object type, not the reference type, decides which method runs**

Diagram labels: p.pay(200) | p is Payment type | run time | object is UpiPayment | UpiPayment.pay() runs

Draw it: three boxes in a row with arrows: call, actual object, method that runs.

| Basis | Compile-time polymorphism | Run-time polymorphism |
|---|---|---|
| Achieved by | Method overloading | Method overriding |
| Method signature | Same name, different parameters | Same name, same parameters |
| Where | Usually the same class | Parent and child classes |
| Resolved by | Compiler (static or early binding) | JVM (dynamic or late binding) |
| Resolved when | Compile time | Run time, from the actual object |
| Inheritance needed | No | Yes |

**Rules of method overriding**

- Same name and same parameter list as the parent method.
- Return type the same, or a subclass of it (covariant return).
- Access not more restrictive than the parent's: a public method cannot become private.
- `static`, `private` and `final` methods cannot be overridden. A static method with the same signature in the child only hides the parent's.

Program: base class ShapeB with area(). CircleB and RectangleB override area() (run-time polymorphism). ShapeAreaB also has two overloaded area() methods (compile-time polymorphism). Input is 2, 3, 4: radius, length, breadth.

```java
import java.util.Scanner;
class ShapeB { double area() { return 0; } }
class CircleB extends ShapeB {
    double radius;
    CircleB(double radius) { this.radius = radius; }
    @Override double area() { return 3.14 * radius * radius; }
}
class RectangleB extends ShapeB {
    double length, breadth;
    RectangleB(double l, double b) { length = l; breadth = b; }
    @Override double area() { return length * breadth; }
}
public class ShapeAreaB {
    static double area(double side) { return side * side; }      // overloaded
    static double area(double length, double breadth) { return length * breadth; }
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        double r = in.nextDouble(), l = in.nextDouble(), b = in.nextDouble();
        ShapeB s1 = new CircleB(r);                  // parent reference, child object
        ShapeB s2 = new RectangleB(l, b);
        System.out.println("Circle area: " + s1.area());    // run-time polymorphism
        System.out.println("Rectangle area: " + s2.area());
        System.out.println("Square side 4: " + area(4));    // compile-time polymorphism
        System.out.println("Rectangle 2 x 5: " + area(2, 5));
    }
}
```

Output:
```
Circle area: 12.56
Rectangle area: 12.0
Square side 4: 16.0
Rectangle 2 x 5: 10.0
```

> **Mnemonic** overLOADing = LOAD more parameters (different list); overRIDing = RIDE over the parent's method (same signature).

> **Common mistake:** expecting a child-only method to be callable through a parent reference. Only members of the reference type (Shape here) are visible through s1 or s2.

> **If asked for fewer marks:** 8 marks = definition, the overloading and overriding bullets and the comparison table. 5 marks = definition, Fig 2.29 and the table. The program can be cut to Shape, Circle and Rectangle with area().

> **Quick recall** Overloading = compile time, different parameters, same class. Overriding = run time, same signature, a parent reference runs the child's method.

### Q10. Differentiate between checked and unchecked exceptions. Create a custom exception called InvalidAgeException that is thrown when the age is less than 18. Write a program to take the age input and throw and handle the custom exception.

Unit 3 · 15 marks · Likely · Dec 2025 BCA (General) 311508, Q6(a), the same task (10 marks). Checked vs unchecked, with user-defined exceptions, is in 4 of the 8 papers, for example Dec 2025 B.Sc (MAC) 326507 Part A (f).

> **Definition:** A **checked exception** is checked by the compiler: the code must catch it or declare it with `throws`. An **unchecked exception** is a RuntimeException or one of its subclasses; the compiler does not force handling.

| Basis | Checked exception | Unchecked exception |
|---|---|---|
| Checked by | Compiler, at compile time | Not checked by the compiler |
| Must catch or declare | Yes | No |
| Parent class | Exception (not RuntimeException) | RuntimeException |
| Usual cause | Outside problems: a missing file, a failed input or output, a missing class, an interrupted thread | Programming errors: divide by zero, bad index, method call on null, text that is not a number |
| Examples | IOException, FileNotFoundException, ClassNotFoundException, InterruptedException | ArithmeticException, ArrayIndexOutOfBoundsException, NullPointerException, NumberFormatException |

**Creating a custom exception (four steps)**

1. Extend `Exception` for a checked exception, or `RuntimeException` for an unchecked one. End the class name with Exception.
2. Write a constructor that takes a String and calls `super(message)`.
3. Raise it in the rule check with `throw new InvalidAgeException("...")`.
4. Catch it by type in the caller, or declare it with `throws` in the method header.

**Fig 3.10 · The four steps of a user-defined exception, from the class to the handler**

Diagram labels: Write class InvalidAgeException extends Exception | Constructor takes a message and calls super(message) | Rule check does throw new InvalidAgeException(...) | Caller uses try and catch, or throws in its header | Handler prints e.getMessage()

Draw it: vertical flowchart of five boxes, ovals at the start and end, shade the throw box.

**Fig 3.11 · A custom exception travels from the rule check to the catch block exactly like a built-in one**

Diagram labels: checkAge(15) | throw new InvalidAgeException | throws in header | main | call inside try | matched by type | catch block | prints getMessage()

Draw it: three boxes in a row with two labelled arrows, shade the catch box.

- A custom exception behaves like a built-in one: it is thrown, passes up the call chain, and is caught by type.
- If the class extends Exception, the method that throws it must declare `throws`, and the caller must catch it or declare it too.
- If the class extends RuntimeException, no throws clause is needed.

Program: AgeCheckDemo. InvalidAgeException extends Exception. checkAge() throws it when the age is below 18, and main catches it by type. The ages are hard-coded here; for keyboard input, read the age with Scanner or BufferedReader and pass it to checkAge(). The throw and catch logic stays the same.

```java
class InvalidAgeExceptionB extends Exception {
    InvalidAgeExceptionB(String msg) {
        super(msg);                        // stores the message
    }
}

public class AgeCheckDemoB {
    static void checkAge(int age) throws InvalidAgeExceptionB {
        if (age < 18) {
            throw new InvalidAgeExceptionB("Age " + age + " is below 18");
        }
        System.out.println("Age " + age + " accepted");
    }

    public static void main(String[] args) {
        try {
            checkAge(20);
            checkAge(15);
        } catch (InvalidAgeExceptionB e) {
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

> **Mnemonic E-S-T-C**: Extend the class, call Super(message), Throw it in the rule check, Catch it by type.

> **Common mistake:** forgetting super(msg). The exception still works, but getMessage() returns null.

> **If asked for fewer marks:** 8 marks = the checked and unchecked table, the four steps with Fig 3.10 and the program. 5 marks = the table and the four steps, without the program.

> **Quick recall** Checked = extends Exception, must be caught or declared. Unchecked = extends RuntimeException, no forced handling. Custom: extend, super(msg), throw new, catch by type.

### Q11. What is the Java Virtual Machine? Explain its architecture. How does bytecode make Java platform independent? Differentiate between JDK, JRE and JVM.

Unit 1 · 15 marks · Very likely · The paper with your own code asked "need of the JVM, explain its architecture" for 8 marks (Dec 2025 311501 Q2(a)). The JVM is in 5 of the 8 papers in all: also Dec 2022 311501 Q6(b), Dec 2023 311501 Part A (h), Dec 2024 311501 Part A (b, j), May 2024 312402 Part A (f). Unit I has few long topics, and Part B must cover every unit, so this is the most likely Unit I question.

> **Definition:** The **JVM** (Java Virtual Machine) is a runtime engine. It loads the intermediate **bytecode** (the `.class` file made by javac), verifies it, and converts it into machine code for the CPU.

**Fig 1.6 · Java compilation and execution pipeline**

Diagram labels: Hello.java | Source code | javac | Hello.class | Bytecode | JVM | Machine Code | CPU execution

Draw it: horizontal chain from.java file box through javac arrow to.class bytecode box through JVM arrow to machine code box.

**Why the JVM is needed**

- javac does not produce CPU instructions. It produces bytecode for a virtual machine.
- Each operating system and CPU has its own JVM. The bytecode stays the same, so one `.class` file runs on Windows, Linux or macOS.
- The JVM also manages memory (heap, garbage collector) and checks the bytecode before it runs.

**Architecture: three subsystems**

**Fig 1.7 · JVM Internal Architecture Subsystems**

Diagram labels: Class Loader Subsystem | Load → Link (Verify, Prepare, Resolve) → Initialize | Method Area | Class structures | Heap Area | Objects & GC | Stack Area | Frames & locals | PC Register | Next instruction | Native Stack | C/C++ frames | Execution Engine | Interpreter + JIT Compiler + Garbage Collector

Draw it: stack diagram showing Class Loader at top, 5 Runtime Data Areas in middle rows, and Execution Engine at bottom.

**Class loader subsystem**:

  - **Loading**: reads the.class file.
  - **Linking**: verification, preparation and resolution.
  - **Initialization**: runs the static initializers.

**Runtime data areas**:

  - Method area: class structure, field and method data, static variables.
  - Heap: all objects and their instance variables, cleaned by the garbage collector.
  - Java stack: one frame per active method, holding local variables and partial results.
  - PC register and native method stack.

**Execution engine**:

  - Interpreter: executes bytecode one instruction at a time.
  - JIT (just-in-time) compiler: turns frequently run bytecode into native CPU code for speed.
  - Garbage collector: frees heap memory that is no longer referenced.

**JDK, JRE and JVM**

**Fig 1.1 · Relationship between JDK, JRE, and JVM**

Diagram labels: JDK (Java Development Kit) | Development tools (javac, jar, jdb) + JRE | JRE (Java Runtime Environment) | Library classes (rt.jar / java.base) + JVM | JVM (Java Virtual Machine) | Executes bytecode on target CPU & OS

Draw it: three nested rectangles with JDK on top, JRE in the middle, JVM inside at the bottom.

| Feature | JDK | JRE | JVM |
|---|---|---|---|
| Full form | Java Development Kit | Java Runtime Environment | Java Virtual Machine |
| Purpose | Development and compilation | Running applications | Executing bytecode |
| Contains | JRE plus tools such as javac | JVM plus core libraries | Class loader and execution engine |
| Used by | Java developers | End users who run programs | Internal engine |

**Compile time and run time**: javac checks the source for syntax errors and translates it into bytecode (.class). At run time, the class loader loads the bytecode, the JVM verifies it, and the execution engine runs it as CPU instructions.

**How the JVM handles an exception**: if no catch block matches, the JVM's default exception handler prints the exception name, the message and the stack trace, then ends the program.

> **Common mistake:** thinking bytecode is CPU machine code. Bytecode is for the JVM; the JVM turns it into CPU instructions.

> **If asked for fewer marks:** 8 marks = definition, the need for the JVM and the architecture with Fig 1.7. 5 marks = definition, Fig 1.6 and the JDK, JRE and JVM table.

> **Quick recall** JDK = JRE + tools; JRE = JVM + libraries; the JVM executes bytecode. Same bytecode runs anywhere because each OS has its own JVM.

### Q12. What is thread synchronization? Explain synchronized methods and synchronized blocks with a program. What is thread priority? Explain the producer-consumer problem using wait() and notify().

Unit 3 · 15 marks · Likely · Thread synchronization is in Dec 2025 BCA 311508 Part A (a) and Dec 2025 B.Sc (MAC) 326507 Part A (i). Thread priority is in 311508 Part A (e). Synchronization or priority is asked in 5 of the 8 papers.

> **Definition: Synchronization** controls access to shared data so that only one thread at a time runs the code that changes it. Each object has one lock; a synchronized method or block must get that lock first.

**1. Why it is needed: race condition**

- `count++` is three steps: read the value, add 1, write it back. Two threads can interleave these steps.
- The result then depends on timing, and one update is lost.

**Fig 3.19 · Lost update: both threads read 5, so two increments leave the counter at 6**

Diagram labels: Thread A | Thread B | time | A reads counter = 5 | B reads counter = 5 | A writes counter = 6 | B writes counter = 6 | counter = 6, should be 7

Draw it: two columns headed Thread A and Thread B, four boxes in time order (reads, reads, writes, writes), one result box at the bottom.

> **Example: lost update (counter starts at 5)**

> 1. Thread A reads counter: 5.

> 2. Thread B reads counter: 5. A has not written yet.

> 3. A adds 1 and writes 6.

> 4. B adds 1 to its copy of 5 and writes 6, overwriting A.

> Two increments were done, but the counter is 6. The correct value is 7.

**2. Two forms of synchronization**

- Synchronized method: `synchronized void increment() {... }` locks the whole method body on the object.
- Synchronized block: `synchronized (obj) {... }` locks only the statements in its braces, on the object named in the brackets.
- The lock is released when the method or block ends, also when an exception leaves it.
- All access to the shared data must use the same lock. Locking different objects protects nothing.

**Fig 3.20 · Lock life cycle for one synchronized section, from entry to release**

Diagram labels: Thread reaches synchronized code | Gets the lock (monitor) of the object | Runs the code alone; other threads wait at the door | Lock released when the block or method ends | Next waiting thread gets the lock

Draw it: a vertical chain of five boxes, start and end boxes as ovals, the middle box highlighted.

Program: two threads each call increment() 1000 times on one shared object. The total is always 2000, because the method is synchronized.

```java
class SharedCounterB {
    int count = 0;
    synchronized void increment() { count++; }    // one thread at a time
}

class CounterThreadB extends Thread {
    SharedCounterB shared;
    CounterThreadB(SharedCounterB shared) { this.shared = shared; }
    public void run() { for (int i = 0; i < 1000; i++) shared.increment(); }
}

public class SyncCounterDemoB {
    public static void main(String[] args) throws InterruptedException {
        SharedCounterB c = new SharedCounterB();
        CounterThreadB t1 = new CounterThreadB(c), t2 = new CounterThreadB(c);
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

**3. Thread priority**

**Fig 3.18 · Priority scale: 1 is the lowest, 10 the highest, 5 is the default for a new thread**

Diagram labels: MIN | NORM | MAX | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | default

Draw it: a horizontal line, ten small ticks numbered 1 to 10, the three named points MIN, NORM and MAX marked above it.

- Priority is an integer from 1 to 10. Thread.MIN_PRIORITY = 1, Thread.NORM_PRIORITY = 5, Thread.MAX_PRIORITY = 10. A new thread takes the priority of the thread that creates it, so threads started from main begin at 5.
- `setPriority(int)` sets it and `getPriority()` reads it. A value outside 1 to 10 throws IllegalArgumentException.
- Priority is only a hint to the scheduler. The operating system decides the actual order, so correct output must never depend on it.

**4. Producer-consumer problem**

**Fig 3.22 · The producer and consumer steps, with wait() and notify() as the hand-over**

Diagram labels: Producer loop | 1. If the slot is full, call | wait() |. | 2. Store the item and set full to true. | 3. Call | notify() | to wake the consumer. | Consumer loop | 1. If the slot is empty, call | 2. Take the item and set full to false. | to wake the producer.

Draw it: two cards side by side, Producer loop and Consumer loop, three numbered steps on each card.

- A producer puts items into a shared buffer and a consumer takes them out. The consumer must not take from an empty buffer, and the producer must not overwrite an item that is not yet taken.
- The buffer methods are synchronized, so only one thread changes the buffer at a time.
- `wait()`: the thread releases the lock and sleeps until notified. `notify()` wakes one waiting thread; `notifyAll()` wakes all of them.
- wait(), notify() and notifyAll() belong to the Object class. Called outside synchronized code, they throw IllegalMonitorStateException.
- Put wait() inside a while loop, so the condition is tested again after the thread wakes.

Program: a single-slot buffer. The producer thread puts 1 to 5 and main is the consumer. Each Consumed line comes before the next Produced line.

```java
class SingleSlotB {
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
class ProducerThreadB extends Thread {
    SingleSlotB slot;
    ProducerThreadB(SingleSlotB slot) { this.slot = slot; }
    public void run() {
        try {
            for (int i = 1; i <= 5; i++) slot.put(i);
        } catch (InterruptedException e) { System.out.println("Producer interrupted"); }
    }
}
public class ProdConsDemoB {
    public static void main(String[] args) throws InterruptedException {
        SingleSlotB slot = new SingleSlotB();
        ProducerThreadB p = new ProducerThreadB(slot);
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

| Basis | wait() | sleep(ms) |
|---|---|---|
| Defined in | Object class | Thread class (static method) |
| Lock | Releases the lock on the object | Keeps any lock it holds |
| Must be called | Inside synchronized code | Anywhere |
| Thread wakes when | notify() or notifyAll() is called, or the wait time ends | The time ends, or another thread calls interrupt() |

> **Mnemonic Wait lets the lock go, sleep keeps it.**

> **Common mistake:** a thread with priority 10 does not always run first, and two threads of the same priority do not take fixed turns.

> **If asked for fewer marks:** 8 marks = synchronization with the lost-update example, Fig 3.20 and the SyncCounterDemo program. 7 marks = add thread priority with Fig 3.18. 5 marks = producer-consumer bullets with Fig 3.22, no program.

> **Quick recall** Race condition = result depends on timing. Synchronized method locks the whole method, block locks chosen statements. Producer waits when the slot is full, consumer waits when it is empty.

### Q13. What is object serialization? Explain how objects are written to and read from a file, with a program. Explain the role of transient and static fields.

Unit 4 · 15 marks · Very likely · Serialization appeared in only 1 of the 8 papers, but that one is the paper with your own code: "Why do we need object serialization? Write a program" (Dec 2025 311501 Q4(b), 6 marks). The older-code papers did not have it in their syllabus. Unit IV is short (streams, console, files, serialization) and Part B must cover it, so serialization is one of very few candidates. File streams, which this answer builds on, are in 7 of the 8 papers.

> **Definition: Serialization** converts the state of an object into a stream of bytes. **Deserialization** is the reverse: the bytes are read back and rebuilt into an object of the same class.

**Fig 4.24 · Serialization: the object passes through ObjectOutputStream and leaves as a byte stream**

Diagram labels: Java object | state in memory | Serializable | class allowed | ObjectOutputStream | writeObject() | byte stream | bytes | File or network

Draw it: five boxes in a row with arrows, the box names and small labels as shown; shade the byte stream box.

**Uses of serialization**

- Saving object state permanently.
- Storing objects in files, and transferring them across a network.
- Supporting caching, and sending objects between Java applications.
- Saving application sessions.

**Steps to serialize and deserialize**

1. Make the class implement `Serializable`.
2. Create the object with `new`.
3. Open an ObjectOutputStream on a FileOutputStream, then call `writeObject(obj)` for each object and `close()`.
4. Open an ObjectInputStream on a FileInputStream, call `readObject()` in the same order, cast each result, then `close()`.

**Fig 4.25 · Deserialization: the bytes are read back and rebuilt into an object of the same class**

Diagram labels: File or network | byte stream | ObjectInputStream | readObject() | cast to the class | object with fields restored

Draw it: five boxes in a row, the reverse of Fig 4.24, with arrows pointing right.

- **Serializable** is a marker interface: it declares no methods. It only allows the class to be saved.
- `writeObject()` writes the object and every object it refers to. Each of those must also be Serializable, or NotSerializableException is thrown.
- `readObject()` returns an Object, so the result must be cast. Objects must be read in the order they were written. The constructor does not run when an object is read back.
- A class that cannot be found at read time throws ClassNotFoundException, a checked exception.

**transient and static fields**

- **transient** fields are not saved. After reading they get default values (0, null or false).
- **static** fields belong to the class, not the object, so they are not saved. Reading shows the static value the class has at that moment.
- **serialVersionUID** is the version number of the class. If the class changes and the number no longer matches the file, reading is refused.

**Fig 4.26 · Which parts of an object reach the file**

Diagram labels: Saved | Instance fields such as rollNo, name, marks | Not saved: transient | Not saved: static

Draw it: three boxes side by side, left to right: Saved (shaded), Not saved: transient, Not saved: static; write the example field names inside each box.

| Point | Serialization | Deserialization |
|---|---|---|
| Meaning | Object to bytes | Bytes to object |
| Stream class | ObjectOutputStream | ObjectInputStream |
| Method | `writeObject(obj)` | `readObject()`, returns Object, needs a cast |
| Checked exceptions | IOException | IOException and ClassNotFoundException |
| Transient and static fields | Not written | Transient gets a default value; static keeps the class value |

Program 1: two Student objects are written to student.dat, then read back in the same order. Both steps happen in one run.

```java
// ready to run: creates student.dat itself, no input
import java.io.*;

class StudentDataB implements Serializable {
    int rollNo; String name; double marks;
    StudentDataB(int r, String n, double m) { rollNo = r; name = n; marks = m; }
}

public class SerialDemoB {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("student.dat"));
        out.writeObject(new StudentDataB(101, "Rahul", 90.5));   // object 1
        out.writeObject(new StudentDataB(102, "Riya", 78.0));    // object 2
        out.close();

        ObjectInputStream in = new ObjectInputStream(new FileInputStream("student.dat"));
        StudentDataB a = (StudentDataB) in.readObject();           // same order as written
        StudentDataB b = (StudentDataB) in.readObject();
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

class BankAccountB implements Serializable {
    private static final long serialVersionUID = 1L;    // version of this class
    static String bank = "Old Bank";                    // static: not saved
    String user;
    transient String pin;                               // transient: not saved
    BankAccountB(String u, String p) { user = u; pin = p; }
}

public class TransientStaticDemoB {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("acc.dat"));
        out.writeObject(new BankAccountB("Asha", "4321"));
        out.close();
        BankAccountB.bank = "New Bank";                      // change the static field
        ObjectInputStream in = new ObjectInputStream(new FileInputStream("acc.dat"));
        BankAccountB a = (BankAccountB) in.readObject();
        in.close();
        System.out.println("User: " + a.user);
        System.out.println("PIN: " + a.pin);                // transient: default value
        System.out.println("Bank: " + BankAccountB.bank);    // static: current class value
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

> After readObject(), pin has the default value of a String, which is null.

> Output: User: Asha, PIN: null, Bank: New Bank. The static bank value is the one set before reading.

> **Mnemonic Static stays, Transient skips**: neither is written to the file.

> **Common mistake:** forgetting `implements Serializable`. The program compiles, but writeObject() throws NotSerializableException at run time.

> **If asked for fewer marks:** 8 marks = definition, the uses, the steps and Fig 4.25 with the SerialDemo program. 5 marks = definition, the steps and the serialization table, no program.

> **Quick recall** Serialization = writeObject() through ObjectOutputStream; deserialization = readObject() through ObjectInputStream with a cast; the class must implement Serializable; transient is skipped; static is not stored.

### Q14. Explain the primitive data types in Java with their sizes and default values. Explain widening and narrowing conversions. Write a program that takes command-line arguments and prints the table of a given number in the form a*b = c.

Unit 1 · 15 marks · Likely · The command-line table task is Dec 2024 311501 Part B Q2(a), 10 marks. Data types are Dec 2024 311501 Part B Q5(b) (5 marks) and May 2024 312402 Part B Q3(a) (5 marks).

> **Definition:** A **primitive data type** is a built-in type that holds a simple value directly in memory, without creating an object. Java has 8 primitive types.

| Type | Size | Default value | Range |
|---|---|---|---|
| `byte` | 8 bits (1 byte) | `0` | -128 to 127 |
| `short` | 16 bits (2 bytes) | `0` | -32,768 to 32,767 |
| `int` | 32 bits (4 bytes) | `0` | -2^31 to 2^31-1 |
| `long` | 64 bits (8 bytes) | `0L` | -2^63 to 2^63-1 |
| `float` | 32 bits (4 bytes) | `0.0f` | about 1.4e-45 to 3.4e+38 |
| `double` | 64 bits (8 bytes) | `0.0d` | about 4.9e-324 to 1.7e+308 |
| `char` | 16 bits (2 bytes) | `'\u0000'` | 0 to 65,535 (Unicode) |
| `boolean` | 1 bit (JVM dependent) | `false` | `true` or `false` |

**Fig 1.10 · Hierarchy tree of Java Data Types**

Diagram labels: Java Data Types | Primitive | Integral (byte, short, int, long) | Floating Point (float, double) | Character (char) | Boolean (boolean) | Non-Primitive | Classes, Arrays, Interfaces

Draw it: top node Data Types branching into Primitive and Non-Primitive, listing the 8 primitives under Primitive.

**Variables**

- **Local** variable: declared inside a method or block. It has no default value and must be given a value before use.
- **Instance** variable: one copy per object. **Static** variable: one copy per class, shared by all objects.

**Widening and narrowing**

- **Widening** (implicit): a smaller type becomes a larger one automatically, with no data loss: byte → short → int → long → float → double.
- **Narrowing** (explicit): a larger type is converted to a smaller one with a cast, and data can be lost. `(int) 9.8` gives 9.

**Fig 1.11 · Automatic Widening Conversion hierarchy**

Diagram labels: byte | auto | short / char | int | long | float / double

Draw it: horizontal chain of types from byte up to double connected with right arrows for implicit widening.

Program: primitive data types, widening and narrowing casts.

```java
public class DataTypeDemoB {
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

**Operators**: arithmetic (+ - * / %), unary and increment (++, --), relational (==!= > < >= <=), logical (&&, ||,!), bitwise (&, |, ^, ~, shifts), assignment (=, +=,...), cast (type), ternary (cond? a: b) and instanceof. The && operator stops evaluating when the first condition is false; the & operator does not.

**Fig 1.14 · Operator precedence from highest (1) to lowest (10); left to right inside a level unless marked**

Diagram labels: 1. Postfix / unary | () ++ --! ~ (type) | (right to left) | 2. Multiplicative | * / % | 3. Additive | + - | 4. Shift | << >> >>> | 5. Relational | < > <= >= instanceof | 6. Equality | ==!= | 7. Bitwise | & | then | ^ | | | 8. Logical | && | || | 9. Ternary |?: | 10. Assignment | = += -= *=

Draw it: ten boxes in order, top to bottom; mark levels 1, 9 and 10 "right to left".

**Command-line arguments**

- Each command-line argument reaches main() through the `String[] args` parameter, as a String.
- `args.length` is the count, and `args[0]` is the first argument. Convert a number with `Integer.parseInt(args[0])`.
- From a terminal: `java ArgsTableB 7 5` prints the table of 7 from 1 to 5. The checker passes no arguments, so the program sets args in code.

```java
// Prints the table of a number given on the command line: a*b = c
public class ArgsTableB {
    public static void main(String[] args) {
        // Set in code because the checker passes no arguments.
        // Real run from a terminal:  java ArgsTableB 7 5
        args = new String[] {"7", "5"};
        int number = Integer.parseInt(args[0]);   // every argument arrives as a String
        int limit = Integer.parseInt(args[1]);
        System.out.println("Table of " + number);
        for (int b = 1; b <= limit; b++) {
            int c = number * b;
            System.out.println(number + "*" + b + " = " + c);
        }
    }
}
```

Output:
```
Table of 7
7*1 = 7
7*2 = 14
7*3 = 21
7*4 = 28
7*5 = 35
```

> **Mnemonic** widening order **B-S-I-L-F-D** (Byte, Short, Int, Long, Float, Double).

> **Common mistake:** writing `int x = 9.8;`. A double cannot go into an int without an explicit cast.

> **If asked for fewer marks:** 8 marks = the data type table, the variable and widening/narrowing bullets with Fig 1.11, and the command-line program. 5 marks = the data type table and the widening/narrowing bullets.

> **Quick recall** 8 primitive types; widening is automatic, narrowing needs a cast; command-line arguments arrive as Strings in args[].

### Q15. Write short notes on any three of the following: (a) static methods and static members, (b) the final keyword, (c) the this and super keywords, (d) access modifiers, (e) objects as method arguments and containership.

Unit 2 · 15 marks · Likely · "Write short notes on any three" appears in Dec 2025 BCA 311508 Q7 (static methods, 15 marks) and Dec 2025 B.Sc (MAC) 326507 Q7. The final keyword is in 6 of the 8 papers, this in 5 and access modifiers in 3.

#### (a) Static methods and static members

> **Definition:** A **static** member belongs to the class, not to an object. There is one shared copy for all objects. A static method is called as `ClassName.method()`.

**Fig 2.7 · Each object has its own name, but all share the single static count**

Diagram labels: v1: name=Aman | v2: name=Riya | v3: name=Kabir | static count = 3 | one shared copy, stored with the class

Draw it: three object boxes on top, one shaded box below labelled static count, three arrows down into it.

- A static variable has one copy, shared by all objects, and is created when the class is loaded.
- A static method can use static members directly, but cannot use this, super or instance variables.
- A static block runs once, when the class is loaded, before any object is created.
- `main` is static, so the JVM can call it without creating an object.

```java
class VisitorB {
    static int count;            // ONE shared copy for all objects
    String name;                 // separate copy in each object

    static {                     // static block: runs once, when class loads
        count = 0;
        System.out.println("static block ran");
    }
    VisitorB(String n) {
        name = n;
        count++;                 // every new object updates the shared copy
    }
    static void report() {       // static method: called without an object
        System.out.println("Visitors so far = " + count);
    }
}

public class CounterDemoB {
    public static void main(String[] args) {
        new VisitorB("Aman");
        new VisitorB("Riya");
        new VisitorB("Kabir");
        VisitorB.report();
    }
}
```

Output:
```
static block ran
Visitors so far = 3
```

> **Common mistake:** using an instance field inside main directly. A static method has no this, so create an object first.

#### (b) The final keyword

> **Definition: final** is a non-access modifier that locks a variable, a method or a class.

**Fig 2.26 · The three places final can appear and what each one locks**

Diagram labels: final variable | value fixed after initialisation — behaves like a constant | final method | body fixed — a subclass cannot override it | final class | class fixed — no subclass, cannot be extended

Draw it: three boxes in a row, shade all three, one line of text under each.

- **final variable**: a constant. It is given a value once, at declaration or in the constructor, and never changed after that.
- **final method**: can still be inherited and called, but a subclass cannot override it.
- **final class**: cannot be extended. Its objects and methods still work. String is a final class.

| Applied to | What it prevents | Still allowed |
|---|---|---|
| Variable | Re-assigning the value after it is initialised | Reading the value |
| Method | A subclass overriding it | A subclass inheriting and calling it |
| Class | Any class extending it | Creating objects and calling methods |

#### (c) The this and super keywords

> **Definition: this** refers to the current object. **super** refers to the immediate parent class.

**Fig 2.6 · Three ways Java resolves a name instead of the C++:: operator**

Diagram labels: this.value | ClassName.count | static member that belongs to the class | super.value | member of the parent class that the child has hidden

Draw it: three side-by-side boxes titled this., ClassName., super. with one line under each.

- `this.field = value` separates a field from a parameter with the same name.
- `this(...)` calls another constructor of the same class. It must be the first statement.
- `super.field` and `super.method()` reach the parent's member that the child has hidden or overridden.
- `super(...)` calls the parent's constructor. It must be the first statement.

```java
class ParentB {
    int value = 100;
}

class ChildB extends ParentB {
    static int count = 7;        // static (class) variable
    int value = 20;              // hides Parent's value

    void show(int value) {       // parameter shadows the field
        System.out.println("local value  = " + value);
        System.out.println("this.value   = " + this.value);
        System.out.println("super.value  = " + super.value);
        System.out.println("Child.count  = " + ChildB.count);
    }
}

public class ScopeDemoB {
    public static void main(String[] args) {
        ChildB c = new ChildB();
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

#### (d) Access modifiers

> **Definition:** An **access modifier** decides from where a class, field, method or constructor can be used. Java has private, default (no keyword written), protected and public.

**Fig 2.23 · Access modifiers, narrowest to widest: private inside default inside protected inside public**

Diagram labels: public: everywhere | protected: package + subclass elsewhere | default: same package only | private: same class only

Draw it: four nested rectangles, each ~35px bigger on every side; label each in the gap above the next one; shade the innermost.

| Modifier | Within class | Within package | Outside package, by subclass | Outside package |
|---|---|---|---|---|
| private | Y | N | N | N |
| default | Y | Y | N | N |
| protected | Y | Y | Y | N |
| public | Y | Y | Y | Y |

> **Mnemonic** widening scope **C-P-S-E**: Class only (private), Package (default), Subclass elsewhere (protected), Everyone (public).

#### (e) Objects as method arguments and containership

- Java passes a copy of the object's reference. A method can change the object's fields, but reassigning the parameter does not change the caller's variable.
- **Containership** (HAS-A): a class holds an object of another class as a field. A Bike HAS-A Engine, so the Bike delegates work to the engine.

**Fig 2.28 · Containership: an Engine object lives inside every Bike object**

Diagram labels: Bike | model | Engine engine | Bike HAS-A Engine

Draw it: one big box Bike, a smaller shaded box Engine inside it, write HAS-A below.

> **If asked for fewer marks:** 8 marks = any two notes in full with their figures. 5 marks = one note in full, for example (b) final with Fig 2.26 and its table.

> **Quick recall** static = one shared copy per class; final = constant, no override, no extend; this = current object; super = parent; access = private < default < protected < public.

### Q16. Explain one-dimensional and two-dimensional arrays in Java with a program. Explain the if-else, switch, for, while and do-while statements. Explain how to read input from the console using BufferedReader or Scanner, and print formatted output with printf.

Unit 1 and Unit 4 · 15 marks · Syllabus gap · No paper asked this combined question in the 8 papers. Each part is a syllabus line: arrays and control statements are in Unit I, console input and printf are in Unit IV.

#### (a) Arrays

> **Definition:** An **array** is a fixed-size, indexed collection of elements of the same type, stored in heap memory. Indices run from 0 to `length - 1`.

**Fig 1.21 · 1D Array memory structure and zero-based indexing**

Diagram labels: 12 [0] | 45 [1] | 7 [2] | 23 [3] | 89 [4] | 34 [5] | Contiguous Heap Memory Locations (arr.length = 6)

Draw it: horizontal strip of 6 contiguous boxes with values and zero-based indices [0] to [5].

- **Declaration** only creates a reference: `int marks[];` or `int[] marks;`.
- **Creation** with `new` allocates the elements, and each gets the default value: `marks = new int[6];`.
- **Declaration with values**: `int marks[] = {60, 58, 70, 80, 78, 89};`.
- **2D array**: `int m[][] = new int[3][6];` is 3 rows and 6 columns, accessed as `m[r][c]`.
- **Jagged array**: a 2D array whose rows have different lengths.

**Fig 1.22 · Memory layout comparison between 2D Regular Array and Jagged Array**

Diagram labels: 2D Matrix Array (2x2) | [0][0]=1 | [0][1]=2 | [1][0]=3 | [1][1]=4 | Jagged Array Layout | row[0] | val 1 | val 2 | row[1] | val 3

Draw it: left diagram 2x2 grid for regular 2D array, right diagram rows with different column lengths for jagged array.

Program 1: a 1D array, with its sum and maximum.

```java
public class Array1DDemoB {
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

Program 2: a 2D array, with rows and columns traversed by nested loops.

```java
public class TwoDarrayB {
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

#### (b) Control statements

- **if** and **if-else**: the block runs when the condition is true (the else block when it is false). An else-if ladder tests several conditions in turn.
- **switch**: a multi-way branch on an int, char or String value. `break` stops the fall-through to the next case.
- **for**: entry-controlled, used when the number of repetitions is known.
- **while**: entry-controlled, the condition is tested first, so the body may run zero times.
- **do-while**: exit-controlled, the body runs at least once.
- `break` leaves the innermost loop or switch. `continue` skips to the next iteration.

**Fig 1.19 · Flowchart comparison between while (entry-controlled) and do-while (exit-controlled) loops**

Diagram labels: while Loop (Entry-controlled) | Condition? | Loop Body | do-while Loop (Exit-controlled)

Draw it: left diagram for while (condition top, body bottom), right diagram for do-while (body top, condition bottom).

#### (c) Console input and formatted output

- **BufferedReader** with InputStreamReader: `readLine()` returns a whole line as a String, and null at the end of input. Convert numbers with `Integer.parseInt()`.
- **Scanner**: `next()` reads one token; `nextLine()` reads the rest of the line; `nextInt()` reads an int.
- After `nextInt()`, the Enter key is still in the input. One extra `nextLine()` clears it (Fig 4.11).
- **printf()** formats output: %d integer, %f or %.2f decimal, %s String, %c char, %b boolean, %x hexadecimal, %n new line.

**Fig 4.11 · Why the first nextLine() after nextInt() returns an empty string**

Diagram labels: User types 20, then Enter | nextInt() reads 20 and stops before the newline | The newline stays in the input | Extra nextLine() reads the empty rest of that line | Next nextLine() reads New Delhi | Done

Draw it: two ovals (start and end), four boxes in a column between them, the second box highlighted.

Program: Scanner reads a name, an age and a city from the keyboard. The input is given in data-stdin, which the checker feeds.

```java
import java.util.Scanner;

public class ConsoleScannerDemoB {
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

> **Common mistake:** `printf("%d", 85.5)` compiles but fails at run time with IllegalFormatConversionException. Use %f or %.2f for a double.

> **If asked for fewer marks:** 8 marks = the array definition, Fig 1.21 and Array1DDemo, with the array bullets. 5 marks = the control statements bullets with Fig 1.19, or the console input bullets with Fig 4.11.

> **Quick recall** Arrays: declare, new, index from 0. Loops: for known count, while tests first, do-while runs once. Input: readLine gives a line, nextInt a number; printf uses %d, %f, %s.

### 1.5-mark questions

- **1. (a) Differentiate between object-oriented and procedure-oriented programming. Is Java purely object oriented?**: Procedure-oriented programming focuses on the process (functions, top-down). Object-oriented programming focuses on data (objects and classes, bottom-up). Encapsulation gives data security and inheritance gives reuse. Java is object oriented, but its primitive types such as int and char hold simple values without creating an object, so it is not purely object oriented in the strictest sense.

- **2. (b) What is the difference between a class and an object?**: A class is a blueprint that defines the fields and methods common to one kind of thing. An object is an instance of a class, created with new in memory, with its own state (field values) and behaviour (methods).

- **3. (c) What are the uses of the this keyword?**: this.field refers to the current object's field when a parameter has the same name. this(...) calls another constructor of the same class and must be the first statement.

- **4. (d) Name three uses of the final keyword.**: A final variable is a constant that cannot be changed once initialised. A final method cannot be overridden by a subclass. A final class cannot be extended; String is an example.

- **5. (e) Differentiate between an abstract class and an interface.**: An abstract class uses the abstract keyword and is extended by one parent; it may have constructors, any variables, and both abstract and concrete methods. An interface uses the interface keyword and is implemented by a class (many are allowed); its methods are public abstract and its variables are public static final constants; it has no constructors.

- **6. (f) Differentiate between checked and unchecked exceptions.**: Checked exceptions (IOException, ClassNotFoundException) extend Exception; the compiler forces a catch or a throws. Unchecked exceptions extend RuntimeException (ArithmeticException, NullPointerException) and need no handling.

- **7. (g) What is the difference between run() and start()? Differentiate between extends Thread and implements Runnable.**: start() creates a new thread that then calls run(). Calling run() directly runs the code in the current thread, so no new thread is made. A class can extend Thread (only one superclass) or implement Runnable (free to extend another class, and one task can go to several threads).

- **8. (h) What is thread synchronization? What is thread priority?**: Synchronization lets only one thread at a time run code that changes shared data, using the lock of an object (a synchronized method or block). Thread priority is an integer from 1 to 10 (5 for threads created in main) that the scheduler uses only as a hint.

- **9. (i) Differentiate between byte streams and character streams.**: Byte streams (InputStream, OutputStream, FileInputStream) handle 8-bit bytes for binary data such as images. Character streams (Reader, Writer, FileReader) handle 16-bit Unicode characters for text.

- **10. (j) What is the Java Virtual Machine? What is bytecode?**: The JVM is the runtime engine that loads the bytecode (.class file), verifies it and runs it by interpreting it or compiling it just in time. Bytecode is the platform-independent code made by javac, so one.class file runs on any operating system that has a JVM.

- **11. What is the scope of a Java variable?**: The scope is the block in which a variable can be used; a block runs from { to }. A local variable exists only while its block runs. An instance variable lives as long as its object, and a static variable as long as its class is loaded.

- **12. How is data hiding implemented in Java? Why is encapsulation useful?**: Data hiding is done by declaring fields private, so only the class's own code can access them. Encapsulation binds the data and the methods together in one class. It protects the data from outside misuse and makes the class easier to change and debug.

- **13. What is the significance of each word in public static void main(String[] args)?**: public: the JVM can call it from outside the class. static: the JVM can call it without creating an object. void: it returns no value. main: the name the JVM looks for as the entry point. String[] args: the command-line arguments.

- **14. How do we set the CLASSPATH?**: Set it when the.class file is in another folder or drive, for example set classpath=C:\classes;. The dot is the current folder. javac and java then search these folders as well.

- **15. Name three built-in exception classes.**: ArithmeticException (divide by zero), ArrayIndexOutOfBoundsException (index out of range), NullPointerException (method called on null). NumberFormatException and IOException are also built in.

- **16. What does the JVM do when an exception occurs in a program?**: If no catch block handles the exception, the JVM's default exception handler prints the exception name, its message and the stack trace, then ends the program.

- **17. What is the purpose of the try-catch block?**: The try block holds the code that may throw an exception. The catch block names one exception type and holds the code that runs when that type is thrown, so the program can continue instead of stopping.

- **18. What are the benefits of multithreaded programming?**: Responsive programs, since one thread can wait while another keeps the screen responding. Economy, since a thread is cheaper to create and switch than a process. Shared memory between threads, and parallel execution on multi-core CPUs.

- **19. List the access specifiers used in Java.**: private: only inside the same class. default (no keyword): same package. protected: same package, plus subclasses in other packages. public: everywhere.

- **20. What is method overriding? Give an example.**: A child class gives its own body to a parent method with the same name, parameters and return type. A call through a parent reference runs the child's version at run time, for example Animal.sound() overridden by Dog.sound().

- **21. Define abstraction with a simple example.**: Abstraction hides the implementation detail and shows only the functionality. Example: a user pays by UPI by typing the amount and pressing send, while the steps behind the payment stay hidden.

- **22. What is the role of the super keyword in inheritance?**: super refers to the parent class. super.field and super.method() reach a parent member that the child has hidden or overridden. super(...) calls the parent's constructor and must be the first statement.

- **23. What is an object in Java?**: An object is an instance of a class, created with new. It has its own state (its field values) and behaviour (the methods of its class).

- **24. How do we declare a method static?**: Write the static keyword before the return type, for example public static void show(). A static method is called as ClassName.show() without creating an object, and it cannot use instance variables directly.

- **25. What is the default value of a local variable?**: A local variable has no default value. It must be given a value before it is used. Instance and static variables get default values (0, null or false), but local variables do not.

- **26. What is a file in Java?**: The File class (package java.io) represents a file or a directory path. It can check, create or delete the entry, but it does not read or write the data. The stream classes do the reading and writing.

- **27. Differentiate between wait(), sleep() and yield().**: wait() is an Object method, called inside synchronized code; it releases the lock until notify(). sleep(ms) is a Thread method that pauses the thread for the given time and keeps any lock it holds. yield() is a hint to give up the CPU to other runnable threads.

↑ top
