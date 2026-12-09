#include <bits/stdc++.h>
using namespace std;

int main()
{
    //Slight Change
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    // Board dimensions and domino counter
    int n, m, count = 0;
    cin >> m >> n;

    // Create an empty board (0 = empty, 1 = occupied)
    vector<vector<int>> board(m, vector<int>(n, 0));

    // Go through each cell of the board
    for(int i = 0; i < m; i++)
    {
        for(int j = 0; j < n; j++)
        {
            // Check if a domino fits horizontally without overlapping
            if(j+1 < n && board[i][j] == 0 && board[i][j+1] == 0)
            {
                // Mark both cells as occupied
                board[i][j] = 1;
                board[i][j+1] = 1;
                count++;
            }

            // If horizontal placement fails, try vertically
            else if(i+1 < m && board[i][j] == 0 && board[i+1][j] == 0)
            {
                // Mark both cells as occupied
                board[i][j] = 1;
                board[i+1][j] = 1;
                count++;
            }

            // If neither is possible, move to the next cell
        }
    }

    // Total number of dominoes placed
    cout << count << endl;

    return 0;
}