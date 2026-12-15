#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    int size = 0; 
    int min = 0;
    while (t--) {
        int a,b;
        cin >> a >> b;
        size = size + b - a; // in every station we calculate the size 
        min = max(size, min);  // then compare with a min is it the maximum number of the train in other words if any stations the size is larger or not 
    }
    cout << min ;

    return 0;
}