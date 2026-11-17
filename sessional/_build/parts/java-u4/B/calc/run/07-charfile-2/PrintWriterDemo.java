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