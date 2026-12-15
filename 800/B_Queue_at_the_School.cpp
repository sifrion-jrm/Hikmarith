#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n , t;
    cin >> n >> t;
    string s;
    cin >> s;
    while (t--) {
        for (int i = 0; i < n-1; i++) {
        if (s[i] == 'B' && s[i+1] == 'G' ) {
            s[i] = 'G';
            s[i+1] = 'B';
            i++; 
             // As the question suggests that a boy can only move at t times so for the next iteratiosn we skip by giving him i ++
        }
        }
    
    }
    cout << s <<endl;
    return 0;
}