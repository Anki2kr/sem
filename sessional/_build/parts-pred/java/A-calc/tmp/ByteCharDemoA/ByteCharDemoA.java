import java.io.*;

public class ByteCharDemoA {
    public static void main(String[] args) throws IOException {
        // Byte stream: reads 8-bit bytes
        ByteArrayInputStream bin = new ByteArrayInputStream("Java".getBytes());
        int b;
        System.out.print("Bytes: ");
        while ((b = bin.read()) != -1) {
            System.out.print(b + " ");
        }
        System.out.println();
        // Character stream: reads 16-bit chars
        StringReader sr = new StringReader("Hi");
        int c;
        System.out.print("Chars: ");
        while ((c = sr.read()) != -1) {
            System.out.print((char) c + " ");
        }
        System.out.println();
    }
}