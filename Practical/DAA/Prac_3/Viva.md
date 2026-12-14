### Viva Questions & Answers: Fractional Knapsack (Assignment 3)

#### **1. What is the Fractional Knapsack problem?**

Given $n$ items with specific weights $w_i$ and profits $p_i$, and a knapsack with maximum weight capacity $W$, the goal is to maximize total profit without exceeding capacity $W$. Unlike 0-1 Knapsack, items are divisible—you can take any fraction $x_i \in [0, 1]$ of an item.

#### **2. Which algorithmic strategy solves Fractional Knapsack, and why?**

The **Greedy Method** solves it optimally. Because items can be broken into pieces, always choosing the item with the highest **profit-to-weight ratio ($\frac{p_i}{w_i}$)** guarantees the maximum profit per unit of weight used.

#### **3. What is the time and space complexity of your Python program?**

* **Time Complexity:** **$O(n \log n)$** — Sorting the $n$ items by their profit-to-weight ratio takes $O(n \log n)$ time, and iterating through the sorted list takes $O(n)$ time. Overall: $O(n \log n) + O(n) = O(n \log n)$.
* **Space Complexity:** **$O(n)$** — To store the list of $n$ `Item` objects (or $O(1)$ auxiliary space beyond input storage).

#### **4. Why do we sort by $\frac{\text{Profit}}{\text{Weight}}$ instead of highest Profit or lowest Weight alone?**

* **Sorting by highest Profit alone** fails if a high-profit item is extremely heavy and consumes the entire capacity for low return per kg.
* **Sorting by lowest Weight alone** fails if light items have very little profit.
* **Sorting by $\frac{\text{Profit}}{\text{Weight}}$** maximizes value density (profit gained per 1 unit of weight), ensuring every unit of capacity earns the highest possible return.

#### **5. What happens if two items have the exact same Profit/Weight ratio?**

It does not affect the final optimal profit. Whichever item comes first in the sorted order will be picked first, and both yield the exact same profit per unit weight, producing the identical maximum profit.

#### **6. Why do we use `break` in the `else` block of the code?**

The `else` block executes only when the current item's weight exceeds the remaining capacity `W`. At that point, we take the exact fraction `W / item.weight` needed to fill the remaining space, reducing the available capacity to **0**. Since the knapsack is completely full, no subsequent items can fit, so `break` stops unnecessary loop iterations.

#### **7. What if the total weight of all available items is less than the knapsack capacity $W$?**

The loop takes 100% of every item (`if item.weight <= W` runs for all items), never enters the `else` block, and finishes normally—returning the sum of all item profits while leaving the extra knapsack space unused.

#### **8. What does the solution vector $X[1 \dots n]$ represent in the algorithm?**

$X[i]$ represents the fraction of item $i$ placed in the knapsack:

* $X[i] = 1$: Whole item $i$ is included.
* $X[i] = 0$: Item $i$ is excluded.
* $0 < X[i] < 1$: A fraction of item $i$ is included (at most one item in the entire solution will have a fractional value).

#### **9. Can we use the same Greedy algorithm for 0-1 Knapsack? Why or why not?**

**No.** In 0-1 Knapsack, items cannot be broken. Picking the item with the highest $\frac{p_i}{w_i}$ ratio might leave empty space that cannot fit the next best item, resulting in suboptimal profit. 0-1 Knapsack requires **Dynamic Programming** or **Branch and Bound**.

#### **10. What are real-world applications of the Fractional Knapsack problem?**

* **Loading bulk cargo:** Transporting divisible goods like grains, liquids, oil, or raw ores where profit per ton varies.
* **Portfolio / Budget allocation:** Distributing divisible capital across investment funds with different return rates.
* **Network bandwidth allocation:** Assigning fractional bandwidth shares to data streams with different priority values.
* **Cutting stock / Raw material optimization:** Minimizing waste when cutting metal rods, paper rolls, or fabric.
