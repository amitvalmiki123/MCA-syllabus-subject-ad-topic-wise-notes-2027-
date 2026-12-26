<div align="center">

# Unit 3 — Classes, Inheritance & Polymorphism in C++

### *Classes • Inheritance • Polymorphism — Sabse zyada marks wala unit ⭐*

</div>

---

> [!NOTE]
> **Syllabus line:** *Defining classes and accessing objects using C++, data members and member functions. Constructors and destructors, constructor overloading, copy constructor. Inheritance: types of inheritance, access control in inheritance. Introduction to polymorphism and its types. Concept of function overloading and function overriding. Introduction to virtual functions, pure virtual functions and abstract classes.*


**Is unit me kya hai?** Unit 1 ke concepts (class, inheritance, polymorphism) ko **C++ code me asal me likhna**. Exam me yahan se **longest answers + programs** aate hain — constructors, inheritance ke 5 types (diagram ke saath), access control table, virtual functions, abstract classes. Ye unit sabse zyada marks deta hai, isliye isko sabse detail me diya hai.

---

## 3.1 Defining Classes and Accessing Objects in C++

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> In C++, a **class** is defined using the `class` keyword, containing data members and member functions under access specifiers. An **object** is created from the class (like a variable of that type), and its members are accessed using the **dot (`.`) operator** with the object name.


### 🧑‍💻 Class ka syntax (ye exam me likhna hi padta hai)

```cpp
class ClassName {          // class keyword + naam
private:
    // data members (sirf class ke andar access)
protected:
    // data members/functions (derived class tak access)
public:
    // data members + member functions (bahar se access)
    void memberFunction() { /* body */ }
};   // <-- semicolon ZAROORI hai class ke baad!
```

### Member functions ko 2 tareeke se define kar sakte ho ⭐

**Tareeka 1 — Class ke ANDAR define karo (chhote functions ke liye):**

```cpp
class Student {
public:
    void display() { cout << "Display inside class"; }
};
```

**Tareeka 2 — Class ke BAHAR define karo (`::` scope resolution operator ke saath):**

```cpp
class Student {
public:
    void display();        // sirf declaration andar
};

void Student::display() {  // bahar definition: ClassName::functionName
    cout << "Display outside class";
}
```

> [!NOTE]
> `Student::display` matlab "Student class ki display function". `::` ko **scope resolution operator** kehte hain — MCQ me aata hai. Bade programs me tareeka 2 zyada use hota hai kyunki code saaf rehta hai.


### Object banana aur access karna

```cpp
Student s1, s2;          // 2 objects banaye
s1.roll = 101;           // . operator se data member access (public hona chahiye)
s1.name = "Amit";
s1.display();            // . se member function call — message passing!
```

```
Chair / Class define karna        Object bananana
┌──────────────────────┐         s1  ──►  roll = 101, name = Amit
│ class Student {      │   ◄──   s2  ──►  roll = 102, name = Rahul
│   int roll;          │
│   string name;       │   har object                               har object
│   void display();    │         ki APNI memory                     ki APNI memory
│ };                   │
└──────────────────────┘
   (sirf design,          (asal objects, memory me)
    memory nahi milti)
```

### Data Members aur Member Functions (recap — Unit 1 jaisa hi, yahan code ke saath)

| | Data Member | Member Function |
|---|---|---|
| **Kya hai?** | Class ke andar declare kiya gaya variable | Class ke andar declare/define kiya gaya function |
| **Bolte hain ise** | Attribute / member variable / instance variable | Method |
| **Kaam** | Object ka **state** store karta hai | Object ka **behaviour** define karta hai |
| **Example** | `int roll; string name;` | `void display() {...}` |
| **Access** | `s1.roll` | `s1.display()` |

### 🧑‍💻 Code — Class, object, bahar defined function

```cpp
class Student {
public:
    int roll;
    string name;
    void display();          // declaration inside...
};

void Student::display() {    // ...definition outside using ::
    cout << "Roll: " << roll << ", Name: " << name << endl;
}

int main() {
    Student s1;              // object creation
    s1.roll = 101;
    s1.name = "Amit";
    s1.display();            // output: Roll: 101, Name: Amit
    return 0;
}
```

