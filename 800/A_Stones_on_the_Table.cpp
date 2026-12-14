#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n , rem = 0;
    string s;
    cin >> n >> s;
    for (int i = 0; i < n - 1 ; i++) {
        if (s[i] == s[i + 1]) {
            rem++;
        }
        else {
            continue;
        }
    }
    cout << rem << endl;
    return 0;
}