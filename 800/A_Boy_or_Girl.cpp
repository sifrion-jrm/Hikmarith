#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;char x;
    vector<char> v;
    cin >> s;
    stringstream ss(s);
    while (ss >> x) {
        v.push_back(x);
    }
    sort(v.begin(), v.end());
    v.erase(unique(v.begin(),v.end()),v.end());
    if (v.size() % 2 == 0) {GPUIz
        cout << "CHAT WITH HER!" << endl;
    }
    else {
        cout << "IGNORE HIM!" << endl;
    }

    return 0;
}