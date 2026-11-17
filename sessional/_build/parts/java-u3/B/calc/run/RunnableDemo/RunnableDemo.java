class PrintTask implements Runnable {
    public void run() {
        System.out.println("Task runs in " + Thread.currentThread().getName());
    }
}

public class RunnableDemo {
    public static void main(String[] args) throws InterruptedException {
        PrintTask task = new PrintTask();
        Thread worker = new Thread(task, "Worker-1");   // Thread wraps the Runnable
        worker.start();
        worker.join();
        System.out.println("Main is " + Thread.currentThread().getName());
    }
}
