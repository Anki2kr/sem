class VisitorB {
    static int count;            // ONE shared copy for all objects
    String name;                 // separate copy in each object

    static {                     // static block: runs once, when class loads
        count = 0;
        System.out.println("static block ran");
    }
    VisitorB(String n) {
        name = n;
        count++;                 // every new object updates the shared copy
    }
    static void report() {       // static method: called without an object
        System.out.println("Visitors so far = " + count);
    }
}

public class CounterDemoB {
    public static void main(String[] args) {
        new VisitorB("Aman");
        new VisitorB("Riya");
        new VisitorB("Kabir");
        VisitorB.report();
    }
}