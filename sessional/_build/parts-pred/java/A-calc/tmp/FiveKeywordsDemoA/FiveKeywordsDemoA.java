public class FiveKeywordsDemoA {
    static void withdraw(int amount) throws Exception {   // throws: declares it
        if (amount > 1000) {
            throw new Exception("Limit exceeded");   // throw: raises it
        }
        System.out.println("Withdrawn " + amount);
    }

    public static void main(String[] args) {
        try {                                  // try: guarded code
            withdraw(500);
            withdraw(5000);
            System.out.println("not printed");
        } catch (Exception e) {                 // catch: handles the exception
            System.out.println("Caught: " + e.getMessage());
        } finally {                            // finally: always runs
            System.out.println("Finally runs");
        }
    }
}