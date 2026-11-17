public class MultiCatchDemo {
    public static void main(String[] args) {
        int[] marks = {40, 0, 25};
        for (int i = 0; i < 4; i++) {
            try {
                System.out.println("100 / marks[" + i + "] = " + (100 / marks[i]));
            } catch (ArithmeticException e) {
                System.out.println("Division by zero at index " + i);
            } catch (ArrayIndexOutOfBoundsException e) {
                System.out.println("No element at index " + i);
            } catch (Exception e) {
                System.out.println("Some other error");
            }
        }
    }
}
