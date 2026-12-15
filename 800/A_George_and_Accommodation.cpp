#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t,p,q,c=0;
    cin >> t;
    while (t--) {
        cin >> p >> q;
        if (q-p >= 2) {
            c++;
        }
    }
    cout << c;
    return 0;
}