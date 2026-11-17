public class DataTypeDemoB {
    public static void main(String[] args) {
        byte b = 100;
        int i = b;            // Implicit widening: byte -> int
        double d = 10.5;
        int x = (int) d;      // Explicit narrowing: double -> int
        char c = 'A';
        boolean flag = true;
        System.out.println("b=" + b + ", i=" + i + ", x=" + x + ", c=" + c + ", flag=" + flag);
    }
}