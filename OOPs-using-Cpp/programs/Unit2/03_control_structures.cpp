// Unit 2: if-else, switch, loops, break & continue
#include <iostream>
using namespace std;

int main() {
    int marks = 85;
    // if - else if ladder
    if (marks >= 90) cout << "Grade A+" << endl;
    else if (marks >= 75) cout << "Grade A" << endl;
    else if (marks >= 60) cout << "Grade B" << endl;
    else cout << "Grade C" << endl;

    // switch
    int day = 3;
    switch (day) {
        case 1: cout << "Monday" << endl; break;
        case 2: cout << "Tuesday" << endl; break;
        case 3: cout << "Wednesday" << endl; break;
        default: cout << "Invalid day" << endl;
    }

    // for loop with continue & break
    cout << "Numbers 1 to 10 (skip 5, stop after 8): ";
    for (int i = 1; i <= 10; i++) {
        if (i == 5) continue;   // skip this iteration
        if (i > 8) break;       // exit loop
        cout << i << " ";
    }
    cout << endl;
    return 0;
}
