class Tally {
    int total = 0;
}

class TallyThread extends Thread {
    Tally tally;
    TallyThread(Tally tally) { this.tally = tally; }
    public void run() {
        for (int i = 0; i < 1000; i++) {
            synchronized (tally) { tally.total++; }    // lock the Tally object
        }
    }
}

public class SyncBlockDemo {
    public static void main(String[] args) throws InterruptedException {
        Tally t = new Tally();
        TallyThread a = new TallyThread(t), b = new TallyThread(t);
        a.start(); b.start();
        a.join(); b.join();
        System.out.println("Total: " + t.total);
    }
}
