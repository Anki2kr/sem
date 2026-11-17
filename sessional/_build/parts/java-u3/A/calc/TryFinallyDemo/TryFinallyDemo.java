public class TryFinallyDemo {
    static void divide(int a, int b) {
        try {
            System.out.println("Result = " + (a / b));
        } catch (ArithmeticException e) {
            System.out.println("Error: " + e.getMessage());
        } finally {
            System.out.println("finally block for " + a + " / " + b);
        }
    }

    public static void main(String[] args) {
        divide(12, 4);
        divide(12, 0);
    }
}
