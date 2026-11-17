public class FiveKeywordsDemo {
    static void withdraw(int amount) throws Exception {
        if (amount > 1000) {
            throw new Exception("Limit exceeded");
        }
        System.out.println("Withdrawn " + amount);
    }

    public static void main(String[] args) {
        try {
            withdraw(500);
            withdraw(5000);
            System.out.println("not printed");
        } catch (Exception e) {
            System.out.println("Caught: " + e.getMessage());
        } finally {
            System.out.println("Finally runs");
        }
    }
}
