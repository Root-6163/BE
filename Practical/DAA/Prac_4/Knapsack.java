import java.util.Scanner;

public class Solution {
    int getMaximumKnapsackValue(int w, int weight[], int values[], int n, int[][] arr) {
        if (n == 0 || w == 0) {
            return 0;
        }
        if (arr[n][w] != -1) {
            return arr[n][w];
        }
        if (w < weight[n - 1]) {
            arr[n][w] = getMaximumKnapsackValue(w, weight, values, n - 1, arr);
            return arr[n][w];
        } else {
            int valueWithNthItem = getMaximumKnapsackValue(w - weight[n - 1], weight, values, n - 1, arr) + values[n - 1];
            int valueWithoutNthItem = getMaximumKnapsackValue(w, weight, values, n - 1, arr);
            arr[n][w] = Math.max(valueWithNthItem, valueWithoutNthItem);
            return arr[n][w];
        }
    }

    int getMaximumKnapsack(int w, int weight[], int values[], int n) {
        int arr[][] = new int[n + 1][w + 1];
        for (int i = 0; i <= n; i++) {
            for (int j = 0; j <= w; j++) {
                arr[i][j] = -1;
            }
        }
        return getMaximumKnapsackValue(w, weight, values, n, arr);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        Solution solution = new Solution();

        System.out.print("Enter number of items: ");
        int n = sc.nextInt();

        int val[] = new int[n];
        int wt[] = new int[n];

        System.out.println("Enter Profit and Weight of each item:");
        for (int i = 0; i < n; i++) {
            System.out.print("Item " + (i + 1) + " (Profit Weight): ");
            val[i] = sc.nextInt();
            wt[i] = sc.nextInt();
        }

        System.out.print("Enter Knapsack Capacity (W): ");
        int W = sc.nextInt();

        int maxValue = solution.getMaximumKnapsack(W, wt, val, n);
        System.out.println("Maximum value that Knapsack can have is : " + maxValue);
        
        sc.close();
    }
}
