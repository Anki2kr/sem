## Unit III Exceptions and Multithreading

Exception handling (try, catch, finally, throw, throws, multiple catch, exception classes, user-defined exceptions) and multithreading (processes and threads, thread life cycle, creating threads, priority, synchronization and the producer-consumer problem).

### 3.1 Exceptions and exception handling

An ATM that shows "Card not valid" and returns to the menu is better than one that shuts down in the middle of a cash withdrawal. (galat hone par bhi system chalta rahe)

> **Definition:** An **exception** is an abnormal condition that arises during program execution and breaks the normal flow of instructions. **Exception handling** is the mechanism that detects such a condition, transfers control to code written for it, and lets the program recover or stop cleanly.

**Fig 3.1 Â· Throwable splits into Error and Exception; RuntimeException is one kind of Exception**

Diagram labels: Throwable | root of all errors and exceptions | Error | serious JVM or system problems | OutOfMemoryError | StackOverflowError | Exception | problems the program can handle | RuntimeException | unchecked | IOException | checked | InterruptedException

Draw it: one box on top (Throwable), two boxes under it (Error, Exception), then the leaves under each.

- **Error**: a serious problem of the JVM or the system, for example running out of memory or endless recursion. A program is not expected to catch it.
- **Exception**: a problem the program can foresee and handle, for example wrong input, a missing file or an index beyond the end of an array.
- Exceptions happen at **run time**. A missing semicolon is a **compile-time** error: javac rejects the file, so no program runs and it is not an exception.
- A **logical error** gives a wrong answer without throwing anything (an average computed with the wrong formula). Exception handling cannot find it.
- Without a handler, the JVM's **default exception handler** prints the exception name, the message and the stack trace, then ends the program. The stack trace lists the method calls active at the moment of the error.
- With a handler, the program can show a clear message, close a file, retry, or continue with the next statement.

**Fig 3.2 Â· What happens to an exception when the program has no handler**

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

**Fig 3.3 Â· The five exception keywords and what each one does**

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

**Fig 3.4 Â· Control flow of try, catch and finally: the finally block runs on both paths**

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

**Fig 3.5 Â· How Java picks one catch block; if the type does not match, the next catch is checked, and an exception with no match moves up to the caller**

Diagram labels: Exception thrown inside the try block | Type matches? | That catch block runs | Remaining catch blocks are skipped | Program continues after the try statement

Draw it: vertical flowchart, oval at the top, a diamond for the type test, highlight the box where the catch runs, oval at the bottom.

- Syntax: `try {... } catch (A e) {... } catch (B e) {... }`. Java checks the catch blocks from top to bottom.
- **Multiple throw statements**: one method can throw different types in different branches, for example `throw new ArithmeticException(...)` in one if and `throw new IllegalArgumentException(...)` in another. A single try with several catch blocks then handles each type separately.
- **Order rule**: a subclass must be caught before its superclass. ArithmeticException and ArrayIndexOutOfBoundsException are both subclasses of RuntimeException, so `catch (Exception e)` goes last.
- Wrong order is a compile-time error. javac reports: `exception ArithmeticException has already been caught`.
- **Multi-catch** (Java 7 onward): `catch (NumberFormatException | ArithmeticException e)` uses one block for two types. The alternatives cannot be related by subclassing, and the parameter e is implicitly final, so it cannot be reassigned.
- **Nested try**: the inner try is checked first. If no inner catch matches, the exception moves to the catch blocks of the outer try (Fig 3.6).
- An exception thrown inside a catch block is not handled by the catch blocks of the same try. It goes to the outer try, if there is one.

**Fig 3.6 Â· Nested try: the innermost matching catch gets the exception first**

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

**Fig 3.7 Â· An exception travels up the chain of method calls until a matching catch is found**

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

**Fig 3.8 Â· Rethrow: the object is caught, logged and sent up to the next handler**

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

**Fig 3.9 Â· Common exception classes grouped by checked and unchecked**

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

**Fig 3.10 Â· The four steps of a user-defined exception, from the class to the handler**

Diagram labels: Write class InvalidAgeException extends Exception | Constructor takes a message and calls super(message) | Rule check does throw new InvalidAgeException(...) | Caller uses try and catch, or throws in its header | Handler prints e.getMessage()

Draw it: vertical flowchart of five boxes, ovals at the start and end, shade the throw box.

1. Extend `Exception` for a checked exception, or `RuntimeException` for an unchecked one. The class name should end with Exception.
2. Write a constructor that takes a String and calls `super(message)`, so the message is stored.
3. In the method that checks the rule, raise it with `throw new InvalidAgeException("...")`.
4. Catch it by its type in the caller, or declare it with `throws` in the method header.

