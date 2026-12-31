
import java.util.*;

public class Main1 {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();

        int[] x = new int[n];
        int[] y = new int[n];

        for (int i = 0; i < n; i++) {
            x[i] = sc.nextInt() * 10;
            y[i] = sc.nextInt() * 10;
        }

        int size = 250;
        int[][] grid = new int[size][size];

        // Mark cells inside the polygon
        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {

                int cx = 2 * i + 1;
                int cy = 2 * j + 1;

                boolean inside = false;

                for (int k = 0; k < n; k++) {

                    int x1 = x[k];
                    int y1 = y[k];

                    int x2 = x[(k + 1) % n];
                    int y2 = y[(k + 1) % n];

                    if (x1 == x2 &&
                        cy >= 2 * Math.min(y1, y2) &&
                        cy < 2 * Math.max(y1, y2) &&
                        cx < 2 * x1) {

                        inside = !inside;
                    }
                }

                if (inside) {
                    grid[i][j] = 1;
                }
            }
        }

        // Find maximum possible folding height
        int maxh = 250;

        for (int i = 0; i < n; i++) {

            int j = (i + 1) % n;

            int len = Math.abs(x[i] - x[j])
                    + Math.abs(y[i] - y[j]);

            maxh = Math.min(maxh, (len - 1) / 2);
        }

        // Build 2D prefix sum
        int[][] pref = new int[size + 1][size + 1];

        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {

                pref[i + 1][j + 1] =
                    grid[i][j]
                    + pref[i][j + 1]
                    + pref[i + 1][j]
                    - pref[i][j];
            }
        }

        double ans = 0;

        // Try every possible height
        for (int h = 1; h <= maxh; h++) {

            int cnt = 0;
            int need = (2 * h + 1) * (2 * h + 1);

            for (int i = h; i < size - h; i++) {
                for (int j = h; j < size - h; j++) {

                    int x1 = i - h;
                    int y1 = j - h;

                    int x2 = i + h;
                    int y2 = j + h;

                    int sum =
                        pref[x2 + 1][y2 + 1]
                        - pref[x1][y2 + 1]
                        - pref[x2 + 1][y1]
                        + pref[x1][y1];

                    if (sum == need) {
                        cnt++;
                    }
                }
            }

            double area = cnt / 100.0;
            double height = h / 10.0;

            double volume = area * height;

            ans = Math.max(ans, volume);
        }

        System.out.printf(Locale.US, "%.2f%n", ans);

        sc.close();
    }
}
