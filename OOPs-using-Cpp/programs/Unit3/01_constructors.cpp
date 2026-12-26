// Unit 3: Default, Parameterized & Copy Constructor + Destructor
#include <iostream>
using namespace std;

class Student {
    int roll;
    string name;
public:
    Student() {                       // Default constructor (no args)
        roll = 0; name = "Unknown";
        cout << "Default constructor called" << endl;
    }
    Student(int r, string n) {        // Parameterized constructor
        roll = r; name = n;
        cout << "Parameterized constructor called" << endl;
    }
    Student(const Student &s) {       // Copy constructor
        roll = s.roll; name = s.name;
        cout << "Copy constructor called" << endl;
    }
    ~Student() {                      // Destructor
        cout << "Destructor called for " << name << endl;
    }
    void display() { cout << "Roll: " << roll << ", Name: " << name << endl; }
};

int main() {
    Student s1;                       // default constructor
    Student s2(102, "Rahul");         // parameterized constructor
    Student s3 = s2;                  // copy constructor
    s1.display(); s2.display(); s3.display();
    return 0;                         // destructors called automatically (reverse order)
}
