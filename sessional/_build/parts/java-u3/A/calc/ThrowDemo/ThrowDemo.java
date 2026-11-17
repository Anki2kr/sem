public class ThrowDemo {
    static void checkAge(int age) {
        if (age < 0) {
            throw new IllegalArgumentException("Age cannot be negative: " + age);
        }
        System.out.println("Age " + age + " is valid");
    }

    public static void main(String[] args) {
        checkAge(21);
        try {
            checkAge(-4);
        } catch (IllegalArgumentException e) {
            System.out.println("Caught: " + e.getMessage());
        }
    }
}
