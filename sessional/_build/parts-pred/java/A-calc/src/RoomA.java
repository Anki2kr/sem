public class RoomA {
    double length;
    double breadth;

    RoomA() {                              // no arguments: 10 x 10 room
        length = 10;
        breadth = 10;
    }
    RoomA(double side) {                   // one argument: square room
        length = side;
        breadth = side;
    }
    RoomA(double length, double breadth) { // two arguments: rectangle
        this.length = length;
        this.breadth = breadth;
    }
    double area() {
        return length * breadth;
    }
    public static void main(String[] args) {
        RoomA r1 = new RoomA();
        RoomA r2 = new RoomA(5);
        RoomA r3 = new RoomA(4, 6.5);
        System.out.println("Room 1 area = " + r1.area());
        System.out.println("Room 2 area = " + r2.area());
        System.out.println("Room 3 area = " + r3.area());
    }
}
