import java.io.IOException;

public class ErrCheck {
    static void readFile() throws IOException {
        throw new IOException("x");
    }

    static void order() {
        try {
            int a = 1 / 0;
        } catch (Exception e) {
            System.out.println("general");
        } catch (ArithmeticException e) {
            System.out.println("arith");
        }
    }

    static void multi() {
        try {
            int a = 1 / 0;
        } catch (ArithmeticException | RuntimeException e) {
            System.out.println("multi");
        }
    }

    static void unhandled() {
        readFile();
    }

    public static void main(String[] args) {
        System.out.println("ok");
    }
}
