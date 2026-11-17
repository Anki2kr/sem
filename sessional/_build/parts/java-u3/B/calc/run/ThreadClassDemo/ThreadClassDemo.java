class CountThread extends Thread {
    String label;

    CountThread(String label) {
        this.label = label;
    }

    public void run() {                          // code that the new thread runs
        for (int i = 1; i <= 3; i++) {
            System.out.println(label + " count " + i);
        }
    }
}

public class ThreadClassDemo {
    public static void main(String[] args) throws InterruptedException {
        CountThread first = new CountThread("First");
        CountThread second = new CountThread("Second");
        first.start();                           // starts a new thread
        first.join();                            // main waits for first to finish
        second.start();
        second.join();
        System.out.println("Both threads finished");
    }
}
