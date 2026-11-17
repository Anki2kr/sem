// ready to run: creates acc.dat itself, no input
import java.io.*;

class BankAccountB implements Serializable {
    private static final long serialVersionUID = 1L;    // version of this class
    static String bank = "Old Bank";                    // static: not saved
    String user;
    transient String pin;                               // transient: not saved
    BankAccountB(String u, String p) { user = u; pin = p; }
}

public class TransientStaticDemoB {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("acc.dat"));
        out.writeObject(new BankAccountB("Asha", "4321"));
        out.close();
        BankAccountB.bank = "New Bank";                      // change the static field
        ObjectInputStream in = new ObjectInputStream(new FileInputStream("acc.dat"));
        BankAccountB a = (BankAccountB) in.readObject();
        in.close();
        System.out.println("User: " + a.user);
        System.out.println("PIN: " + a.pin);                // transient: default value
        System.out.println("Bank: " + BankAccountB.bank);    // static: current class value
    }
}