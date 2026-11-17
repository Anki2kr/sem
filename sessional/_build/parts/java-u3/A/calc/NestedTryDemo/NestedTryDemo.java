public class NestedTryDemo {
    public static void main(String[] args) {
        int[] data = {10, 20};
        try {
            try {
                System.out.println("Inner: " + (data[0] / 0));
            } catch (ArithmeticException e) {
                System.out.println("Inner catch: " + e.getMessage());
            }
            System.out.println("Inner: " + data[5]);
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Outer catch: " + e.getMessage());
        }
        System.out.println("After both try blocks");
    }
}
