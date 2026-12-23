#include <iostream>
#include <string>
#include <algorithm>
#include <cctype>

using namespace std;

int main() {
    string cad_s = "banana";

    cout << count(cad_s.begin(), cad_s.end(), 'a') << endl;
    // 3

    reverse(cad_s.begin(), cad_s.end());
    cout << cad_s << endl;
    // "ananab"

    transform(cad_s.begin(), cad_s.end(), cad_s.begin(), ::toupper);
    cout << cad_s << endl;
    // "ANANAB"

    sort(cad_s.begin(), cad_s.end());
    cout << cad_s << endl;
    // "AAABNN"

    return 0;
}
