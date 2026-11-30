#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    vector<int> v(3);
    int n,count = 0;
    cin >> n;
    while (n--) {
     // Range Based Loop to use in reference to vector & is alt is used as it will make direct change in the vector without it being dependent on a copy 

    for (int &x : v) {
        // cin  remove spacs so no prb there 
        cin >> x;
    }
    int sum = accumulate(v.begin(),v.end(),0);
     // calculating it by this or another way is to use acumaulate with vector 
    // for (int x : v) {
    //     sum += x;
    // }

    if (sum >= 2) {
        count += 1;
    }
    else {
     continue;
    }
    }
    cout << count << endl;
    return 0;
}