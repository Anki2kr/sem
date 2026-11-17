class InsufficientBalanceException extends Exception {
    InsufficientBalanceException(String msg) {
        super(msg);
    }
}

public class BankDemo {
    static int balance = 5000;

    static void withdraw(int amount) throws InsufficientBalanceException {
        if (amount > balance) {
            throw new InsufficientBalanceException("Requested " + amount + ", balance " + balance);
        }
        balance = balance - amount;
        System.out.println("Withdrawn " + amount + ", balance now " + balance);
    }

    public static void main(String[] args) {
        try {
            withdraw(2000);
            withdraw(4000);
        } catch (InsufficientBalanceException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
