public class RethrowDemo {
    static void level2(int n) {
        try {
            int r = 100 / n;
            System.out.println("100 / " + n + " = " + r);
        } catch (ArithmeticException e) {
            System.out.println("level2 logs: " + e.getMessage());
            throw e;
        }
    }

    public static void main(String[] args) {
        try {
            level2(4);
            level2(0);
        } catch (ArithmeticException e) {
            System.out.println("main handles: " + e.getMessage());
        }
    }
}
