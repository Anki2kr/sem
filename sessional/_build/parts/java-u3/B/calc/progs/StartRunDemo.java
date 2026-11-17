class ShowName extends Thread {
    ShowName() {
        super("Worker-A");                       // name given to the Thread
    }

    public void run() {
        System.out.println("run() executed by " + Thread.currentThread().getName());
    }
}

public class StartRunDemo {
    public static void main(String[] args) throws InterruptedException {
        ShowName t = new ShowName();
        t.run();                                 // ordinary method call: runs in main
        t.start();                               // new thread: run() runs in Worker-A
        t.join();
        System.out.println("End of main");
    }
}
