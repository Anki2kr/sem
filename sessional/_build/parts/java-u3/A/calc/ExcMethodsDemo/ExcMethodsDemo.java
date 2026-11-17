public class ExcMethodsDemo {
    public static void main(String[] args) {
        try {
            int x = 10 / 0;
        } catch (ArithmeticException e) {
            System.out.println("getMessage() : " + e.getMessage());
            System.out.println("toString()   : " + e.toString());
        }
        try {
            int[] marks = new int[3];
            marks[5] = 90;
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("getMessage() : " + e.getMessage());
            System.out.println("toString()   : " + e);
        }
        try {
            int y = 7 / 0;
        } catch (ArithmeticException e) {
            e.printStackTrace();
        }
    }
}
