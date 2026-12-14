#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string n;
    cin >> n;
    int four = count(n.begin(),n.end(),'4');
    int seven = count(n.begin(),n.end(),'7');
    
    int result = four + seven;
    
    if (result == 4 || result == 7) {
        cout << "YES" << endl;
    }
    else {
        cout << "NO" << endl;
    }
    return 0;
}