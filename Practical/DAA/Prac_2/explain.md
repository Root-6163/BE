Since you have both the **Python** and **C++** versions above, below is a **line-by-line explanation of the Python Huffman Encoding code** (which matches your assignment's `Prerequisites: • PYTHON`).

---

### 1. Importing `heapq` and Defining the Tree `Node`

```python
import heapq

class Node:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    # Define less-than operator so heapq orders nodes by lowest frequency
    def __lt__(self, other):
        return self.freq < other.freq

```

* **`import heapq`**: Imports Python’s built-in **Min-Heap (Priority Queue)** module. A min-heap automatically keeps the smallest element at the top so we can fetch it in $O(\log n)$ time.
* **`class Node`**: Represents a single node in the Huffman Binary Tree:
* `self.char`: Stores the character (e.g., `'A'`, `'F'`). For internal merged nodes that don't represent a specific character, this is `None`.
* `self.freq`: Stores how many times the character appears (or the combined frequency of its children).
* `self.left` & `self.right`: Pointers to the left and right child nodes (`None` if it is a leaf node).


* **`def __lt__(self, other):`**: Stands for **"less than" (`<`)**. Because `heapq` doesn't know how to compare two custom `Node` objects on its own, this method tells Python: *"Compare nodes by their `freq` value—the node with the smaller frequency comes first."*

---

### 2. Traversing the Tree to Generate Binary Codes

```python
def traverse(node, code=""):
    if node is None:
        return
    # Leaf node contains a character
    if node.left is None and node.right is None:
        print(f"Data: {node.char}, Frequency: {node.freq}, Code: {code}")
        return
    traverse(node.left, code + "0")
    traverse(node.right, code + "1")

```

* **`def traverse(node, code="")`**: A recursive function that walks down the completed Huffman tree starting from the root with an empty binary string `code=""`.
* **`if node.left is None and node.right is None:`**: Checks if we have reached a **leaf node** (in Huffman coding, actual characters *only* sit at leaf nodes). Once reached, it prints the character, its frequency, and the accumulated binary `code`.
* **`traverse(node.left, code + "0")`**: Moves down the **left branch** and appends `"0"` to the binary path.
* **`traverse(node.right, code + "1")`**: Moves down the **right branch** and appends `"1"` to the binary path.

---

### 3. Building the Huffman Tree (The Greedy Algorithm)

```python
def huffman_encoding(text):
    # Step 1: Count frequency of each character
    freq_map = {}
    for ch in text:
        freq_map[ch] = freq_map.get(ch, 0) + 1

```

* **`freq_map = {}`**: Creates a dictionary to count character occurrences. For example, on `"KLEEFFFBBCXXAAA"`, it builds `{'K': 1, 'L': 1, 'E': 2, 'F': 4, 'B': 2, 'C': 2, 'X': 2, 'A': 3}`.

```python
    # Step 2: Push all characters into a min-heap (priority queue)
    heap = []
    for ch, freq in freq_map.items():
        heapq.heappush(heap, Node(ch, freq))

```

* Loops through every unique character and pushes a leaf `Node(ch, freq)` into the `heap`. The heap automatically arranges them so the lowest-frequency characters (`K:1` and `L:1`) sit at the very front.

```python
    # Step 3: Build Huffman Tree by combining two smallest nodes repeatedly
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq, left, right)
        heapq.heappush(heap, merged)

```

* **`while len(heap) > 1:`**: Keeps merging nodes until only **1 node** (the root of the entire Huffman tree) remains in the heap.
* **`left = heapq.heappop(heap)` & `right = heapq.heappop(heap)**`: Extracts the **two nodes with the smallest frequencies** (this is the **Greedy Choice**—pushing rare characters deeper down the tree so they get longer codes).
* **`merged = Node(None, left.freq + right.freq, left, right)`**: Creates a new internal parent node whose frequency is the sum of both children, attaching `left` and `right` beneath it.
* **`heapq.heappush(heap, merged)`**: Inserts this newly merged parent node back into the min-heap so it can be combined in future rounds.

```python
    # Step 4: Traverse the tree from the root to print codes
    print("The Huffman Code:")
    if heap:
        traverse(heap[0])

```

* **`heap[0]`**: Once the `while` loop ends, `heap[0]` is the **root node** of the complete Huffman tree. Calling `traverse(heap[0])` prints the prefix-free binary code for every character.

---

### 4. Main Execution Block

```python
if __name__ == "__main__":
    text = input("Enter the string to encode: ")
    huffman_encoding(text)

```

* Prompts the user to type any string at runtime and passes it directly into `huffman_encoding(text)`.

---

### Edge Case to Keep in Mind for Viva

* **What if the user enters a string with only 1 unique character (e.g., `"AAAA"`)?**
In the code above, `len(heap)` is already `1`, so `traverse(heap[0])` hits the leaf immediately and prints an empty string `""` for `Code`. If an examiner tests a single-character string, you can handle it by adding: `if len(heap) == 1: print(f"Data: {heap[0].char}, Frequency: {heap[0].freq}, Code: 0")`.