---

## 3.2 Constructors ⭐⭐ (section C ka regular sawal)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **constructor** is a special member function of a class that has the **same name as the class**, has **no return type** (not even `void`), and is **automatically called** when an object is created. Its purpose is to **initialize** the data members of the object.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Constructor = object ke **janm ke time chalane wala function**. Jaise hi `Student s1;` likha, constructor khud chal jata hai taaki s1 ke dabbe (data members) sahi values se shuru hon — khaali/garbage values na rahein.

```
  Student s2(102, "Rahul");
        │
        ▼   object banta hi hai
  ┌─────────────────────────────────┐
  │  Constructor AUTOMATIC chal jata hai  │
  │  roll = 102, name = "Rahul" set ho gaya │
  └─────────────────────────────────┘
  (tumhe constructor ko call karna hi nahi padta!)
```

### Constructor ke rules (MCQ points ⭐)

1. Naam = **class ka naam** (exact same).
2. **Return type nahi hota** — `void` bhi nahi likhte.
3. Object bante hi **automatic call** hota hai.
4. Constructor ko **overload** kar sakte hain (Unit 2 wali function overloading jaisi — `Student()`, `Student(int)`, `Student(int, string)`).
5. Agar tum koi constructor **likho hi nahi**, to compiler khud ek **default constructor** bana deta hai (jisme kuch nahi hota).
6. Constructor ko object se `.` karke **direct call nahi** kar sakte.

### Constructor ke 3 types ⭐

| Type | Syntax | Kab chalta hai | Example |
|---|---|---|---|
| **1. Default Constructor** | `ClassName() { ... }` (koi parameter nahi) | `Student s1;` | Values apni marzi se set karo |
| **2. Parameterized Constructor** | `ClassName(int r, string n) { roll=r; name=n; }` | `Student s2(102, "Rahul");` | Arguments se values set hon |
| **3. Copy Constructor** | `ClassName(const ClassName &obj) { ... }` | `Student s3 = s2;` | Ek object ki copy dusre me |

### 3.2.1 Constructor Overloading

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Constructor overloading** means defining multiple constructors with the same name (class name) but different parameters in the same class. When an object is created, the matching constructor is called based on the arguments given.


Ye bilkul Unit 2 ki **function overloading** jaisa hai — bas yahan function ka naam class ka naam hota hai. 3 constructors ek saath reh sakte hain kyunki unke parameters alag hain.

### 3.2.2 Copy Constructor ⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **copy constructor** is a constructor that creates a new object by **copying the data members of another existing object** of the same class. Its syntax is `ClassName(const ClassName &other);` — it takes a reference to an object of the same class as its only parameter.


**Copy constructor kab chalta hai? (3 situations — viva me poochte hain)**
1. Jab ek object ko dusre object se initialize karo: `Student s3 = s2;`
2. Jab object ko **function me argument** ke roop me pass karo (by value).
3. Jab function **object ko return** kare.

```cpp
Student(const Student &s) {   // copy constructor
    roll = s.roll;
    name = s.name;
}
Student s3 = s2;   // s2 ki saari values s3 me copy ho jayengi
```

> [!WARNING]
> **Ek zaroori baat (advanced but exam me bonus):** Agar tum copy constructor na likho, compiler khud default copy constructor bana deta hai jo member-by-member copy karta hai. Lekin agar class me **pointer** hai (jaise dynamic array), to default copy **shallow copy** karegi — dono objects ek hi memory ko point karenge, jo bug/pagalpan ka kaaran banta hai. Isi liye khud ka copy constructor likhkar **deep copy** karte hain. Exam me "shallow vs deep copy" likhne se extra marks milte hain.


```
SHALLOW COPY (default, samasya wali):
  s2 ──► name(ptr) ──► "Rahul" (memory)
  s3 ──► name(ptr) ──► "Rahul" (SAME memory!)  ← ek badlo, dusra badal jayega ✗

DEEP COPY (apna copy constructor):
  s2 ──► name ──► "Rahul" (memory A)
  s3 ──► name ──► "Rahul" (memory B — alag copy) ✅
```

