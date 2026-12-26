// Unit 3: Virtual function, Overriding, Runtime Polymorphism, Pure Virtual + Abstract Class
#include <iostream>
using namespace std;

// Abstract class: has a PURE VIRTUAL function (= 0), object cannot be created
class Shape {
public:
    virtual void draw() = 0;          // pure virtual function
    virtual ~Shape() {}               // virtual destructor (good practice)
};

class Circle : public Shape {
public:
    void draw() override { cout << "Drawing a Circle" << endl; }
};

class Rectangle : public Shape {
public:
    void draw() override { cout << "Drawing a Rectangle" << endl; }
};

int main() {
    // Runtime polymorphism: base class pointer -> derived object
    Shape* s1 = new Circle();
    Shape* s2 = new Rectangle();
    s1->draw();   // Circle's draw() called (decided at RUN time)
    s2->draw();   // Rectangle's draw() called

    delete s1; delete s2;
    // Shape s;  // ERROR: cannot create object of abstract class
    return 0;
}
