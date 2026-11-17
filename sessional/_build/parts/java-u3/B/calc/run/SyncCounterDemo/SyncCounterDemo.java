class SharedCounter {
    int count = 0;
    synchronized void increment() { count++; }    // one thread at a time
}

class CounterThread extends Thread {
    SharedCounter shared;
    CounterThread(SharedCounter shared) { this.shared = shared; }
    public void run() { for (int i = 0; i < 1000; i++) shared.increment(); }
}

public class SyncCounterDemo {
    public static void main(String[] args) throws InterruptedException {
        SharedCounter c = new SharedCounter();
        CounterThread t1 = new CounterThread(c), t2 = new CounterThread(c);
        t1.start(); t2.start();
        t1.join(); t2.join();
        System.out.println("Final count: " + c.count);
    }
}
