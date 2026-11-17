public class PrintfDemo {
    public static void main(String[] args) {
        String name = "Rahul";
        int age = 20;
        double marks = 85.567;
        System.out.print("Hello ");
        System.out.print("Java");
        System.out.println();
        System.out.println("Hello again");
        System.out.printf("Name: %s%nAge: %d%nMarks: %.2f%n", name, age, marks);
        System.out.printf("Char: %c, Bool: %b, Hex of 255: %x%n", 'A', true, 255);
    }
}
