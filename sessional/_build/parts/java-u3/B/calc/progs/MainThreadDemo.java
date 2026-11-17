public class MainThreadDemo {
    public static void main(String[] args) {
        Thread t = Thread.currentThread();       // the thread that runs main
        System.out.println("Name: " + t.getName());
        System.out.println("Priority: " + t.getPriority());
        System.out.println("Alive: " + t.isAlive());
        t.setName("Boss");                       // a thread can be renamed
        System.out.println("Renamed to: " + Thread.currentThread().getName());
    }
}
