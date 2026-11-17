# End-sem review: frag\java-u4.html (key java, N 4: I/O streams, console, files, serialization)

Checked: `frag\java-u4.html` (all 1194 lines), 10 topic sections: u4-iobasics, u4-streams, u4-predef, u4-console, u4-file, u4-bytefile, u4-charfile, u4-serial, u4-short (28 Q), u4-long (12 frames).
Class notes read: `classnotes\java-u4\u4-java-input-outputpdf\text.txt` (all) and PNGs p49-p50.
Not checked: past-paper PNGs (pyq-java-2024, pyq-may-2023, bca-g-25) listed in ENDSEM-JD scope; programs (per brief, already compiled and run).

Counts: HIGH 1 | MED 4 | LOW 17

## Tests run (scratch only, `_build\tmp\review\java-u4\`)

- t1\HierCheck.java: getSuperclass() of all 36 classes in Figs 4.5-4.8, plus method presence (read, skip, available, ready, append, flush, write(String)) per table 4.2, plus getExceptionTypes() for every API the text says throws or does not throw. All match the file except as listed below.
- t2\Checks2.java, Checks3.java: printf %d with double gives "d != java.lang.Double" (matches). %.2f 85.567 gives 85.57 (matches). System.console() is null when redirected, JDK 21.0.13 only (matches). BufferedWriter.newLine() writes \r\n on Windows (length 6 for two lines, matches). readLine strips terminator, null at EOF (matches). FileOutputStream.write(0x141) writes low 8 bits (matches). File.length() 0 and list() null for plain/missing file (matches). FileInputStream.read() returns 255 for byte 0xFF (matches). FileOutputStream.flush() is OutputStream's no-op.
- t3\SerWrite.java, t3c\SerReadSame.java, t3b\SerRead.java: constructor runs at write, NOT at read (matches). Non-serializable field gives NotSerializableException (matches). serialVersionUID 1L vs 2L gives InvalidClassException (matches).

Hierarchy result: all 36 superclass links in Figs 4.5-4.8 correct (FileReader under InputStreamReader, FileWriter under OutputStreamWriter, PrintStream under FilterOutputStream, Buffered/Data siblings under Filter*). Only the draw instruction in Fig 4.5 is wrong (see MED).

## HIGH

u4-charfile | HIGH | "and each one converts characters to bytes and back using a character encoding" | Wrong attribution. Reader and Writer are abstract and do no encoding. The bridge classes InputStreamReader and OutputStreamWriter do (verified: FileReader extends InputStreamReader, FileWriter extends OutputStreamWriter). A student copying this loses the point. | "Reader and Writer are abstract base classes. The bridge classes InputStreamReader and OutputStreamWriter convert between bytes and characters using a character encoding; FileReader and FileWriter inherit this from them."

## MED

u4-streams | MED | "Under FilterInputStream (the third child) draw two boxes." | Wrong. FilterInputStream is the second child in Fig 4.5 (FileInputStream, FilterInputStream, ByteArrayInputStream, ...). Reflection confirms the Filter/Buffered/Data tree. | "...(the second child)..."

u4-bytefile | MED | "Reading loop: when the answer is no, print the byte and go back to read(); when it is yes, close" | Caption describes a print step and a loop back to read(), but Fig 4.16's chain has no print box and no loop arrow (Start, Open, read, -1 test, close, Stop). | Add a "print the byte" box with a loop-back arrow to read(), or drop the print/loop clause from the caption.

u4-long (Q9) | MED | "Fig 4.19 and 4.47" | Dangling figure reference. Figures in this file stop at Fig 4.26. The frame's own point 6 names Fig 4.19 and 4.20 (overwrite/append). | "Fig 4.19 and 4.20"

u4-long (Q6) | MED | "Q6. Write a program to read data from the keyboard and write it to a file myfile.txt." | The frame has no program point. It never names KeyboardToFileDemo (4.7, Program 4), its input or its output, so a 15-mark "write a program" answer has no program to reproduce. | Add a point: "Program: KeyboardToFileDemo (section 4.7, Program 4). Input Amit, then 88. Output: Enter name:, Enter marks:, Name: Amit, Marks: 88."

## LOW

u4-iobasics | LOW | "Draw it: an oval Start, six boxes in a column, an oval End at the bottom." | Fig 4.2 has five boxes (Source provides, Java creates, Data travels, Program reads/writes, close()). | "five boxes"

u4-bytefile | LOW | "vertical flowchart, oval Start at the top, four boxes, oval Stop at the bottom" | Fig 4.15 has three boxes (Open, write, close). | "three boxes"

u4-charfile | LOW | "shade the stream box and draw a branch from it into two boxes, Read and Write, that join again above Close." | Fig 4.23 has one box, "Read data, or write data". No branch is drawn. | Draw the branch, or change the draw note to match the figure.

u4-long (Q10) | LOW | "(b) = points 6-10 (Fig 4.22, output, working, common mistake, conclusion)." | No "conclusion" point exists (points run 1-9 plus the split note). | Remove "conclusion".

u4-bytefile | LOW | "flush() pushes any buffered bytes out before closing" | Misleading for file byte streams. FileOutputStream has no buffer and inherits OutputStream's no-op flush() (verified). flush() matters for BufferedOutputStream and BufferedWriter. | "flush() sends buffered output out now; FileOutputStream has no buffer, so for it flush() does nothing. Use it with BufferedOutputStream or BufferedWriter."

