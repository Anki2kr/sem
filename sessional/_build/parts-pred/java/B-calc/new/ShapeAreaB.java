import java.util.Scanner;
class ShapeB { double area() { return 0; } }
class CircleB extends ShapeB {
    double radius;
    CircleB(double radius) { this.radius = radius; }
    @Override double area() { return 3.14 * radius * radius; }
}
class RectangleB extends ShapeB {
    double length, breadth;
    RectangleB(double l, double b) { length = l; breadth = b; }
    @Override double area() { return length * breadth; }
}
public class ShapeAreaB {
    static double area(double side) { return side * side; }      // overloaded
    static double area(double length, double breadth) { return length * breadth; }
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        double r = in.nextDouble(), l = in.nextDouble(), b = in.nextDouble();
        ShapeB s1 = new CircleB(r);                  // parent reference, child object
        ShapeB s2 = new RectangleB(l, b);
        System.out.println("Circle area: " + s1.area());    // run-time polymorphism
        System.out.println("Rectangle area: " + s2.area());
        System.out.println("Square side 4: " + area(4));    // compile-time polymorphism
        System.out.println("Rectangle 2 x 5: " + area(2, 5));
    }
}