**Fig 3.11 Â· A custom exception travels from the rule check to the catch block exactly like a built-in one**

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

**Fig 3.12 Â· A process holds several threads; each thread has its own stack, all threads share the process memory**

Diagram labels: Process (one running program) | Thread 1 | own stack | own program counter | Thread 2 | Thread 3 | Shared by all threads | code, data, heap, open files

Draw it: one large box for the process, three small boxes inside it for the threads, one wide box at the bottom for the shared part.

- A **process** has its own address space. Two processes cannot read each other's variables directly.
- Threads of the **same process** share code, data, heap and open files, so they can use the same variables.
- Each thread has its own **stack**, its own **program counter** (the next instruction to run) and its own registers.
- **Multitasking** means the operating system runs several tasks by switching the CPU between them.
- Java programs use **thread-based** multitasking inside one program, through the `Thread` class and the `Runnable` interface in `java.lang`.

**Fig 3.13 Â· The two kinds of multitasking: the unit being switched is a whole program or a thread**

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

**Fig 3.14 Â· Life cycle of a thread: start, CPU, blocked and dead states with the events that move a thread between them**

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

**Fig 3.15 Â· The two ways to create a thread; both end with start()**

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

**Fig 3.16 Â· Way 2 in order: the task, the thread that carries it, and the call that starts the new thread**

Diagram labels: Runnable object (has run) | passed to | Thread object | start() | new thread runs run()

Draw it: three boxes left to right with labelled arrows: passed to, start().

**Fig 3.17 Â· start() creates a new thread; run() is only a normal method call**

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

**Fig 3.18 Â· Priority scale: 1 is the lowest, 10 the highest, 5 is the default for a new thread**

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

**Fig 3.19 Â· Lost update: both threads read 5, so two increments leave the counter at 6**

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

**Fig 3.20 Â· Lock life cycle for one synchronized section, from entry to release**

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

**Fig 3.21 Â· Single-slot buffer between a producer and a consumer**

Diagram labels: Producer thread | put() waits while full | One shared slot | take() waits while empty | Consumer thread

Draw it: three boxes left to right, Producer, the shared slot in the middle, Consumer, with a labelled arrow on each side.

- The problem has two failures: the consumer can read an empty buffer, and the producer can overwrite an item that was not taken yet.
- The buffer's methods are **synchronized**, so only one thread at a time changes it (see 3.11).
- A thread that cannot continue calls **wait()**. It releases the lock and sleeps until another thread calls **notify()** or **notifyAll()**.
- **notify()** wakes one waiting thread. **notifyAll()** wakes all of them, and is safer when several producers or consumers wait on the same object.
- `wait()`, `notify()` and `notifyAll()` belong to the `Object` class. They must be called inside synchronized code, otherwise Java throws `IllegalMonitorStateException`.
- Put the `wait()` inside a `while` loop that tests the condition again after waking. A thread can wake up and still find the condition false.

**Fig 3.22 Â· The producer and consumer steps, with wait() and notify() as the hand-over**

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

**Fig 4.1 Â· Input stream carries data into the program; output stream carries data out of it**

Diagram labels: Source | keyboard, file, network | input stream | Java program | reads, processes, writes | output stream | Destination | screen, file, network

Draw it: three boxes in a row (Source, Java program, Destination) joined by two arrows. Write input stream on the left arrow and output stream on the right arrow.

- **Input** means data coming into the program. **Output** means data going out of the program to a device or a place.
- One stream works in one direction only. To read and write a file you need an input stream and an output stream.
- Typical sources and destinations: the keyboard, the monitor, a text or binary file, a network connection, another program.
- Java needs I/O for these jobs: accepting user input, displaying results, reading and creating files, storing application data, moving data between systems, and saving and restoring objects.
- **java.io** holds the classes for file handling, byte streams, character streams, buffering, data I/O and object serialization. **java.nio** is the newer package with buffers, channels, paths and asynchronous I/O. This unit covers java.io.

The working of a stream, step by step:

**Fig 4.2 Â· Life of one stream, from the source to close()**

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

**Fig 4.3 Â· A buffer collects small writes and sends them in one block**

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

**Fig 4.4 Â· Two families of streams, each with an input base class and an output base class**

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

**Fig 4.5 Â· InputStream hierarchy**

Diagram labels: InputStream | FileInputStream | FilterInputStream | base of the filter classes | BufferedInputStream | DataInputStream | ByteArrayInputStream | ObjectInputStream | PipedInputStream | SequenceInputStream

Draw it: InputStream on top. Six children in one row. Under FilterInputStream (the second child) draw two boxes.

