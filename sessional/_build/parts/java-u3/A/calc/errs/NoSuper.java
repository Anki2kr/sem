class BadAgeException extends Exception {
    BadAgeException(String msg) {
        // super(msg) forgotten on purpose
    }
}

public class NoSuper {
    public static void main(String[] args) {
        BadAgeException e = new BadAgeException("too young");
        System.out.println("getMessage() = " + e.getMessage());
    }
}
