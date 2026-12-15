#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    // Approach:
    // to access each digit individually.
    // Insert the digits into a set<char>, which stores only
    // distinct characters.
    // If the set contains exactly four elements, all four
    // digits are unique, and we have found the required year.
    
    // Lesson learned:
    // Use integers for arithmetic and strings for digit manipulation.
    // Pay attention to variable initialization, scope, and loop termination.
    // Increment the given year and convert it into a string
    
    while (true) {
        int n;
        cin >> n;
        n++;
        string y = to_string(n);
        set<char> s(y.begin(),y.end());        
        if (s.size() == 4) {
            cout << y ;
            break;
        }
    }
    return 0;
}

// Mistake: Struggled to connect integer manipulation,
// string conversion, and sets into a single workflow.
// Remember to choose data types based on the operation required.