**Fig 4.6 Â· OutputStream hierarchy**

Diagram labels: OutputStream | FileOutputStream | FilterOutputStream | base of the filter classes | BufferedOutputStream | DataOutputStream | PrintStream | ByteArrayOutputStream | ObjectOutputStream | PipedOutputStream

Draw it: OutputStream on top, five children, and three boxes under FilterOutputStream.

Class hierarchy, character side:

**Fig 4.7 Â· Reader hierarchy**

Diagram labels: Reader | BufferedReader | readLine() | InputStreamReader | bytes to characters | FileReader | CharArrayReader | StringReader | PipedReader

Draw it: Reader on top, five children in a row, FileReader under InputStreamReader.

**Fig 4.8 Â· Writer hierarchy**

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

**Fig 4.9 Â· The three predefined streams, all fields of the System class**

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

**Fig 4.10 Â· Four ways to read keyboard input, each returns a different amount of data**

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

**Fig 4.11 Â· Why the first nextLine() after nextInt() returns an empty string**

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

**Fig 4.12 Â· Anatomy of the format specifier %.2f**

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

**Fig 4.13 Â· A File object is a path; the file appears on disk only when createNewFile() or an output stream creates it**

Diagram labels: new File("notes.txt") | object in memory only | createNewFile() | notes.txt | file on disk

Draw it: three boxes in a row, the first labelled "object in memory only", an arrow labelled createNewFile(), then the box "notes.txt on disk".

- **Constructors**: `File(String pathname)`, `File(String parent, String child)` and `File(File parent, String child)`. The path can be relative (`notes.txt`, taken from the folder where the program runs) or absolute (a full path from the root).
- **Creating the object creates nothing**. `exists()` is false for a new object whose file was never made.
- **createNewFile()** makes an empty file and returns `true`. If the file is already there it returns `false` and changes nothing, so it never overwrites data.
- Most methods return a **boolean** (true or false). `length()` returns a `long`, the size in bytes; it gives 0 for an empty or missing file.
- `delete()` removes a file or an **empty** directory. A folder that still holds files cannot be deleted; `delete()` returns false.
- `list()` returns a `String[]` with the names inside a directory. For a plain file it returns `null`.
- `createNewFile()` throws the checked `IOException`, so the method using it must declare `throws IOException` or catch it.

**Fig 4.14 Â· The File methods grouped by what they do**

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

**Fig 4.15 Â· Writing with a byte stream: open, write the bytes, close**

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

**Fig 4.16 Â· Reading loop: read() gives one byte per call; if the value is not -1, print it and read again; at -1 close the stream**

Diagram labels: Start | Open FileInputStream | ch = read() | ch == -1? | print (char) ch | close() | Stop | no | yes

Draw it: a column of Start, Open, read, a diamond for the -1 test, close and Stop; a box print (char) ch to the right of the diamond with a no arrow, and a loop arrow from it back up to the read box.

**Fig 4.17 Â· File copy: bytes flow from the source through a buffer array into the copy**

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

**Fig 4.18 Â· A data stream wraps a byte stream and turns typed values into bytes**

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

**Fig 4.19 Â· Wrapping: the program talks to BufferedWriter, which passes text to FileWriter, which writes bytes to the disk**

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

**Fig 4.20 Â· Overwrite and append modes of FileWriter**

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

**Fig 4.21 Â· try-with-resources: the resource named in the brackets is closed when the block ends**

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

**Fig 4.22 Â· Counting program: write the file, read it line by line, add up three totals**

Diagram labels: Start | Write sample.txt (3 lines), close it | readLine() until null | lines++; words += pieces; chars += length + 1 | Print the three totals | Stop

Draw it: vertical flowchart with ovals at both ends and four boxes between; shade the readLine box and write "repeat until null" beside it.

General steps of every file program (class notes, section 10.6):

**Fig 4.23 Â· General steps of file handling: name the file, open it with a stream, read or write, close**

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

**Fig 4.24 Â· Serialization: the object passes through ObjectOutputStream and leaves as a byte stream**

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

**Fig 4.25 Â· Deserialization: the bytes are read back and rebuilt into an object of the same class**

Diagram labels: File or network | byte stream | ObjectInputStream | readObject() | cast to the class | object with fields restored

Draw it: five boxes in a row, the reverse of Fig 4.24, with arrows pointing right.

**Fig 4.26 Â· Which parts of an object reach the file**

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
7. Program: read lines from the keyboard (BufferedReader / Scanner) and write them to myfile.txt with FileWriter + BufferedWriter (see Â§4.7).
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

â†‘ top
