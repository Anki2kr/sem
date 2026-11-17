import java.io.*;

public class ConsoleReadByte {
    public static void main(String[] args) throws IOException {
        System.out.println("Enter a character:");
        int ch = System.in.read();          // reads ONE byte, returns int
        System.out.println("Character: " + (char) ch);
    }
}
