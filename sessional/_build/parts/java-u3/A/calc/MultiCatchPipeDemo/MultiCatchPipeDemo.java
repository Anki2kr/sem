public class MultiCatchPipeDemo {
    public static void main(String[] args) {
        String[] inputs = {"25", "abc", "7"};
        int[] divisors = {5, 1, 0};
        for (int i = 0; i < inputs.length; i++) {
            try {
                int n = Integer.parseInt(inputs[i]);
                System.out.println(n + " / " + divisors[i] + " = " + (n / divisors[i]));
            } catch (NumberFormatException | ArithmeticException e) {
                System.out.println("Bad step " + i + ": " + e.getMessage());
            }
        }
    }
}
