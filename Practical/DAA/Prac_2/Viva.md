### Viva Questions & Answers: Huffman Encoding (Assignment 2)

#### **1. What is Huffman Encoding, and what type of compression is it?**

Huffman Encoding is a **lossless data compression** algorithm based on the **Greedy Strategy**. It assigns variable-length binary codes to characters based on their frequencies—**shorter codes** for frequently occurring characters and **longer codes** for rare characters—reducing the total number of bits needed to store or transmit data without losing any information.

#### **2. Why is Huffman Coding called a Greedy Algorithm?**

At every step of building the Huffman tree, the algorithm makes a locally optimal choice by picking the **two nodes with the smallest frequencies** and merging them. Pushing low-frequency characters deeper into the tree guarantees they receive longer bit sequences while high-frequency characters stay near the root with shorter codes, leading to a globally optimal prefix code.

#### **3. What is the Prefix Code property (Prefix-Free Rule), and why is it essential?**

A **prefix code** means **no character’s binary code is a prefix (starting sequence) of another character’s code**.

* *Example:* If `'A'` is `0`, no other character can start with `0` (like `01` or `001`).
* **Why it matters:** Because variable-length codes don't have fixed 8-bit boundaries, the prefix property ensures compressed bitstreams can be decoded uniquely and unambiguously from left to right without needing separator symbols.
* **How the tree guarantees it:** Characters are placed **only at leaf nodes**—never at internal nodes—so no path to one character can ever pass through another character.

#### **4. Which data structure is used to build the Huffman Tree, and why?**

A **Min-Heap (Priority Queue)** is used.

* **Why:** In each step, we need to extract the two minimum-frequency nodes and insert one merged node. A min-heap performs both extraction (`heappop`) and insertion (`heappush`) in **$O(\log n)$** time, keeping the overall algorithm efficient. Using an unsorted array instead would increase the complexity to $O(n^2)$.

#### **5. What is the Time and Space Complexity of Huffman Coding?**

* **Time Complexity:** **$O(N + n \log n)$**, where $N$ is the length of the input string and $n$ is the number of unique characters:
* Counting character frequencies takes $O(N)$.
* Building the initial min-heap of $n$ unique characters takes $O(n)$.
* The `while` loop runs $n - 1$ times, performing two `heappop` and one `heappush` operations per iteration: $(n - 1) \times O(\log n) = O(n \log n)$.
* Traversing the tree takes $O(n)$ (since a full binary tree with $n$ leaves has $2n - 1$ total nodes).


* **Space Complexity:** **$O(n)$** to store the frequency map, min-heap, and Huffman tree nodes.

#### **6. How many total nodes are in a Huffman Tree for $n$ unique characters?**

A Huffman tree is a **full binary tree** (every internal node has exactly 2 children). For $n$ leaf nodes (unique characters), there are always **$n - 1$ internal nodes**, giving a total of **$2n - 1$ nodes**.

#### **7. How do you calculate the total compressed bits and compression ratio?**

* **Total Compressed Bits:**

$$\text{Total Bits} = \sum_{i=1}^{n} (\text{Frequency}_i \times \text{Code Length}_i)$$

* **Original Fixed-Length Bits (ASCII):** $\text{Total Characters} \times 8\text{ bits}$ (or $\lceil \log_2 n \rceil$ bits per character for minimal fixed-length encoding).
* **Compression Ratio / Space Saved:**

$$\text{Space Saved (\%)} = \left(1 - \frac{\text{Compressed Bits}}{\text{Original Bits}}\right) \times 100$$

#### **8. Is a Huffman Code unique for a given input string?**

**No.** While the **minimum total bit length (cost)** is always unique and optimal, the specific binary codes can vary depending on:

1. Tie-breaking order when two nodes have identical frequencies.
2. Whether `0` is assigned to the left branch and `1` to the right branch (or vice versa).

#### **9. What happens if all characters in the input string have the exact same frequency?**

If all $n$ characters have equal frequency, the Huffman tree becomes balanced, and all characters receive codes of nearly equal length ($\lfloor \log_2 n \rfloor$ or $\lceil \log_2 n \rceil$ bits)—producing almost the same size as fixed-length encoding.

#### **10. Where is Huffman Encoding used in the real world?**

* **File Compression:** ZIP, GZIP, PKZIP (DEFLATE algorithm combines LZ77 + Huffman coding).
* **Image Formats:** JPEG (uses Huffman coding as the final entropy encoding step).
* **Audio & Video Codecs:** MP3 and MPEG standards.
