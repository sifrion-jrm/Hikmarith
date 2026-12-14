#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    cin >> s;
    // Easy question just upper the firs as 0 index character of a string.
    s[0] = toupper(s[0]);
    cout << s << endl;

    return 0;
}