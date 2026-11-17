class Plain {
    int count = 0;
    void increment() { count++; }
}

class PlainThread extends Thread {
    Plain p;
    PlainThread(Plain p) { this.p = p; }
    public void run() {
        for (int i = 0; i < 1000; i++) p.increment();
    }
}

public class RaceDemo {
    public static void main(String[] args) throws InterruptedException {
        Plain p = new Plain();
        PlainThread a = new PlainThread(p);
        PlainThread b = new PlainThread(p);
        a.start(); b.start(); a.join(); b.join();
        System.out.println("Final count without sync: " + p.count);
    }
}
