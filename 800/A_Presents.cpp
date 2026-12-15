#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,x;
    cin >> n;
    vector<int> v(n);

    for (int i = 0; i < n; i++) {
        cin >> x;
        v[x-1] = i+1;

        // Mainly the whole output we store in vector where the vector v[x-1] holds the position and i+1 the person giving it 
    }
    for (int x : v) {
        cout << x << " ";
    }
    return 0;
}