u4-streams | LOW | "Each concrete class you use extends one of these." | Not literal. Subclasses are direct or indirect (PrintStream goes via FilterOutputStream). Scanner, File and Console are not stream classes at all. | "Each stream class you use is a direct or indirect subclass of one of these."

u4-long (Q1) | LOW | "FilterInputStream and FilterOutputStream sit between the base class and BufferedInputStream, DataInputStream and PrintStream." | PrintStream is under FilterOutputStream only, not FilterInputStream. Sentence reads as if both filters cover all three. | "FilterInputStream holds BufferedInputStream and DataInputStream; FilterOutputStream holds BufferedOutputStream, DataOutputStream and PrintStream."

u4-streams | LOW | "JAVA I/O STREAMS" | All-caps diagram label. House style bans all-caps labels. | "Java I/O streams"

u4-console | LOW | "Scanner | java.util | tokens and lines | none" | True for Scanner(System.in) only. Scanner(File) throws FileNotFoundException (verified). Section 4.7 uses Scanner(File) inside a throws IOException method without saying so. | Add to the row: "none for Scanner(System.in); FileNotFoundException for Scanner(File)".

u4-console | LOW | "For example, it is null when input and output are redirected (as in the output below)" | Verified only on JDK 21.0.13 (null when redirected). I did not test JDK 22 or later, and I am not certain of their behaviour here. Verify before the exam, or qualify with "in JDK 21". | Qualify: "in JDK 21 (tested), it is null when input and output are redirected."

u4-console | LOW | "Console is not available (not a terminal)" (ConsoleFallbackDemo output) | The program run only shows the fallback branch. readLine, readPassword and printf are never executed, though the text describes them. Consistent with the checker contract (System.console() is null in the checker), so acceptable. | Optional: one sentence saying the live branch was not run by the checker.

u4-streams | LOW | Missing from file: PushbackReader | Listed under "Other important classes" in class notes section 4.3. Not in Fig 4.7 or the text. Verified: PushbackReader extends FilterReader, which extends Reader, so it cannot sit directly under Reader. | Add it under a FilterReader node, or add one line in the list.

u4-streams | LOW | Missing from file: BufferedInputStream / BufferedOutputStream declaration lines | Class notes 5.3-5.4 give the wrapping syntax (new BufferedInputStream(new FileInputStream(...))). File lists both classes with one line each and no syntax. | Add the two wrapping declarations.

u4-file | LOW | Missing from file: java.nio.file.Files | Class notes list "Files" under reading and writing files (sections 9 and 10). Notes section 1.4 says the unit focuses on java.io, so omission looks deliberate. | Confirm the omission is intended.

u4 (source gap) | LOW | Class notes TOC sections 14-20 (transient/static, Exception Handling in Java I/O, complete programs, differences, advantages, important exam questions, quick revision) | Body absent. text.txt ends at 13.5 on page 50, and p49-p50 PNGs confirm the PDF ends there. Not checkable. File covers transient/static (4.8) but has no consolidated section on I/O exceptions (FileNotFoundException, IOException, EOFException, NotSerializableException, InvalidClassException, ClassNotFoundException, IllegalFormatConversionException appear only inline). | Obtain the rest of the notes and check sections 14-20 against the file.

u4-file | LOW | "// path = mydir/one.txt" (DirListDemo comment) | On Windows the path prints as mydir\one.txt. Comment only, output unaffected. | "// path = mydir + separator + one.txt"

All draw lines | LOW | "✍ Draw it:" (26 lines) | U+270D glyph on each draw note. Not an emoji by default presentation, but check against the house "no emoji" rule. | Decide per house rule; no change if the convention applies to every fragment.

## Checked and OK

- All 36 hierarchy links in Figs 4.5-4.8; Fig 4.9 (System.in/out/err types); Fig 4.12 (format anatomy); Fig 4.13-4.14 (File methods grouping); Fig 4.18; Fig 4.19-4.22; Fig 4.24-4.26.
- Method tables 4.2 (read, skip, available, ready, append, flush, write variants, close): all match reflection.
- Exception claims: System.in.read, BufferedReader.readLine, Reader.read, FileWriter, FileReader, FileInputStream, PrintWriter(String), File.createNewFile, ObjectInputStream.readObject, ObjectOutputStream.writeObject: all match. Scanner(System.in), Console methods, PrintWriter.println, File.delete: no checked exception (matches).
- printf: %d with double gives IllegalFormatConversionException (d != java.lang.Double); %f default 6 digits; %x 255 is ff; %b; %c; %n.
- print/println/printf claims; File delete on non-empty folder returns false; createNewFile false when present; length 0 for missing; list null for plain file.
- Byte-stream read() returns 0-255 and -1 at EOF; write(int) keeps only low 8 bits.
- Serialization: marker interface with 0 methods; transient gets default; static not saved; serialVersionUID mismatch gives InvalidClassException; constructor does not run on read; NotSerializableException for a non-serializable field.
- Q1-Q12 frame arithmetic: 23+16+18+3 = 60; words 4+3+3 = 10; 4+8+1+7 = 20; "Byte streams copy any file." = 27; 85.567 with %.2f = 85.57.
- Class-notes items present in file: all 28 short answers' topics; byte/char tables; predefined streams; Scanner and Console methods; printf table; File methods table (all 12 in notes 9.1); FileOutputStream/FileWriter append; BufferedWriter/BufferedReader; PrintWriter; serialization program and deserialization program.
- Data-stdin inputs match the stated "Input typed" lines.