### 3.2.3 Destructor ⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **destructor** is a special member function whose name is the class name prefixed with `~` (tilde). It has no return type, takes no parameters, cannot be overloaded, and is **automatically called** when an object goes out of scope or is destroyed. Its purpose is to **release/free the memory** and resources used by the object.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Constructor object ko **janm** deta hai (memory leta hai, values set karta hai). Destructor object ke **marne ke time** saaf-safai karta hai — jo memory/resources liye the wo wapas chhod deta hai. Jaise hotel check-out ke time key wapas.

```cpp
class Student {
public:
    ~Student() {   // destructor: naam = ~ + class name
        cout << "Destructor called" << endl;
    }
};
```
**Rules:** Sirf **ek hi** destructor ho sakta hai per class (overload nahi hota). Naam ke aage `~` lagta hai. Return type/parameters nahi hote. Object scope se bahar jate hi khud chal jata hai — tum call nahi karte.

### 🧑‍💻 Code — Teeno constructors + destructor ek saath

Poora code: [`programs/Unit3/01_constructors.cpp`](programs/Unit3/01_constructors.cpp)

```cpp
class Student {
    int roll; string name;
public:
    Student() { roll = 0; name = "Unknown";
        cout << "Default constructor called" << endl; }

    Student(int r, string n) { roll = r; name = n;
        cout << "Parameterized constructor called" << endl; }

    Student(const Student &s) { roll = s.roll; name = s.name;
        cout << "Copy constructor called" << endl; }

    ~Student() { cout << "Destructor called for " << name << endl; }

    void display() { cout << "Roll: " << roll << ", Name: " << name << endl; }
};

int main() {
    Student s1;                 // default constructor
    Student s2(102, "Rahul");   // parameterized constructor
    Student s3 = s2;            // copy constructor
    s1.display(); s2.display(); s3.display();
    return 0;                   // teeno destructors khud chalenge
}
```

**Output:**
```
Default constructor called
Parameterized constructor called
Copy constructor called
Roll: 0, Name: Unknown
Roll: 102, Name: Rahul
Roll: 102, Name: Rahul
Destructor called for Rahul
Destructor called for Rahul
Destructor called for Unknown
```

> [!TIP]
> **Dhyaan do:**
> - 3 constructor calls main() me objects bante hi ho gayi.
> - Destructor **ultay order** me chale: s3 → s2 → s1 (sabse baad me bana object sabse pehle khatam hota hai — stack jaisa, pehle aao pehle... nahi, **last-in first-out**).
> - Destructor ke liye tumne koi call nahi likhi — khud chala.


### Table — Constructor vs Destructor ⭐

| Basis | Constructor | Destructor |
|---|---|---|
| **Naam** | Class ka naam | `~` + class ka naam |
| **Kab chalta hai?** | Object **bante** time | Object **khatam** hote time |
| **Kaam** | Memory lena + values initialize karna | Memory/resources free karna |
| **Overload hota hai?** | Haan (kayI constructors ho sakte hain) | **Nahi** (sirf ek) |
| **Parameters** | Ho sakte hain ya nahi | Bilkul nahi |
| **Return type** | Nahi hota | Nahi hota |

---

## 3.3 Inheritance ⭐⭐⭐ (sabse bada topic — 15 marks pakka)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Inheritance** is an OOP mechanism in which a new class (derived/sub class) acquires the data members and member functions of an existing class (base/super class) and can add its own additional members. It promotes **code reusability**.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Purani class = **maata-pita**. Nayi class = **baccha**. Bacche ko maa-baap ki properties milti hain (using public/protected inheritance), aur bacche ki apni khud ki properties bhi hoti hain. Maa-baap ka code dobara likhne ki zaroorat nahi.

```
        Person (Base Class)
     ┌──────────────────┐
     │  name, age       │
     │  info()          │
     └────────┬─────────┘
              │  properties milti hain (inherits)
              ▼
        Student (Derived Class)
     ┌──────────────────┐
     │  name, age       │  ← Person se mili hui
     │  info()          │  ← Person se mili hui
     │  roll, course    │  ← khud ki nayi
     │  study()         │  ← khud ki nayi
     └──────────────────┘
```

