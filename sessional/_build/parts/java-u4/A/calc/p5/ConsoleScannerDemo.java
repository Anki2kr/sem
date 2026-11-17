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
