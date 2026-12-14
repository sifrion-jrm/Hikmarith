#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,c;
    cin >> n >> c;
    while (c--) {
        if (n % 10 == 0) {
            n = n /10;
        }
        else {
            n--;
        }
    }
    cout << n << endl;
    return 0;
}