### C++ me inheritance ka syntax

```cpp
class Base {           // base (parent) class
public:
    void baseFunc() { ... }
};

class Derived : public Base {   // derived (child) class : access-mode Base
public:
    void derivedFunc() { ... }  // apna khud ka function
};

// Derived ke object se DONO functions milenge:
// d.baseFunc()    ✅ (inherited)
// d.derivedFunc() ✅ (apna khud ka)
```

> [!NOTE]
> `class Derived : public Base` — colon `:` ke baad access specifier (`public`/`protected`/`private`) aur phir base class ka naam. Ye access specifier decide karta hai base ke members derived me kis level se dikhenge (neeche table hai).


### 3.3.1 Types of Inheritance ⭐⭐⭐ (5 types — diagram + example ke saath)

Exam me aksar poochte hain "**kisi ek type** ko diagram + example ke saath samjhao" ya "**saare types** likho". Dono ke liye taiyaar raho:

#### Type 1: Single Inheritance (1 parent → 1 child)

#### 📌 Definition
> [!IMPORTANT]
> In single inheritance, a derived class inherits from **only one base class**.


```
Animal ──────► Dog
 (base)        (derived: Animal ki saari properties + bark())
```

```cpp
class Animal { public: void eat() { cout << "Animal is eating" << endl; } };
class Dog : public Animal { public: void bark() { cout << "Dog is barking" << endl; } };

Dog d;
d.eat();   // ✅ inherited function
d.bark();  // ✅ apna function
```

#### Type 2: Multiple Inheritance (kai parents → 1 child)

#### 📌 Definition
> [!IMPORTANT]
> In multiple inheritance, a derived class inherits from **more than one base class** at the same time.


```
Father ──┐
         ├──► Child
Mother ──┘
```

```cpp
class Father { public: void fatherInfo() { ... } };
class Mother { public: void motherInfo() { ... } };
class Child : public Father, public Mother {   // dono parents
public: void childInfo() { ... }
};

Child ch;
ch.fatherInfo(); ch.motherInfo(); ch.childInfo();  // teeno milenge!
```

> [!WARNING]
> **Multiple inheritance ki problem — Diamond Problem:** Agar dono parents ka ek hi common dada (grandparent) hai, to child ke paas us dada ki property **2 copies** me aa jayegi — compiler confuse ho jayega kaunsi copy use kare. Solution: `virtual` base class use karte hain (Type 5 dekho).


#### Type 3: Multilevel Inheritance (chain — dada → papa → baccha)

#### 📌 Definition
> [!IMPORTANT]
> In multilevel inheritance, a class is derived from another derived class, forming a **chain**. Example: Person → Employee → Manager.


```
Person ──► Employee ──► Manager
 (dada)     (papa)        (baccha — dono ki properties milti hain)
```

```cpp
class Person   { public: void info()  { ... } };
class Employee : public Person   { public: void work()   { ... } };
class Manager  : public Employee { public: void manage() { ... } };

Manager m;
m.info();    // ✅ dada (Person) se
m.work();    // ✅ papa (Employee) se
m.manage();  // ✅ khud ki
```

#### Type 4: Hierarchical Inheritance (1 parent → kai children)

#### 📌 Definition
> [!IMPORTANT]
> In hierarchical inheritance, **one base class is inherited by multiple derived classes**. All children share the common properties of the parent but add their own features.


```
        Vehicle (parent)
        /       \
   Car            Bike
  (child)        (child)
```

```cpp
class Vehicle { public: void move() { ... } };
class Car  : public Vehicle { public: void carInfo()  { ... } };
class Bike : public Vehicle { public: void bikeInfo() { ... } };

Car c;  c.move(); c.carInfo();     // move() parent se mili
Bike b; b.move(); b.bikeInfo();    // move() parent se mili
```

#### Type 5: Hybrid Inheritance (upar wale types ka mix)

