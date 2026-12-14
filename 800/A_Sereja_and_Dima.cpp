#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    
    int t ;
    cin >> t;
    int sereja = 0, dima = 0;
    deque<int> num;  
    // deque instead of vector as removing from the first index is expensive in vector like shifting every elemnet O(n)
    for (int i = 0; i < t; i++) {
        int x;
        cin >> x;
        num.push_back(x);
    }
    for (int i = 0; i < t ; i++) {
        // sereja
        if (i % 2 == 0) {
            if (num.front() >= num.back()) {
                sereja += num.front();
                num.pop_front();
            }
            else {
                sereja += num.back();
                num.pop_back();

            }
        }
        // dima
        else{
            if (num.front() >= num.back()) {
                dima += num.front();
                num.pop_front();
            }
            else {
                dima += num.back();
                num.pop_back();

            }
        }
    }
    cout << sereja << " "<< dima << endl;

    return 0;
}

 // A game where one person can chose only the leftmost and rightmost card but as they are gredy we image that they will choose the highest that they get and then we just add it and print it .