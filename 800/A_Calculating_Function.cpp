#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    long long n,m;
    cin >> n;
    if (n % 2 == 0) {
        cout << n / 2;
    }
    else {
        m = -( n - n /2);
        cout << m;
    }
    return 0;
}