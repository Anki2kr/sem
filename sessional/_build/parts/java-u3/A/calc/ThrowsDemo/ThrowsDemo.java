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
