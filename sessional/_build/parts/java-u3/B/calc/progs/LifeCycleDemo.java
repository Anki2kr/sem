class SleepyThread extends Thread {
    public void run() {
        try {
            Thread.sleep(500);                   // enters TIMED_WAITING here
        } catch (InterruptedException e) {
            System.out.println("Interrupted");
        }
        System.out.println("Thread finished its work");
    }
}

public class LifeCycleDemo {
    public static void main(String[] args) throws InterruptedException {
        SleepyThread t = new SleepyThread();
        System.out.println("After new: " + t.getState());
        t.start();
        while (t.getState() != Thread.State.TIMED_WAITING) {
            // spin until the thread is asleep
        }
        System.out.println("While asleep: " + t.getState());
        t.join();                                // main waits until t is dead
        System.out.println("After join: " + t.getState());
    }
}
