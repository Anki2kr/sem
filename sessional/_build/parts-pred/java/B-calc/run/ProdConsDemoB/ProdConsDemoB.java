class SingleSlotB {
    int item; boolean full = false;              // full: true while an item waits
    synchronized void put(int v) throws InterruptedException {
        while (full) wait();                     // slot busy: wait for consumer
        item = v; full = true;
        System.out.println("Produced " + v);
        notify();                                // wake the consumer
    }
    synchronized void take() throws InterruptedException {
        while (!full) wait();                    // slot empty: wait for producer
        full = false;
        System.out.println("Consumed " + item);
        notify();                                // wake the producer
    }
}
class ProducerThreadB extends Thread {
    SingleSlotB slot;
    ProducerThreadB(SingleSlotB slot) { this.slot = slot; }
    public void run() {
        try {
            for (int i = 1; i <= 5; i++) slot.put(i);
        } catch (InterruptedException e) { System.out.println("Producer interrupted"); }
    }
}
public class ProdConsDemoB {
    public static void main(String[] args) throws InterruptedException {
        SingleSlotB slot = new SingleSlotB();
        ProducerThreadB p = new ProducerThreadB(slot);
        p.start();
        for (int i = 1; i <= 5; i++) slot.take();    // main thread is the consumer
        p.join();
        System.out.println("All 5 items done");
    }
}