#include <bits/stdc++.h>
using namespace std;

// Convert all characters of a string to lowercase
string lower(string s)
{
    for (char &ch : s)
    {
        ch = tolower(ch);
    }

    return s;
}

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string s1, s2;
    cin >> s1 >> s2;

    // Convert both strings to lowercase
    string S1 = lower(s1);
    string S2 = lower(s2);

    // Check whether both strings are  equal
    if (S1 == S2)
    {
        cout << "0";
        return 0;
    }

    // Compare characters from left to right
    for (int i = 0; i < S1.size(); i++)
    {
        // Skip identical characters
        if (S1[i] == S2[i])
        {
            continue;
        }
        // First string is smaller
        else if (S1[i] < S2[i])
        {
            cout << "-1";
            break;
        }
        // First string is greater
        else if (S1[i] > S2[i])
        {
            cout << "1";
            break;
        }
    }

    return 0;
}