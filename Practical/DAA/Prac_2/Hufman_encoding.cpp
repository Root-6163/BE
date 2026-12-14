#include <iostream>
#include <queue>
#include <string>
using namespace std;

struct node {
    int freq;
    char data;
    const node *child0, *child1;

    node(char d, int f = -1) {
        data = d;
        freq = f;
        child0 = NULL;
        child1 = NULL;
    }

    node(const node *c0, const node *c1) {
        data = 0;
        freq = c0->freq + c1->freq;
        child0 = c0;
        child1 = c1;
    }

    bool operator<(const node &a) const {
        // Min-heap comparator: smallest frequency gets highest priority
        return freq > a.freq;
    }

    void traverse(string code = "") const {
        if (child0 != NULL) {
            child0->traverse(code + '0'); // Left child = 0
            child1->traverse(code + '1'); // Right child = 1
        } else {
            cout << "Data: " << data << ", Frequency: " << freq << ", Code: " << code << endl;
        }
    }
};

void huffmanCoding(string str) {
    priority_queue<node> qu;
    int frequency[256] = {0};

    for (int i = 0; i < str.length(); i++) {
        frequency[(unsigned char)str[i]]++;
    }

    for (int i = 0; i < 256; i++) {
        if (frequency[i] > 0) {
            qu.push(node((char)i, frequency[i]));
        }
    }

    while (qu.size() > 1) {
        node *c0 = new node(qu.top());
        qu.pop();
        node *c1 = new node(qu.top());
        qu.pop();
        qu.push(node(c0, c1));
    }

    cout << "The Huffman Code:" << endl;
    if (!qu.empty()) {
        qu.top().traverse();
    }
}

int main() {
    string str = "KLEEFFFBBCXXAAA";
    cout << "Input String: " << str << endl;
    huffmanCoding(str);
    return 0;
}
