// ready to run: creates sample.txt itself, no input
import java.io.*;

public class LineWordCharCountA {
    public static void main(String[] args) throws IOException {
        BufferedWriter bw = new BufferedWriter(new FileWriter("sample.txt"));
        bw.write("Java is object oriented\n");
        bw.write("Files store data\n");
        bw.write("Readers read lines\n");
        bw.close();
        BufferedReader br = new BufferedReader(new FileReader("sample.txt"));
        String line;
        int lines = 0, words = 0, chars = 0;
        while ((line = br.readLine()) != null) {
            lines++;
            chars += line.length() + 1;             // +1 for the \n that readLine removed
            String t = line.trim();
            if (!t.isEmpty()) words += t.split("\\s+").length;   // words = pieces between spaces
        }
        br.close();
        System.out.println("Lines: " + lines);
        System.out.println("Words: " + words);
        System.out.println("Characters: " + chars);
    }
}