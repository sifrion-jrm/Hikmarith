#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    //apply do while loop 
    int l,b,year = 0;
    cin >> l >> b;
    do {
        l = l * 3;
        b = b * 2;
        year++;
    }while (!(l > b));
    cout << year << endl;
    return 0;
}