#### 📌 Definition
> [!IMPORTANT]
> Hybrid inheritance is a combination of two or more types of inheritance (for example, single + hierarchical, or multiple + multilevel). It can lead to the **diamond problem**, which is solved by using **virtual inheritance**.


```
   A
  / \
 B   C
  \ /
   D     (D ko A ki property B aur C dono se milti hai → diamond problem!)
```

```cpp
class A { public: void showA() { ... } };
class B : public A { ... };
class C : public A { ... };
class D : public B, public C { ... };

// d.showA() -> ERROR/Ambiguity! B wali copy ya C wali copy?
// Solution: virtual inheritance use karo:
// class B : virtual public A
// class C : virtual public A
// Tab A ki sirf EK hi copy D ko milegi.
```

### 🧑‍💻 Code — 4 types ek file me (single, multilevel, hierarchical, multiple)

Poora code: [`programs/Unit3/02_inheritance_types.cpp`](programs/Unit3/02_inheritance_types.cpp) — **Output:**
```
Animal is eating
Dog is barking
This is a Person
Employee is working
Manager is managing
Vehicle is moving
This is a Car
Vehicle is moving
This is a Bike
Father class
Mother class
Child class
```

### Table — Inheritance ke 5 types ek nazar me ⭐

> [!IMPORTANT]
> ⭐ **5 types ke diagram + example taiyaar rakho — Section C pakka!**

| Type | Structure | Real-life example |
|---|---|---|
| **Single** | 1 base → 1 derived | Animal → Dog |
| **Multiple** | Kai base → 1 derived | Father + Mother → Child |
| **Multilevel** | Chain: base → derived → uska derived | Person → Employee → Manager |
| **Hierarchical** | 1 base → kai derived | Vehicle → Car, Bike |
| **Hybrid** | 2+ types ka mix | A → B,C → D (diamond) |

### 3.3.2 Access Control in Inheritance ⭐⭐⭐ (table rat lo — 5 marks pakka)

**Sawal ye hota hai:** "Base class ka `public` member derived class me `private` inheritance par kya ban jata hai?"

**Jawaab ye table hai** — base member ki visibility × inheritance mode:

> [!IMPORTANT]
> ⭐ **Ye table 5-marker me pakka aata hai — rat lo!**

| Base class member | `: public` inheritance me | `: protected` inheritance me | `: private` inheritance me |
|---|---|---|---|
| `public` member | **public** rehta hai | **protected** ban jata hai | **private** ban jata hai |
| `protected` member | **protected** rehta hai | **protected** rehta hai | **private** ban jata hai |
| `private` member | ❌ access hi nahi milta (derived me invisible) | ❌ invisible | ❌ invisible |

**3 rules yaad karo:**
1. **Inheritance mode sirf public/protected members ko neeche "ghatata" hai** — kabhi badha nahi sakta. `public` member ko tum `private` inheritance se private bana sakte ho, par `private` member ko public nahi bana sakte.
2. Base ka **`private`** member derived class ko **kabhi nahi** milta — chahe inheritance mode kuch bhi ho. (Sirf base class ke apne methods use kar sakte hain.)
3. `public` inheritance sabse zyada use hota hai kyunki isme sab kuch waise ka waisa rehta hai. `private` inheritance matlab "mujhe base ka code chahiye par bahar walon ko nahi dikhana".

```cpp
class Base {
public:    int pub;
protected: int prot;
private:   int priv;
};

class Derived : public Base {
// pub  -> public    (bahar se access hoga)
// prot -> protected (sirf derived aur uske bacche)
// priv -> invisible (Derived me access nahi milega)
};
```

---

## 3.4 Polymorphism ⭐⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Polymorphism** (from Greek: *poly* = many, *morphos* = forms) is the ability of OOP to make a single interface (function name) take **many forms** — the same function behaves differently depending on the object or arguments. It helps in reusability and flexibility of code.


### 💡 Easy me samajho — ratna nahi, samajhna hai
"Draw" ek hi button hai, par Circle par dabao to circle, Rectangle par dabao to rectangle banta hai. Naam ek, kaam alag-alag. Yahi polymorphism hai.

