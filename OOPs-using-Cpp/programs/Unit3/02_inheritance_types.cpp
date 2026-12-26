// Unit 3: Single, Multilevel, Hierarchical & Multiple Inheritance
#include <iostream>
using namespace std;

// --- SINGLE Inheritance ---
class Animal {
public:
    void eat() { cout << "Animal is eating" << endl; }
};
class Dog : public Animal {           // Dog inherits Animal
public:
    void bark() { cout << "Dog is barking" << endl; }
};

// --- MULTILEVEL Inheritance: A -> B -> C ---
class Person {
public:
    void info() { cout << "This is a Person" << endl; }
};
class Employee : public Person {
public:
    void work() { cout << "Employee is working" << endl; }
};
class Manager : public Employee {     // gets info() + work() both
public:
    void manage() { cout << "Manager is managing" << endl; }
};

// --- HIERARCHICAL Inheritance: one parent, many children ---
class Vehicle {
public:
    void move() { cout << "Vehicle is moving" << endl; }
};
class Car : public Vehicle {
public:
    void carInfo() { cout << "This is a Car" << endl; }
};
class Bike : public Vehicle {
public:
    void bikeInfo() { cout << "This is a Bike" << endl; }
};

// --- MULTIPLE Inheritance: one child, many parents ---
class Father {
public:
    void fatherInfo() { cout << "Father class" << endl; }
};
class Mother {
public:
    void motherInfo() { cout << "Mother class" << endl; }
};
class Child : public Father, public Mother {
public:
    void childInfo() { cout << "Child class" << endl; }
};

int main() {
    Dog d; d.eat(); d.bark();

    Manager m; m.info(); m.work(); m.manage();

    Car c; c.move(); c.carInfo();
    Bike b; b.move(); b.bikeInfo();

    Child ch; ch.fatherInfo(); ch.motherInfo(); ch.childInfo();
    return 0;
}
