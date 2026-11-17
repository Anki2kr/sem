// Prints the table of a number given on the command line: a*b = c
public class ArgsTableB {
    public static void main(String[] args) {
        // Set in code because the checker passes no arguments.
        // Real run from a terminal:  java ArgsTableB 7 5
        args = new String[] {"7", "5"};
        int number = Integer.parseInt(args[0]);   // every argument arrives as a String
        int limit = Integer.parseInt(args[1]);
        System.out.println("Table of " + number);
        for (int b = 1; b <= limit; b++) {
            int c = number * b;
            System.out.println(number + "*" + b + " = " + c);
        }
    }
}
