// ready to run: creates the folder mydir and removes it again
import java.io.*;

public class DirListDemo {
    public static void main(String[] args) throws IOException {
        File dir = new File("mydir");
        System.out.println("Made folder: " + dir.mkdir());
        System.out.println("Is directory: " + dir.isDirectory());
        File f = new File(dir, "one.txt");          // path = mydir/one.txt
        f.createNewFile();
        String[] names = dir.list();                // names inside the folder
        System.out.println("Entries: " + names.length);
        for (String n : names) {
            System.out.println("  " + n);
        }
        System.out.println("Delete folder while not empty: " + dir.delete());
        System.out.println("Delete file: " + f.delete());
        System.out.println("Delete folder: " + dir.delete());
    }
}