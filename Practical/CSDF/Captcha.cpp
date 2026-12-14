#include <iostream>
#include <string>
#include <cstdlib>
#include <ctime>

using namespace std;

// Function to verify if user input matches the generated CAPTCHA
bool checkCaptcha(string &captcha, string &user_captcha) {
    return captcha.compare(user_captcha) == 0;
}

// Function to generate a random CAPTCHA string of length n
string generateCaptcha(int n) {
    // Seed random number generator with current time
    srand(time(0));

    // Character array of size 62 (a-z, A-Z, 0-9)
    char *chrs = (char *)"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    string captcha = "";

    for (int i = 0; i < n; i++) {
        int randomIndex = rand() % 62;
        captcha.push_back(chrs[randomIndex]);
    }
    return captcha;
}

int main() {
    int length = 9;
    string captcha = generateCaptcha(length);
    cout << "Generated CAPTCHA: " << captcha << endl;

    string user_captcha;
    cout << "Enter the above CAPTCHA: ";
    cin >> user_captcha;

    if (checkCaptcha(captcha, user_captcha)) {
        cout << "Output: CAPTCHA Matched" << endl;
    } else {
        cout << "Output: CAPTCHA Not Matched" << endl;
    }

    return 0;
}
