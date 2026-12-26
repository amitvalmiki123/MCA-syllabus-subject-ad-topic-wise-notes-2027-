// Unit 2: Input (cin) and Output (cout) with manipulators
#include <iostream>
#include <iomanip>      // for setw, setprecision, fixed
using namespace std;

int main() {
    int age;
    string name;
    double marks;

    cout << "Enter name: ";
    cin >> name;
    cout << "Enter age: ";
    cin >> age;
    cout << "Enter marks: ";
    cin >> marks;

    cout << "\n--- Result ---" << endl;
    cout << "Name : " << setw(10) << name << endl;                 // width 10
    cout << "Age  : " << setw(10) << age << endl;
    cout << "Marks: " << fixed << setprecision(2) << marks << endl; // 2 decimal places
    cout << "Size of int = " << sizeof(int) << " bytes" << endl;
    return 0;
}
