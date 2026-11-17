class PriorityWork implements Runnable {
    public void run() {
        // nothing to do: only the priority is shown
    }
}

public class PriorityDemo {
    public static void main(String[] args) {
        System.out.println("main priority: " + Thread.currentThread().getPriority());
        Thread high = new Thread(new PriorityWork(), "High");
        Thread low = new Thread(new PriorityWork(), "Low");
        high.setPriority(Thread.MAX_PRIORITY);   // 10
        low.setPriority(Thread.MIN_PRIORITY);    // 1
        System.out.println(high.getName() + " priority: " + high.getPriority());
        System.out.println(low.getName() + " priority: " + low.getPriority());
        try {
            high.setPriority(11);                // outside the range 1 to 10
        } catch (IllegalArgumentException e) {
            System.out.println("11 is not allowed");
        }
        System.out.println("High still has " + high.getPriority());
    }
}
