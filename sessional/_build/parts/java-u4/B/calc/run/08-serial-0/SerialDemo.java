// ready to run: creates student.dat itself, no input
import java.io.*;

class StudentData implements Serializable {
    int rollNo; String name; double marks;
    StudentData(int r, String n, double m) { rollNo = r; name = n; marks = m; }
}

public class SerialDemo {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("student.dat"));
        out.writeObject(new StudentData(101, "Rahul", 90.5));   // object 1
        out.writeObject(new StudentData(102, "Riya", 78.0));    // object 2
        out.close();

        ObjectInputStream in = new ObjectInputStream(new FileInputStream("student.dat"));
        StudentData a = (StudentData) in.readObject();           // same order as written
        StudentData b = (StudentData) in.readObject();
        in.close();
        System.out.println(a.rollNo + " " + a.name + " " + a.marks);
        System.out.println(b.rollNo + " " + b.name + " " + b.marks);
    }
}