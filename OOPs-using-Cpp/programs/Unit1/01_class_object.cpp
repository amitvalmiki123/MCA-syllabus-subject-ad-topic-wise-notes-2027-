// Unit 1: Class and Object
#include <iostream>
using namespace std;

class Student {          // Class = blueprint / naksha
public:                  // access specifier
    int roll;            // data member (attribute)
    string name;         // data member
    void display() {     // member function (method)
        cout << "Roll: " << roll << ", Name: " << name << endl;
    }
};

int main() {
    Student s1;          // s1 is an OBJECT of class Student
    s1.roll = 101;
    s1.name = "Amit";
    s1.display();
    return 0;
}
