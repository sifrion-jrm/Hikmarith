#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    
    string num;
    getline(cin , num);
    vector<char> v;
    for (char n : num) {
        if (isdigit(n)) {
            v.push_back(n);
        }
    }
    sort(v.begin(),v.end());
    // Ideal way
    for (int i = 0; i<v.size(); i++) {
        if (i != 0) {
            cout << "+";
        }
        cout << v[i];
    }
    
    /**  MY OWN WAY  
    if (v.size() == 1) {
        cout << v.front();
    }
    else {
    cout << v.front()<<"+";
    for (int i = 1 ; i < v.size() - 1 ; i++) {
        cout << v[i] << "+";
    }
    cout << v.back();
    }
    */
    return 0;
}