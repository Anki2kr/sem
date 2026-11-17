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
