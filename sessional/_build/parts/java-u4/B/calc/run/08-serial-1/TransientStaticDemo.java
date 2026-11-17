// ready to run: creates acc.dat itself, no input
import java.io.*;

class BankAccount implements Serializable {
    private static final long serialVersionUID = 1L;    // version of this class
    static String bank = "Old Bank";                    // static: not saved
    String user;
    transient String pin;                               // transient: not saved
    BankAccount(String u, String p) { user = u; pin = p; }
}

public class TransientStaticDemo {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectOutputStream out = new ObjectOutputStream(new FileOutputStream("acc.dat"));
        out.writeObject(new BankAccount("Asha", "4321"));
        out.close();
        BankAccount.bank = "New Bank";                      // change the static field
        ObjectInputStream in = new ObjectInputStream(new FileInputStream("acc.dat"));
        BankAccount a = (BankAccount) in.readObject();
        in.close();
        System.out.println("User: " + a.user);
        System.out.println("PIN: " + a.pin);                // transient: default value
        System.out.println("Bank: " + BankAccount.bank);    // static: current class value
    }
}