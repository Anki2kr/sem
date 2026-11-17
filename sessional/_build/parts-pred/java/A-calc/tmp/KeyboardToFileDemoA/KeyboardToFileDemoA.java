// reads two lines from the keyboard (console input is in section 4.4)
import java.io.*;

public class KeyboardToFileDemoA {
    public static void main(String[] args) throws IOException {
        BufferedReader kb = new BufferedReader(new InputStreamReader(System.in));
        System.out.println("Enter name:");
        String name = kb.readLine();
        System.out.println("Enter marks:");
        String marks = kb.readLine();
        BufferedWriter bw = new BufferedWriter(new FileWriter("myfile.txt"));
        bw.write("Name: " + name);
        bw.newLine();
        bw.write("Marks: " + marks);
        bw.newLine();
        bw.close();
        BufferedReader fr = new BufferedReader(new FileReader("myfile.txt"));
        String line;
        while ((line = fr.readLine()) != null) {
            System.out.println(line);
        }
        fr.close();
    }
}