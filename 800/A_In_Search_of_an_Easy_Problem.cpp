#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,c=0;
    cin >> n;
    for (int i = 0; i < n ; i++) {
        int x;
        cin >> x;
        if (x == 0) {
            c++;
        }
        else
            continue;
    }
    if (c == n) {
        cout << "EASY";
    }
    else {
        cout << "HARD";
    }

    return 0;
}