class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight

def fractional_knapsack(W, items):
    # Step 1: Sort items in descending order based on Profit/Weight ratio
    items.sort(key=lambda x: (x.profit / x.weight), reverse=True)

    total_profit = 0.0

    # Step 2: Iterate through sorted items and fill the knapsack
    for item in items:
        if item.weight <= W:
            # Take the whole item
            W -= item.weight
            total_profit += item.profit
        else:
            # Take the remaining fraction of the item and stop
            fraction = W / item.weight
            total_profit += item.profit * fraction
            break

    return total_profit

# Main execution block
if __name__ == "__main__":
    n = int(input("Enter the number of items: "))
    items = []

    for i in range(n):
        profit = float(input(f"Enter profit of item {i + 1}: "))
        weight = float(input(f"Enter weight of item {i + 1}: "))
        items.append(Item(profit, weight))

    W = float(input("Enter the maximum capacity of Knapsack: "))

    max_profit = fractional_knapsack(W, items)
    print(f"Maximum profit in Knapsack = {max_profit}")
