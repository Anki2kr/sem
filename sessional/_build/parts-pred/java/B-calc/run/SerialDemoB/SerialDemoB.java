// ready to run: creates student.dat itself, no input
import java.io.*;

class StudentDataB implements Serializable {
    int rollNo; String name; double marks;
    StudentDataB(int r, String n, double m) { rollNo = r; name = n; marks = m; }
}

public class SerialDemoB {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("student.dat"));
        out.writeObject(new StudentDataB(101, "Rahul", 90.5));   // object 1
        out.writeObject(new StudentDataB(102, "Riya", 78.0));    // object 2
        out.close();

        ObjectInputStream in = new ObjectInputStream(new FileInputStream("student.dat"));
        StudentDataB a = (StudentDataB) in.readObject();           // same order as written
        StudentDataB b = (StudentDataB) in.readObject();
        in.close();
        System.out.println(a.rollNo + " " + a.name + " " + a.marks);
        System.out.println(b.rollNo + " " + b.name + " " + b.marks);
    }
}