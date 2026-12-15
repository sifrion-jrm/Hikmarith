#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, h, w=0;
    cin >> n >>h;
    //comparingnad checking 
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        if (x <= h) {
            w++;
        }
        else {
            w += 2;
        }
    }
    cout << w;
    return 0;
}