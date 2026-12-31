
import java.io.*;
import java.util.*;

public class Main {

    static int nextInt(DataInputStream in) throws IOException {
        int c = in.read();

        while (c != -1 && (c < '0' || c > '9')) {
            c = in.read();
        }

        int num = 0;

        while (c >= '0' && c <= '9') {
            num = num * 10 + c - '0';
            c = in.read();
        }

        return num;
    }

    static char nextCell(DataInputStream in) throws IOException {
        int c = in.read();

        while (c != -1 && c != '*' && c != '.') {
            c = in.read();
        }

        return (char) c;
    }

    static String nextWord(DataInputStream in) throws IOException {
        int c = in.read();

        while (c != -1 && Character.isWhitespace(c)) {
            c = in.read();
        }

        StringBuilder sb = new StringBuilder();

        while (c != -1 && !Character.isWhitespace(c)) {
            sb.append((char) c);
            c = in.read();
        }

        return sb.toString();
    }

    public static void main(String[] args) throws IOException {

        DataInputStream in = new DataInputStream(
            new BufferedInputStream(System.in)
        );

        int m = nextInt(in);
        int n = nextInt(in);

        int[] colcnt = new int[n];

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (nextCell(in) == '*') {
                    colcnt[j]++;
                }
            }
        }

        int k = nextInt(in);

        for (int q = 0; q < k; q++) {

            String dir = nextWord(in);
            boolean right = dir.toLowerCase().startsWith("r");

            int[] ge = new int[m + 2];

            for (int c : colcnt) {
                ge[c]++;
            }

            for (int i = m - 1; i >= 0; i--) {
                ge[i] += ge[i + 1];
            }

            int[] newcnt = new int[m];

            for (int i = 0; i < m; i++) {

                int oldrow = right ? (m - 1 - i) : i;

                newcnt[i] = ge[m - oldrow];
            }

            colcnt = newcnt;

            int temp = m;
            m = n;
            n = temp;
        }

        StringBuilder sb = new StringBuilder();

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {

                sb.append(colcnt[j] >= m - i ? '*' : '.');

                if (j < n - 1) {
                    sb.append(' ');
                }
            }

            sb.append('\n');
        }

        System.out.print(sb);
    }
}
