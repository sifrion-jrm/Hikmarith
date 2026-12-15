#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,a = 0,d = 0;
    string s;
    cin >> n >> s;
    for (char ch : s) {
        if (ch == 'A') {
            a++;
        }
        else {
            d++;
        }
    }
    if (a > d) {
        cout << "Anton" << endl;
    }
    else if (d > a) {
        cout << "Danik" << endl;
    }
    else {
        cout << "Friendship" <<endl;
    }
    return 0;
}