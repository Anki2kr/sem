// ready to run: creates data.txt itself, no input
import java.io.*;

public class BufferedFileDemo {
    public static void main(String[] args) throws IOException {
        BufferedWriter bw = new BufferedWriter(new FileWriter("data.txt"));
        bw.write("Java I/O");
        bw.newLine();                         // platform line separator
        bw.write("Buffered Writer Example");
        bw.newLine();
        bw.close();                           // flushes the buffer to the file

        BufferedReader br = new BufferedReader(new FileReader("data.txt"));
        String line;
        int count = 0;
        while ((line = br.readLine()) != null) {   // null = end of file
            count++;
            System.out.println(count + ": " + line);
        }
        br.close();
    }
}