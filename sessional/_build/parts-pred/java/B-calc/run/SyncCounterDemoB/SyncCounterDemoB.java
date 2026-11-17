class SharedCounterB {
    int count = 0;
    synchronized void increment() { count++; }    // one thread at a time
}

class CounterThreadB extends Thread {
    SharedCounterB shared;
    CounterThreadB(SharedCounterB shared) { this.shared = shared; }
    public void run() { for (int i = 0; i < 1000; i++) shared.increment(); }
}

public class SyncCounterDemoB {
    public static void main(String[] args) throws InterruptedException {
        SharedCounterB c = new SharedCounterB();
        CounterThreadB t1 = new CounterThreadB(c), t2 = new CounterThreadB(c);
        t1.start(); t2.start();
        t1.join(); t2.join();
        System.out.println("Final count: " + c.count);
    }
}