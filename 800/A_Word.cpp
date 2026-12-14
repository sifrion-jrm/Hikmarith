#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s;
    cin >> s;
    int low=0,up=0;
    for (char ch  : s) {
        if (isupper(ch)) {
            up++;
        }
        else {
            low++;
        }
    }
    if (up > low) {
        for (char &ch : s) {
            ch = toupper(ch);
        }
        cout << s << endl;
    }
    else{
        for (char &ch : s) {
            ch = tolower(ch);
        }
        cout << s << endl;
           
    }

    return 0;
}