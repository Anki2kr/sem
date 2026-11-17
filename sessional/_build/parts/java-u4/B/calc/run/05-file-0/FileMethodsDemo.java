// ready to run: needs no input and creates notes.txt itself
import java.io.*;

public class FileMethodsDemo {
    public static void main(String[] args) throws IOException {
        File f = new File("notes.txt");           // only the object, no file yet
        System.out.println("Exists before: " + f.exists());
        System.out.println("Created: " + f.createNewFile());
        System.out.println("Created again: " + f.createNewFile());
        System.out.println("Name: " + f.getName());
        System.out.println("Is file: " + f.isFile());
        System.out.println("Is directory: " + f.isDirectory());
        System.out.println("Length: " + f.length() + " bytes");
        System.out.println("Can read: " + f.canRead());
        System.out.println("Can write: " + f.canWrite());
        System.out.println("Deleted: " + f.delete());
        System.out.println("Exists after: " + f.exists());
    }
}