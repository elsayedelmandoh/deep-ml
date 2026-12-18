#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    if (!(cin >> n)) return 0;
    long long d1 = 0, d2 = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            long long x; cin >> x;
            if (i == j) d1 += x;
            if (i + j == n - 1) d2 += x;
        }
    }
    cout << llabs(d1 - d2) << "\n";
    return 0;
}
