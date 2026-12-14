#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string text;
    getline(cin ,text);
    set<char> s;
    
    // only takes character nothing else skips other things like brackets and commas.

    for (char ch : text) {
        if (isalpha(ch)) {
            s.insert(ch);
        }
    }
    cout << s.size() <<endl;
    return 0;
}