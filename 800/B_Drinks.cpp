#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,x;
    double sum = 0;
    cin >> n;
    for (int i =0; i < n; i++) {
        cin >> x;
        float y = (1.0*x) / 100.0;
        sum += y;
    }
    cout << fixed << setprecision(12) << 
    (sum/n)*100.00; 
    return 0;
}