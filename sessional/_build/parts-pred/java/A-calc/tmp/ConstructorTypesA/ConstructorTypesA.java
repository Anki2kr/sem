class PointA {
    int x, y;
    PointA() { x = 0; y = 0; }    // no-arg constructor
    PointA(int a, int b) {        // parameterized constructor (overloaded)
        x = a; y = b;
    }
    PointA(PointA p) {             // copy constructor (we write it ourselves)
        x = p.x; y = p.y;
    }
    void show(String label) {
        System.out.println(label + " = (" + x + ", " + y + ")");
    }
}

class EmptyA { int n; }           // no constructor: compiler adds default one

public class ConstructorTypesA {
    public static void main(String[] args) {
        PointA p1 = new PointA();         p1.show("p1");
        PointA p2 = new PointA(3, 4);     p2.show("p2");
        PointA p3 = new PointA(p2);       p3.show("p3 (copy of p2)");
        System.out.println("Empty n = " + new EmptyA().n);
    }
}