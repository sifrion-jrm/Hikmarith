#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

        int x, min=0;
        cin >> x ;
        if (x % 5 == 0) {
            min = x / 5;
        }
        // for gredy if not fully divided by 5 then auto it will be + 1 as rest is 4 3 2 1 so one will be the next division . 
        
        else {
            min = x / 5 + 1;
        }

        cout << min << endl;
    
        return 0;
}