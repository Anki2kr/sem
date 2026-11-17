public class OddEvenA {
    static int counter = 1;                 // next number to print
    static final int LIMIT = 10;
    static final Object lock = new Object();

    static class PrinterA extends Thread {
        int parity;                         // 1 = odd, 0 = even
        PrinterA(String name, int parity) { super(name); this.parity = parity; }
        public void run() {
            synchronized (lock) {
                while (counter <= LIMIT) {
                    if (counter % 2 == parity) {
                        System.out.println(getName() + ": " + counter++);
                        lock.notifyAll();
                    } else {
                        try { lock.wait(); } catch (InterruptedException e) { return; }
                    }
                }
                lock.notifyAll();
            }
        }
    }
    public static void main(String[] args) throws InterruptedException {
        PrinterA odd = new PrinterA("Odd", 1);
        PrinterA even = new PrinterA("Even", 0);
        odd.start(); even.start();
        odd.join(); even.join();
        System.out.println("Both threads finished");
    }
}
