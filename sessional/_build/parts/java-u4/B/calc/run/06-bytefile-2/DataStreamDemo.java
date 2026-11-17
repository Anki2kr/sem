// ready to run: creates data.bin itself, no input
import java.io.*;

public class DataStreamDemo {
    public static void main(String[] args) throws IOException {
        DataOutputStream dout = new DataOutputStream(new FileOutputStream("data.bin"));
        dout.writeInt(101);                    // 4 bytes
        dout.writeDouble(90.5);                // 8 bytes
        dout.writeBoolean(true);               // 1 byte
        dout.writeUTF("Rahul");                // 2-byte length + 5 bytes of text
        dout.close();

        DataInputStream din = new DataInputStream(new FileInputStream("data.bin"));
        int roll = din.readInt();              // same order as written
        double marks = din.readDouble();
        boolean passed = din.readBoolean();
        String name = din.readUTF();
        din.close();
        System.out.println("Roll: " + roll);
        System.out.println("Marks: " + marks);
        System.out.println("Passed: " + passed);
        System.out.println("Name: " + name);
        System.out.println("File size: " + new File("data.bin").length() + " bytes");
    }
}