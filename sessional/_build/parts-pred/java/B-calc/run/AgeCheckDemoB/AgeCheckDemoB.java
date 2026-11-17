class InvalidAgeExceptionB extends Exception {
    InvalidAgeExceptionB(String msg) {
        super(msg);                        // stores the message
    }
}

public class AgeCheckDemoB {
    static void checkAge(int age) throws InvalidAgeExceptionB {
        if (age < 18) {
            throw new InvalidAgeExceptionB("Age " + age + " is below 18");
        }
        System.out.println("Age " + age + " accepted");
    }

    public static void main(String[] args) {
        try {
            checkAge(20);
            checkAge(15);
        } catch (InvalidAgeExceptionB e) {
            System.out.println("Caught: " + e.getMessage());
        }
    }
}