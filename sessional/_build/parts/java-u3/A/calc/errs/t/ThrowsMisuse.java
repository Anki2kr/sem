public class ThrowsMisuse {
    static void f() {
        throws new Exception("x");
    }
    public static void main(String[] args) { }
}
