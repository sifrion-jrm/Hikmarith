#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int cost, have,num;
    cin >> cost >> have >> num;
    for (int i = 1  ; i <= num ;i++) {
        have = have - cost * i;
    }
    if (have < 0) {
        cout << -have << endl;
    }
    else {
        cout << "0" << endl;
    }
    return 0;
}