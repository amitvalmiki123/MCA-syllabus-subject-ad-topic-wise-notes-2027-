// Unit 2: Function declaration/definition, default arguments, overloading
#include <iostream>
using namespace std;

// Function DECLARATION (prototype)
int add(int, int);
void greet(string name = "Student");   // default argument

// Function OVERLOADING: same name, different parameters
int multiply(int a, int b) { return a * b; }
double multiply(double a, double b) { return a * b; }

int main() {
    cout << "add(10,20) = " << add(10, 20) << endl;   // calling definition below
    greet();            // uses default argument
    greet("Rahul");     // uses given argument
    cout << "multiply(int)    = " << multiply(4, 5) << endl;
    cout << "multiply(double) = " << multiply(2.5, 4.0) << endl;
    return 0;
}

// Function DEFINITION (actual body)
int add(int a, int b) { return a + b; }
void greet(string name) { cout << "Hello, " << name << "!" << endl; }
