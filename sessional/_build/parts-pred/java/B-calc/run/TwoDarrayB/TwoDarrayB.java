public class TwoDarrayB {
    public static void main(String[] args) {
        int marks[][] = new int[3][6];
        marks[0][0] = 48; marks[0][1] = 52; marks[0][2] = 63;
        marks[0][3] = 65; marks[0][4] = 66; marks[0][5] = 71;
        marks[1][0] = 67; marks[1][1] = 78; marks[1][2] = 87;
        marks[1][3] = 65; marks[1][4] = 64; marks[1][5] = 76;
        marks[2][0] = 78; marks[2][1] = 67; marks[2][2] = 65;
        marks[2][3] = 77; marks[2][4] = 75; marks[2][5] = 82;
        // printing 2-D array
        for (int i = 0; i < marks.length; i++) {
            for (int j = 0; j < marks[i].length; j++) {
                System.out.print(marks[i][j] + " ");
            }
            System.out.println();
        }
    }
}