### Polymorphism ke 2 types ⭐ (diagram)

```mermaid
flowchart TD
    P["Polymorphism"] --> CT["Compile-time<br/>(Static Binding)<br/>chunav compiler karta hai<br/>program likhte time"]
    P --> RT["Run-time<br/>(Dynamic Binding)<br/>chunav run time par hota hai<br/>asli object decide karta hai"]
    CT --> CT1["Function Overloading<br/>Operator Overloading"]
    RT --> RT1["Function Overriding<br/>(virtual functions se)"]
```

| Basis | Compile-time Polymorphism | Run-time Polymorphism |
|---|---|---|
| **Decide kab hota hai?** | Program compile hote time (static binding) | Program chalte (run) time (dynamic binding) |
| **Kaise pata chalta hai?** | Arguments dekho — number/type se sahi function chuno | Asli object kya hai, usse chuno |
| **Example** | Function overloading, operator overloading | Function overriding (virtual functions) |
| **Speed** | Fast (pehle se fix) | Thoda dheela (run time par decide) par zyada flexible |
| **Keyword** | Koi special keyword nahi | `virtual` keyword use hota hai |

---

## 3.5 Function Overloading vs Function Overriding ⭐⭐ (difference table — 5/15 marks)

### Function Overloading (same class ke andar — compile time)

#### 📌 Definition
> [!IMPORTANT]
> **Function overloading** is defining multiple functions with the **same name but different parameters** (number or types) **within the same class**. Selection is done at compile time.


```cpp
class Calculator {
public:
    int add(int a, int b) { return a + b; }              // 2 int
    double add(double a, double b) { return a + b; }     // 2 double
    int add(int a, int b, int c) { return a + b + c; }   // 3 int
};
add(10, 20);      // pehla wala  -> 30
add(2.5, 3.5);    // dusra wala  -> 6
add(1, 2, 3);     // teesra wala -> 6
```

### Function Overriding (base/derived class ke beech — run time)

#### 📌 Definition
> [!IMPORTANT]
> **Function overriding** occurs when a **derived class defines a function with the same signature (name + parameters) as a function in its base class**, replacing the base class version. When called through a base class pointer, the derived class function is executed (runtime polymorphism).


```cpp
class Animal {
public:
    void sound() { cout << "Animal sound" << endl; }
};
class Dog : public Animal {
public:
    void sound() { cout << "Dog barks: Woof!" << endl; }  // overriding!
};
```

```mermaid
flowchart LR
    subgraph OL["OVERLOADING<br/>(same class ke andar)"]
        O1["add(int, int)"] 
        O2["add(double, double)"]
        O3["add(int, int, int)"]
        O1 & O2 & O3 --> OC["Alag parameters<br/>compiler chunta hai"]
    end
    subgraph OR["OVERRIDING<br/>(base vs derived)"]
        B1["Animal::sound()"]
        B2["Dog::sound()"]
        B1 -. "same signature" .-> B2
        B2 --> OC2["Derived wala jeet ta hai<br/>run time par"]
    end
```

### Table ⭐⭐ — Overloading vs Overriding (exam ka favourite sawal)

> [!IMPORTANT]
> ⭐ **Overloading vs Overriding — exam ka favourite sawal!**

| Basis | Function Overloading | Function Overriding |
|---|---|---|
| **Kahan hoti hai?** | **Same class** ke andar | **Base aur derived class** ke beech |
| **Parameters** | **Alag** hone chahiye (number/type) | **Same** hone chahiye (signature same) |
| **Naam** | Same | Same |
| **Return type** | Alag ho sakta hai (par sirf return type alag ho to nahi chalega) | Same (ya derived/compatible) hona chahiye |
| **Binding** | Compile time (static binding) | Run time (dynamic binding) — virtual function se |
| **Kaunsi chalegi?** | Arguments dekh kar compiler chunta hai | Asli object (derived) ka function chalega |
| **Example** | `add(2,3)`, `add(2.5,3.5)`, `add(1,2,3)` | `Animal::sound()` vs `Dog::sound()` |
| **Keyword zaroori?** | Nahi | `virtual` lagane se hi run-time behaviour milti hai |

