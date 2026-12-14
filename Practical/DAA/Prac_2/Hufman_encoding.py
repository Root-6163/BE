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

def traverse(node, code=""):
    if node is None:
        return
    # Leaf node contains a character
    if node.left is None and node.right is None:
        print(f"Data: {node.char}, Frequency: {node.freq}, Code: {code}")
        return
    traverse(node.left, code + "0")
    traverse(node.right, code + "1")

def huffman_encoding(text):
    # Step 1: Count frequency of each character
    freq_map = {}
    for ch in text:
        freq_map[ch] = freq_map.get(ch, 0) + 1

    # Step 2: Push all characters into a min-heap (priority queue)
    heap = []
    for ch, freq in freq_map.items():
        heapq.heappush(heap, Node(ch, freq))

    # Step 3: Build Huffman Tree by combining two smallest nodes repeatedly
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq, left, right)
        heapq.heappush(heap, merged)

    # Step 4: Traverse the tree from the root to print codes
    print("The Huffman Code:")
    if heap:
        traverse(heap[0])

if __name__ == "__main__":
    text = input("Enter the string to encode: ")
    huffman_encoding(text)

