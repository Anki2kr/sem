class PersonA {
    String name;
    PersonA(String n) {
        name = n;
        System.out.println("PersonA constructor: " + name);
    }
}
class StudentA extends PersonA {
    int roll;
    StudentA(String n, int r) {
        super(n);                       // parent constructor first
        roll = r;
        System.out.println("StudentA constructor: roll " + roll);
    }
}
class GraduateA extends StudentA {
    String degree;
    GraduateA(String n, int r, String d) {
        super(n, r);                    // StudentA constructor
        degree = d;
        System.out.println("GraduateA constructor: " + degree);
    }
    void show() { System.out.println(name + " | " + roll + " | " + degree); }
}
public class MultilevelA {
    public static void main(String[] args) {
        GraduateA g = new GraduateA("Riya", 12, "BCA");
        g.show();
    }
}
