#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,c=1;
    cin >> n ; // 6
    vector<string> v(n);
    for (int i = 0; i < n; i++) {
    cin >> v[i];
    }
    for (int i = 0; i < n - 1 ; i++) {
        if (v[i] != v[i+1]) {
            c++;
        }
    }
    cout << c;
    return 0;
}