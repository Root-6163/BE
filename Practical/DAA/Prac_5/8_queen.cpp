#include <iostream>
using namespace std;

#define N 8

void printBoard(int board[N][N]) {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++)
            cout << board[i][j] << " ";
        cout << endl;
    }
}

bool isValid(int board[N][N], int row, int col) {
    // Check entire row
    for (int j = 0; j < N; j++)
        if (j != col && board[row][j])
            return false;

    // Check upper-left diagonal
    for (int i = row - 1, j = col - 1; i >= 0 && j >= 0; i--, j--)
        if (board[i][j])
            return false;

    // Check lower-left diagonal
    for (int i = row + 1, j = col - 1; i < N && j >= 0; i++, j--)
        if (board[i][j])
            return false;

    // Check upper-right diagonal
    for (int i = row - 1, j = col + 1; i >= 0 && j < N; i--, j++)
        if (board[i][j])
            return false;

    // Check lower-right diagonal
    for (int i = row + 1, j = col + 1; i < N && j < N; i++, j++)
        if (board[i][j])
            return false;

    return true;
}

bool solveNQueen(int board[N][N], int col, int fixedCol) {
    if (col >= N)
        return true;

    // Skip pre-placed queen's column
    if (col == fixedCol)
        return solveNQueen(board, col + 1, fixedCol);

    for (int i = 0; i < N; i++) {
        if (isValid(board, i, col)) {
            board[i][col] = 1;
            if (solveNQueen(board, col + 1, fixedCol))
                return true;
            board[i][col] = 0; // Backtrack
        }
    }
    return false;
}

int main() {
    int board[N][N] = {0};
    int firstRow, firstCol;

    cout << "Enter row (0-7) and column (0-7) for first Queen: ";
    cin >> firstRow >> firstCol;

    board[firstRow][firstCol] = 1;

    if (!solveNQueen(board, 0, firstCol)) {
        cout << "Solution does not exist" << endl;
        return 0;
    }

    cout << "Final 8-Queens Matrix:" << endl;
    printBoard(board);
    return 0;
}
