#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,k,count = 0;
    cin >> n >> k;
    vector<int> v(n);
    for (int &x : v) {
        cin >> x;
    }
    for (int i = 0; i < n; i++) {
        if (v[i] >= v[k-1] && v[i] > 0) {
            count++;
        }
    }
    cout << count << endl;
    return 0;
}