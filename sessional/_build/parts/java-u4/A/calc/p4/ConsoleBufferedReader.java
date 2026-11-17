import java.io.*;

public class ConsoleBufferedReader {
    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        System.out.println("Enter your name:");
        String name = br.readLine();                 // whole line as String
        System.out.println("Enter your age:");
        int age = Integer.parseInt(br.readLine());   // String -> int
        System.out.println("Welcome " + name + ", next year you will be " + (age + 1));
    }
}
