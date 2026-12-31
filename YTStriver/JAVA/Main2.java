
import java.util.*;

public class Main2 {

    static int minGap(int low, int high, int[] a, int[] b, int n) {

        int[][] arr = new int[n][2];
        int cnt = 0;

        // Find forbidden integer positions
        for (int i = 0; i < n; i++) {

            int l = Math.max(low, a[i] + 1);
            int r = Math.min(high, b[i] - 1);

            if (l <= r) {
                arr[cnt][0] = l;
                arr[cnt][1] = r;
                cnt++;
            }
        }

        // Sort forbidden intervals
        for (int i = 0; i < cnt; i++) {
            for (int j = i + 1; j < cnt; j++) {

                if (arr[i][0] > arr[j][0]) {
                    int[] temp = arr[i];
                    arr[i] = arr[j];
                    arr[j] = temp;
                }
            }
        }

        // Merge overlapping intervals
        int[] l = new int[cnt];
        int[] r = new int[cnt];

        int size = 0;

        for (int i = 0; i < cnt; i++) {

            if (size == 0 || arr[i][0] > r[size - 1] + 1) {

                l[size] = arr[i][0];
                r[size] = arr[i][1];
                size++;

            } else {

                r[size - 1] = Math.max(
                    r[size - 1], arr[i][1]
                );
            }
        }

        // Find minimum gap between allowed positions
        int cur = low;
        int prev = 0;
        boolean found = false;

        int ans = Integer.MAX_VALUE;

        for (int i = 0; i < size; i++) {

            if (cur < l[i]) {

                int end = l[i] - 1;

                if (end > cur) {
                    return 1;
                }

                if (found) {
                    ans = Math.min(ans, cur - prev);
                }

                prev = end;
                found = true;
            }

            cur = Math.max(cur, r[i] + 1);
        }

        if (cur <= high) {

            if (high > cur) {
                return 1;
            }

            if (found) {
                ans = Math.min(ans, cur - prev);
            }
        }

        return ans;
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();

        int[] x1 = new int[n];
        int[] y1 = new int[n];
        int[] x2 = new int[n];
        int[] y2 = new int[n];

        for (int i = 0; i < n; i++) {

            x1[i] = sc.nextInt();
            y1[i] = sc.nextInt();
            x2[i] = sc.nextInt();
            y2[i] = sc.nextInt();
        }

        int px1 = sc.nextInt();
        int py1 = sc.nextInt();
        int px2 = sc.nextInt();
        int py2 = sc.nextInt();

        int minx = minGap(px1, px2, x1, x2, n);
        int miny = minGap(py1, py2, y1, y2, n);

        long ans = (long) minx * miny;

        System.out.println(ans);

        sc.close();
    }
}
