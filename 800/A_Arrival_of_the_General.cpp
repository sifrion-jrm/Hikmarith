#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> v(n);
    for (int &x : v) {
        cin >> x;
    }
    int highest = max_element(v.begin(),v.end()) - v.begin();
    int lowest  =  min_element(v.rbegin(),v.rend()) - (v.rbegin());

    int minIndex = n - 1 - lowest;
    int ans = highest + lowest;

    if (highest > minIndex)
    {
        ans = highest+lowest-1;
    }

cout << ans << endl;
    return 0;
}