// ready to run: creates bytes.txt itself, no input
import java.io.*;

public class ByteWriteReadDemo {
    public static void main(String[] args) throws IOException {
        FileOutputStream fout = new FileOutputStream("bytes.txt");
        fout.write("Hi".getBytes());          // 2 bytes: 72 and 105
        fout.write(65);                       // 1 byte: 65 is 'A'
        fout.close();

        FileInputStream fin = new FileInputStream("bytes.txt");
        int ch;
        while ((ch = fin.read()) != -1) {     // -1 means end of file
            System.out.println((char) ch + " = " + ch);
        }
        fin.close();
    }
}