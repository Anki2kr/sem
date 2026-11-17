class ParentB {
    int value = 100;
}

class ChildB extends ParentB {
    static int count = 7;        // static (class) variable
    int value = 20;              // hides Parent's value

    void show(int value) {       // parameter shadows the field
        System.out.println("local value  = " + value);
        System.out.println("this.value   = " + this.value);
        System.out.println("super.value  = " + super.value);
        System.out.println("Child.count  = " + ChildB.count);
    }
}

public class ScopeDemoB {
    public static void main(String[] args) {
        ChildB c = new ChildB();
        c.show(3);
    }
}