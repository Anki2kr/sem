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
        while ((ch = fr.read()) != -1) {                     // one character per call
            System.out.print((char) ch);
        }
        fr.close();
    }
}