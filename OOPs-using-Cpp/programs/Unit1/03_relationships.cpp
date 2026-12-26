// Unit 1: Association, Aggregation, Composition (simple demo)
#include <iostream>
#include <string>
using namespace std;

// COMPOSITION: Car HAS-A Engine. Engine cannot exist without Car (dies with Car).
class Engine {
public:
    void start() { cout << "Engine started" << endl; }
};
class Car {
    Engine eng;          // Engine object is INSIDE Car (owned)
public:
    void drive() { eng.start(); cout << "Car is moving" << endl; }
};

// AGGREGATION: Department HAS-A Teacher. Teacher can exist without Department.
class Teacher {
public:
    string name;
    Teacher(string n) : name(n) {}
};
class Department {
    Teacher* teacher;    // only a pointer/reference (not owned)
public:
    Department(Teacher* t) : teacher(t) {}
    void show() { cout << "Teacher in dept: " << teacher->name << endl; }
};

int main() {
    Car c; c.drive();

    Teacher t("Sharma Sir");
    Department d(&t); d.show();
    return 0;
}