> [!TIP]
> **Ek line me yaad karo:**
> - Over**loading** = **ek class, ek naam, kai param** → compiler chunta hai.
> - Over**riding** = **do classes, ek naam, ek signature** → derived wala jeet ta hai, run time par.


---

## 3.6 Virtual Functions ⭐⭐⭐ (runtime polymorphism ki jaan)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **virtual function** is a member function of a base class that is declared with the `virtual` keyword and can be **overridden in derived classes**. When a derived object is accessed through a base class pointer/reference, the **derived class's version** of the function is called at run time. This achieves runtime polymorphism through dynamic binding.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Bina `virtual` ke: base class pointer hamesha **base class ka hi function** chalata hai, chahe object derived ka ho (galti!). `virtual` lagane se compiler ko bol rahe ho — "ruk jao, run time par dekho asli object kya hai, uska function chalao."

### ⚠️ Bina virtual ke kya problem hoti hai (ye example samjho — viva me pakka poochte hain)

```cpp
class Animal {
public:
    void sound() { cout << "Animal sound" << endl; }      // bina virtual ke
};
class Dog : public Animal {
public:
    void sound() { cout << "Dog barks" << endl; }
};

Animal* a = new Dog();
a->sound();   // output: "Animal sound" ❌ GALAT! Dog ka object hai par Animal wala chala
              // kyunki compiler ne pointer dekha, object nahi
```

`virtual` lagane se:

```cpp
class Animal {
public:
    virtual void sound() { cout << "Animal sound" << endl; }  // ✅ virtual
    virtual ~Animal() {}                                       // virtual destructor
};
Animal* a = new Dog();
a->sound();   // output: "Dog barks" ✅ SAHI — asli object Dog hai
```

```mermaid
flowchart TD
    A["Animal* a = new Dog()"] --> B{"a ka type?<br/>Animal (pointer)"}
    B --> C{"virtual hai?"}
    C -- "Nahi" --> D["Animal::sound() chalega<br/>(pointer decide karta hai) ❌"]
    C -- "Haan" --> E["Dog::sound() chalega<br/>(asli object decide karta hai) ✅"]
```

### Virtual function ke rules
- `virtual` base class me function ke aage likhte hain: `virtual void draw() { ... }`.
- Derived class me function ka **signature (naam + parameters) same** hona chahiye tabhi override hota hai. (Aaj-kal `override` keyword bhi lagane ko likh sakte ho safety ke liye — compiler error dega agar signature galat ho.)
- Virtual function ko **static** nahi bana sakte.
- Virtual function ko **constructor** nahi bana sakte (constructor object banne se pehle chal jata hai).
- **Virtual destructor** hamesha rakhna chahiye jab class me virtual functions hon — nahi to base pointer se `delete` karne par derived part saaf nahi hota (memory leak / undefined behaviour).

---

## 3.7 Pure Virtual Functions & Abstract Classes ⭐⭐⭐

### 📌 DEFINITION — Exam me likhne ke liyes

> [!IMPORTANT]
> **Pure virtual function:** A virtual function in a base class that has **no implementation** in the base class and is declared by assigning `= 0`. e.g. `virtual void draw() = 0;` It forces derived classes to provide their own implementation.


> [!IMPORTANT]
> **Abstract class:** A class that contains **at least one pure virtual function**. Such a class cannot be used to create objects directly; it only serves as a **base class/interface** for derived classes.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Kuch classes **adhoori (incomplete)** hoti hain — jaise "Shape" (Aakaar) ek soch hai, asal me koi Shape-like cheez hoti nahi; asal cheezein Circle, Rectangle hoti hain. `Shape` class ye kehti hai: "Jo mera baccha banega, use `draw()` banana hi padega — warna main object banne nahi dungi."

