# Example Programs — OOPs using C++ (Units 1–3)

Saare programs `g++ -std=c++17` se compile karke verified hain. Kisi bhi program ko aise run karo:

```bash
g++ -std=c++17 01_class_object.cpp -o prog && ./prog
```

## Unit 1 — OOP Concepts
| File | Topic | Output (short) |
|---|---|---|
| `Unit1/01_class_object.cpp` | Class, object, data member, member function | `Roll: 101, Name: Amit` |
| `Unit1/02_encapsulation.cpp` | Encapsulation (private data + public methods) | `Balance: 3800` |
| `Unit1/03_relationships.cpp` | Composition (Car–Engine) & Aggregation (Department–Teacher) | `Car is moving` / `Teacher in dept: Sharma Sir` |

## Unit 2 — C++ Basics
| File | Topic | Output (short) |
|---|---|---|
| `Unit2/01_structure_and_types.cpp` | Program structure, variables, constants, data types | `Roll = 101 ... Max Marks = 100` |
| `Unit2/02_io_manipulators.cpp` | `cin`/`cout`, `setw`, `setprecision`, `fixed`, `sizeof` | Input: Amit / 20 / 85.567 → `Marks: 85.57` |
| `Unit2/03_control_structures.cpp` | if-else ladder, switch, for loop, break & continue | `Grade A` / `Wednesday` / `1 2 3 4 6 7 8` |
| `Unit2/04_functions.cpp` | Declaration/definition, default arguments, overloading | `add(10,20) = 30` ... `multiply(double) = 10` |

## Unit 3 — Classes, Inheritance, Polymorphism
| File | Topic | Output (short) |
|---|---|---|
| `Unit3/01_constructors.cpp` | Default, parameterized, copy constructor + destructor | Teeno constructor calls + reverse-order destructors |
| `Unit3/02_inheritance_types.cpp` | Single, multilevel, hierarchical, multiple inheritance | Har type ka demo output |
| `Unit3/03_virtual_and_polymorphism.cpp` | Pure virtual, abstract class, runtime polymorphism | `Drawing a Circle` / `Drawing a Rectangle` |
| `Unit3/04_overloading_vs_overriding.cpp` | Overloading (same class) vs overriding (virtual) | `30 / 6 / 6 / Dog barks: Woof!` |
