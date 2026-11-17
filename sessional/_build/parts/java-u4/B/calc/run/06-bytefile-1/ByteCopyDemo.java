// ready to run: creates source.txt itself, then copies it
import java.io.*;

public class ByteCopyDemo {
    public static void main(String[] args) throws IOException {
        FileOutputStream out = new FileOutputStream("source.txt");
        out.write("Byte streams copy any file.".getBytes());
        out.close();

        FileInputStream in = new FileInputStream("source.txt");
        FileOutputStream copy = new FileOutputStream("copy.txt");
        byte[] buffer = new byte[1024];
        int n;
        int total = 0;
        while ((n = in.read(buffer)) != -1) {  // n = bytes actually read
            copy.write(buffer, 0, n);          // write only those n bytes
            total += n;
        }
        in.close();
        copy.close();
        System.out.println("Bytes copied: " + total);
        System.out.println("Copy size: " + new File("copy.txt").length() + " bytes");
    }
}