```
        Shape (Abstract Class — object NAHI ban sakta)
        ┌────────────────────────────┐
        │  virtual void draw() = 0;  │  ← adhoora function (pure virtual)
        └─────────────┬──────────────┘
                      │  har baccha draw() likhne ko majboor
        ┌─────────────┴─────────────┐
        ▼                           ▼
     Circle                      Rectangle
     draw() {●●●}                 draw() {████}
     (object ban sakta hai)       (object ban sakta hai)
```

### 🧑‍💻 Code — Pure virtual + abstract class + runtime polymorphism

Poora code: [`programs/Unit3/03_virtual_and_polymorphism.cpp`](programs/Unit3/03_virtual_and_polymorphism.cpp)

```cpp
class Shape {                          // abstract class
public:
    virtual void draw() = 0;           // pure virtual function (= 0)
    virtual ~Shape() {}                // virtual destructor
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
    Shape* s1 = new Circle();
    Shape* s2 = new Rectangle();
    s1->draw();   // Circle's draw()  (run time par decide)
    s2->draw();   // Rectangle's draw()
    delete s1; delete s2;
    // Shape s;   // ERROR: cannot create object of abstract class
    return 0;
}
```
**Output:**
```
Drawing a Circle
Drawing a Rectangle
```

### Abstract class ke rules (MCQ points ⭐)

1. Abstract class me **kam se kam 1 pure virtual function** (`= 0`) hota hai.
2. Abstract class ka **object nahi ban sakta** — `Shape s;` likhne par compile error aayega.
3. Abstract class ka **pointer/reference ban sakta hai** — `Shape* s = new Circle();` ✅ (yehi runtime polymorphism ka tareeka hai).
4. Derived class tab tak abstract rehti hai jab tak wo **saare pure virtual functions implement** na kar de. Ek bhi reh gaya to derived bhi abstract hi rahegi (us ka bhi object nahi banega).
5. Pure virtual function ka base class me **koi body nahi** hoti, sirf declaration hota hai `= 0;` ke saath.

### Table — Normal class vs Abstract class

| Basis | Normal (Concrete) Class | Abstract Class |
|---|---|---|
| **Pure virtual function** | Nahi hota | Kam se kam 1 hota hai |
| **Object ban sakta hai?** | Haan ✅ | **Nahi** ❌ |
| **Kaam** | Akelā use hoti hai | Sirf base class / interface ki tarah use hoti hai |
| **Example** | `class Dog {...}` | `class Shape { virtual void draw() = 0; };` |

---

## ✅ Unit 3 — Revision Points

1. Class define karo `class` se; object = class type ka variable; access = `.` operator; bahar function define karo to `Class::func()` (`::` = scope resolution).
2. **Constructor:** class ke naam wala, no return type, object bante hi khud chale, initialize karta hai. Overload ho sakta hai.
3. **Copy constructor:** `Class(const Class &obj)` — `s3 = s2` par chalta hai. Default wala shallow copy karta hai; apna likhne se deep copy.
4. **Destructor:** `~Class()`, no params, overload nahi hota, object khatam hote hi khud chalta hai, memory free karta hai. Order: last object first (reverse).
5. Inheritance types: **Single** (1→1), **Multiple** (kai→1), **Multilevel** (chain), **Hierarchical** (1→kai), **Hybrid** (mix, diamond problem → virtual inheritance se solution).
6. Access control table rat lo: `public` inheritance me public→public, protected→protected; private member derived ko kabhi nahi milta.
7. Polymorphism: compile-time (overloading — compiler chunta hai) vs run-time (overriding — asli object chunta hai, `virtual` se).
8. Overloading = same class, alag params. Overriding = base vs derived, same signature.
9. `virtual` bina pointer base class ka function chalata hai (galat); `virtual` ke saath derived ka chalta hai (sahi).
10. Pure virtual `= 0` → abstract class → object nahi ban sakta, par pointer ban sakta hai; derived ko function implement karna hi padega.

**Poore Units 1-3 ka 1-page revision:** [`00-Exam-Quick-Revision.md`](00-Exam-Quick-Revision.md) → exam se pehle wahi padho.
revision:** [`00-Exam-Quick-Revision.md`](00-Exam-Quick-Revision.md) → exam se pehle wahi padho.
