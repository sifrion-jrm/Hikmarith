#include <bits/stdc++.h>
#include <sstream>
#include <string>
#include <vector>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    while (n--) {
        string s;
        cin >> s;
        if (s.size() > 10) {
            cout << s.front() << s.size() - 2 << s.back();
        }
        else {
            cout << s;
        }
        cout << endl;
    }
    

    return 0;
}