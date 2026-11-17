interface Camera {
    void click();                        // public abstract by default
}

interface MusicPlayer {
    void play();
    default void volume() {              // Java 8 default method (has a body)
        System.out.println("Volume set to 50");
    }
}

class SmartphoneA implements Camera, MusicPlayer {   // multiple inheritance
    public void click() { System.out.println("Photo clicked"); }
    public void play()  { System.out.println("Song playing"); }
}

public class InterfaceDemoA {
    public static void main(String[] args) {
        SmartphoneA s = new SmartphoneA();
        s.click();
        s.play();
        s.volume();
        Camera c = s;  c.click();        // interface-type reference
    }
}