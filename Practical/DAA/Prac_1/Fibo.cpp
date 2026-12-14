#include <iostream>
#include <ctime>
using namespace std;

// Recursive approach
int fibonacci(int n) {
    if (n < 2)
        return 1;
    else
        return fibonacci(n - 1) + fibonacci(n - 2);
}

// Non-recursive (Iterative) approach
int fib_iter(int n) {
    int result = 0;
    int prev = 1;
    int pprev = 1;
    if (n < 2)
        return 1;
    for (int i = 1; i < n; i++) {
        result = prev + pprev;
        pprev = prev;
        prev = result;
    }
    return result;
}

int main() {
    clock_t oldtime, newtime;
    double seconds;
    int n;

    cout << "Enter an integer: " << endl;
    cin >> n;

    oldtime = clock();
    int rval = fib_iter(n);
    newtime = clock();
    seconds = (double)(newtime - oldtime) / CLOCKS_PER_SEC;
    cout << "Fib iter " << n << " = " << rval << " took " << seconds << " seconds" << endl;

    oldtime = clock();
    rval = fibonacci(n);
    newtime = clock();
    seconds = (double)(newtime - oldtime) / CLOCKS_PER_SEC;
    cout << "Fib rec  " << n << " = " << rval << " took " << seconds << " seconds" << endl;

    return 0;
}
