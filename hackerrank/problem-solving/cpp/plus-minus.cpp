#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    if (!(cin >> n)) return 0;
    int pos = 0, neg = 0, zero = 0;
    for (int i = 0; i < n; i++) {
        long long x; cin >> x;
        if (x > 0) pos++;
        else if (x < 0) neg++;
        else zero++;
    }
    cout << fixed << setprecision(6);
    cout << (double)pos / n << "\n" << (double)neg / n << "\n" << (double)zero / n << "\n";
    return 0;
}
