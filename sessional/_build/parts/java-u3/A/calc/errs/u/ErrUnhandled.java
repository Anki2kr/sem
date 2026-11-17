import java.io.IOException;

public class ErrUnhandled {
    static void readFile() throws IOException {
        throw new IOException("x");
    }

    public static void main(String[] args) {
        readFile();
    }
}
