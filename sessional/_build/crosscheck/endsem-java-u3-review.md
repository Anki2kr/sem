File checked: C:\Users\ankit\OneDrive\Desktop\SEM5\sessional\_build\frag\java-u3.html (key java, N 3). Topic sections read: 12 (3.1 to 3.12), plus 3.13 short answers (28 Q) and 3.14 long-answer frames (Q1 to Q10). Programs were not re-run for output (per brief); only Java claims, figures, program-to-claim fit and frames were checked.

Format: `<section id> | <HIGH/MED/LOW> | <quote> | <what is wrong> | <correct version>`

u3-procthread | HIGH | "Every Java program starts with one thread, named main." | Wrong as stated. The JVM starts background system threads before and beside main. Test: Thread.getAllStackTraces() on a plain program lists main plus Finalizer, Reference Handler, Signal Dispatcher, Common-Cleaner, Attach Listener, Notification Thread. Only user code starts in main. | "Your program's code starts in one thread, named main, which the JVM creates. The JVM also starts background system threads (Finalizer, Reference Handler, Signal Dispatcher and others); they are not user threads."

u3-sync | MED | "In one of six trial runs on the machine used for these notes, the total was 1746." | Specific statistic with no source; I could not reproduce it. Test: unsynchronised SyncBlockDemo logic, 2000 trial pairs in one JVM, 3 batches: totals below 2000 in 1, 5 and 10 trials (min 1000 and 1899). That is about 0.05 to 0.5 percent per run, not 1 in 6, and 1746 did not appear. The qualitative claim (the count can fall below 2000) is correct. | "Without synchronized, the total can come out below 2000, because updates are lost. How often this happens depends on the machine and the run, so no output for that version is pasted here." Delete the 1746 and "one in six" sentence.

u3-long (Q9 frame, point 10) | MED | "race condition and figure 3.47" | No Fig 3.47 exists. The file has Fig 3.1 to 3.22. The race-condition figure is Fig 3.19. | "race condition and figure 3.19".

u3-long (Q10 frame, point 10) | MED | "figures 3.49 and 3.50" | Neither exists. The wait/notify figures are Fig 3.21 (buffer) and Fig 3.22 (producer and consumer loops). | "figures 3.21 and 3.22".

u3-create | LOW | "This is the answer to the question "which one is advantageous?" in the past papers." | Attribution not verified. In pyq-java-2024 p01 to p03 (May 2024, BCA DS IV sem) there is no "advantageous" question. The other past-paper PNGs were not checked. The 2024 paper does carry the frames' sources: Q6(b) exception keywords with a program, Q6(b) multithreading life cycle with a program, and (i) exception types. | Name the paper and question after checking, or drop "in the past papers".

u3-lifecycle | LOW | "RUNNABLE is not printed, because the thread leaves that state too quickly to catch it at a fixed point." | Wrong reason. LifeCycleDemo prints only when main's spin loop sees TIMED_WAITING, so RUNNABLE is never printed by design. | "RUNNABLE is not printed, because main prints only when the state is TIMED_WAITING."

u3-lifecycle | LOW | Fig 3.14 arrow label "notify, I/O done" (BLOCKED to RUNNABLE) | Label omits "sleep time ends", which the event list (Fig 3.14 text, step 5) includes. | Label: "sleep time over, notify, I/O done".

u3-long (Q1 frame, point 10) | LOW | "guarantees cleanup in finally" | Overclaim. System.exit() and a JVM crash skip finally, and 3.2 says so. | "puts cleanup code in finally, which runs on every normal exit path and on every exception (not after System.exit or a JVM crash)."

u3-exc | LOW | "The class can be declared in the same source file as main, as long as only one class in that file is public and it has the file's name." | Unclear: "it" is ambiguous. Rule: a source file may hold several top-level classes, at most one may be public, and the file must have that public class's name. | "A source file can hold several classes. Only one of them may be public, and the file must have that class's name."

Verified OK (tested with javac/java 21 in scratch, tmp\review\java-u3\t1 to t14):
- throws new Exception: "illegal start of expression" (3.4 common mistake) - correct.
- catch order: "exception ArithmeticException has already been caught" - correct text.
- unreported checked exception: "unreported exception MyEx; must be caught or declared to be thrown" - correct.
- multi-catch with related types: "cannot be related by subclassing" - correct. Reassigning a multi-catch parameter: "may not be assigned" - correct (implicitly final).
- custom exception without super(msg): getMessage() returns null - correct.
- start() twice, on a dead or a live thread: IllegalThreadStateException - correct.
- wait()/notify() outside synchronized: IllegalMonitorStateException - correct.
- new thread inherits creator's priority (main set to 7, child gets 7) - correct.
- finally runs before return; System.exit skips finally - correct.
- Thread.State mapping: lock wait = BLOCKED; wait() and join() untimed = WAITING; sleep(ms) and wait(ms) = TIMED_WAITING - all correct as in the 3.8 table.
- NegativeArraySizeException is unchecked (runs with no throws clause) - correct.
- Start/run, join, and getState programs: determinism reasoned, fine.
- ProdConsDemo: alternation is forced because "Consumed" is printed inside take() before the lock is released, so the output is fixed - correct.
- Fig 3.4, 3.5, 3.6, 3.14, 3.18, 3.19, 3.20, 3.21, 3.22 traced against their text: arrows, labels and figure captions match, except the LOW label above.
- Every "Draw Fig N" in the long frames resolves to the right figure except 3.47, 3.49 and 3.50 (MED above).
- Syllabus coverage against ENDSEM-JD 3.1 to 3.12: all sub-topics present; the 10 frames each cover a 15-mark question and point to programs that exist in the file.

Counts: HIGH 1, MED 3, LOW 5.
