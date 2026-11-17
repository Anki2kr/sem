public class Array1DDemoB {
    public static void main(String[] args) {
        int[] arr = {12, 45, 7, 23, 89, 34};
        int sum = 0;
        int max = arr[0];
        for (int val : arr) {
            sum += val;
            if (val > max) max = val;
        }
        System.out.println("Sum = " + sum + ", Max = " + max);
    }
}