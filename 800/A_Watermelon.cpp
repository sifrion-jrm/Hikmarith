#include <iostream>

int main()
{
    using namespace std;
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    
    int n;
    cin >> n;
    if (n % 2 == 0 && n>2) {   
        cout << "YES"<<endl;
    }
    else {
    cout << "NO" << endl;
    }
    
    return 0;
}


