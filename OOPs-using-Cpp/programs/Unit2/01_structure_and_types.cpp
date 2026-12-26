// Unit 2: Structure of a C++ program + variables/constants/data types
#include <iostream>     // preprocessor directive: header file
using namespace std;

int main() {            // main() - program starts here
    int roll = 101;                 // variable (integer)
    char grade = 'A';               // variable (character)
    float percentage = 85.5;        // variable (decimal)
    double salary = 7500.75;        // variable (big decimal)
    bool passed = true;             // variable (true/false)

    const int MAX_MARKS = 100;      // constant: value cannot change

    cout << "Roll = " << roll << endl;
    cout << "Grade = " << grade << endl;
    cout << "Percentage = " << percentage << endl;
    cout << "Salary = " << salary << endl;
    cout << "Passed = " << passed << endl;
    cout << "Max Marks (constant) = " << MAX_MARKS << endl;
    return 0;
}
