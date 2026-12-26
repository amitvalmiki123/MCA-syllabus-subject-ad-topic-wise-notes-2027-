// Unit 3: Function Overloading (same class) vs Overriding (base/derived)
// + Member function defined OUTSIDE class using :: scope resolution
#include <iostream>
using namespace std;

class Calculator {
public:
    int add(int a, int b) { return a + b; }              // overloading
    double add(double a, double b) { return a + b; }     // overloading
    int add(int a, int b, int c) { return a + b + c; }   // overloading
};

class Animal {
public:
    virtual void sound() { cout << "Animal sound" << endl; }
    virtual ~Animal() {}   // virtual destructor: safe delete via base pointer
};
class Dog : public Animal {
public:
    void sound() override { cout << "Dog barks: Woof!" << endl; }  // overriding
};

int main() {
    Calculator c;
    cout << c.add(10, 20) << endl;
    cout << c.add(2.5, 3.5) << endl;
    cout << c.add(1, 2, 3) << endl;

    Animal* a = new Dog();
    a->sound();       // overriding -> Dog's sound()
    delete a;
    return 0;
}
