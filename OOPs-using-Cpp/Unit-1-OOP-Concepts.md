<div align="center">

# Unit 1 — Introduction to OOP (Concepts)

### *OOP Concepts • Theory Unit — Definitions, Tables aur Diagrams ke saath*

</div>

---

> [!NOTE]
> **Syllabus line:** *Introduction to procedural and object-oriented programming paradigms. Need, advantages and applications of OOPs. Basic concepts including objects, classes, attributes, methods, state, behaviour and identity of objects. Introduction to Encapsulation, abstraction, inheritance, polymorphism, message passing and dynamic binding. Classes and objects, data members and member functions, access control and access specifiers. Association, aggregation and composition.*


**Is unit me kya hai?** Ye pura **theory/concept** unit hai. Isme code kam hai, definitions zyada. Exam me yahan se 1-mark (definition), 5-mark (short note) aur 15-mark (procedural vs OOP table, relationships ka difference) — teeno tarah ke sawal aate hain.

---

## 1.1 Programming Paradigm kya hota hai?

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **programming paradigm** is a fundamental style or approach of writing programs — it decides how we organize code, data and logic while solving a problem.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Paradigm matlab "sochne ka tareeka". Jaise ghar banane ke alag-alag styles hote hain (purana haveli style, modern flat style), waise hi program likhne ke bhi styles hote hain. 2 sabse important styles jo syllabus me hain:

1. **Procedural Programming** (purana style, C language ispar based hai)
2. **Object-Oriented Programming — OOP** (naya style, C++ / Java ispar based hain)

```mermaid
flowchart TD
    A["Programming Paradigms"] --> B["Procedural<br/>(functions pe focus)"]
    A --> C["Object-Oriented<br/>(objects pe focus)"]
    B --> B1["Data alag, functions alag<br/>Function data ko process karta hai"]
    C --> C1["Data + functions<br/>ek hi unit (object) me bandhe hote hain"]
```

---

## 1.2 Procedural Programming kya hai?

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Procedural programming** is a programming paradigm in which a program is divided into a number of **functions (procedures)**, and data is processed by these functions. Data and functions are kept separate.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Socho ek calculator app hai. Procedural style me tumhare paas **data** (numbers) ek taraf pada hai, aur **functions** (`add()`, `subtract()`, `multiply()`) dusri taraf. Koi bhi function us data ko uthake badal sakta hai. Koi **security / taala** nahi hai data par.

```
PROCEDURAL:  [Data] ----> Function1() ----> badla hua Data
                        -> Function2() ----> badla hua Data
             (data sabke liye khulla hai, koi protection nahi)
```

**Real-life example:** Ek kitchen jahan saari sabziyan (data) counter par khuli padi hain aur koi bhi aake unhe kaat sakta hai, gira sakta hai.

**Chhota sa procedural-style example (C style soch):**

```cpp
#include <iostream>
using namespace std;

int balance = 5000;                    // data alag pada hai (global)

void withdraw(int amt) {               // function data ko badal sakta hai
    balance -= amt;
}

int main() {
    withdraw(2000);
    cout << "Balance: " << balance;
    return 0;
}
```
> [!WARNING]
> Problem dekho: koi bhi `balance = -99999;` likh sakta hai. Data safe nahi hai. Yahi problem OOP solve karta hai.


---

## 1.3 Object-Oriented Programming (OOP) kya hai?

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Object-Oriented Programming (OOP)** is a paradigm based on the concept of **objects**, where a program is divided into objects. Each object combines **data (attributes)** and **functions (methods)** into a single unit called a **class**, and objects interact with each other by **message passing**. Its main features are encapsulation, abstraction, inheritance and polymorphism.


### 💡 Easy me samajho — ratna nahi, samajhna hai
OOP me data aur function ko **ek dabbe (class) me band** kar dete hain. Dabbe ke bahar wala sirf button dabata hai (method call karta hai), andar ka data seedha touch nahi kar sakta.

**Real-life example:** ATM machine. Tumhe button dabana padta hai (withdraw). Tum machine khol ke andar cash seedha nahi nikaal sakte. Data (paisa) andar safe hai, sirf sahi tareeke (method) se bahar aata hai.

```mermaid
flowchart LR
    subgraph OOP["OOP Style"]
        C1["Class = Dabba<br/>Data + Functions bandhe hue"]
    end
    User["User / Program"] -- "method call<br/>(message)" --> C1
    C1 -- "result wapas" --> User
```

---

## 1.4 Procedural vs OOP — Difference Table ⭐ (15 marks ke liye sabse important)

> [!IMPORTANT]
> ⭐ **Ye table 15-marker ke liye sabse important hai — isko rat lo!**

| Basis | Procedural Programming | Object-Oriented Programming |
|---|---|---|
| **Focus** | Functions (procedures) par | Objects par |
| **Data** | Functions se **alag** rakha jata hai | Functions ke **saath** class me bandha hota hai |
| **Security** | Data secure nahi hota, koi bhi function data badal sakta hai | Data **private** rakh sakte hain (data hiding) |
| **Approach** | Ek dusre ke baad steps — *top-down approach* | Objects ke beech baatcheet — *bottom-up approach* |
| **Reusability** | Code reuse karna mushkil hota hai | Inheritance se code reuse aasan hota hai |
| **Large programs** | Bade programs me manage karna mushkil, errors zyada | Bade/complex programs ke liye suit hai |
| **Example languages** | C, Pascal, BASIC | C++, Java, Python |

**Exam tip:** 15-mark answer me hamesha **table + ek chhota code example + conclusion ("isiliye OOP aaj kal zyada use hota hai")** likho.

---

## 1.5 OOP ki Need kyon padi? (Procedural ki problems)

### 📌 DEFINITION — Exam me likhne ke liye (5 marks ke liye points)
Procedural programming me ye problems aayi, jinhe door karne ke liye OOP ki need padi:

1. **No data security:** Data global hota tha, koi bhi function use galat tareeke se badal sakta tha → galat results, bugs.
2. **Large & complex programs:** Jaise-jaise program bada hota gaya, saare functions/data ek dusre se uljhte gaye, maintain karna mushkil ho gaya.
3. **Code reuse nahi hota tha:** Ek program ka code dusre me dobara use karna mushkil tha, har baar copy-paste / rewrite karna padta tha.
4. **Real-world mapping nahi:** Real duniya ki cheezein (student, car, bank account) data + behaviour dono rakhti hain, sirf functions alag rakhne se natural modelling nahi hoti thi.
5. **Error finding mushkil:** Bade procedural programs me error kahan hai, dhundhna mushkil tha.

### 💡 Easy line yaad rakhne ke liye
> [!TIP]
> *"Procedural me data khula pada tha, program bada hote hi sab gadbad ho gaya — isliye data ko band karke (class) rakhne wala style chahiye tha, wahi OOP hai."*


---

## 1.6 Advantages of OOP ⭐

### 📌 Exam me likhne wale points

1. **Data Hiding / Security:** Data ko `private` karke sirf class ke methods se access kar sakte hain — data safe rehta hai.
2. **Modularity:** Program chhote-chhote independent objects/classes me banta hai; ek class badlo to dusri affect nahi hoti.
3. **Code Reusability:** Inheritance ki wajah se purana code naye program me dobara use hota hai (time aur mehnat bachte hain).
4. **Real-world Modelling:** Real-life cheezon (employee, vehicle, student) ko seedha class/object se model kar sakte hain, program samajhna aasan hota hai.
5. **Easier Maintenance & Debugging:** Error ek class me hota hai to wahi dhundhna padta hai, pura program nahi.
6. **Polymorphism:** Ek hi function naam alag-alag kaamo ke liye use hota hai — code chhota aur flexible banta hai.
7. **Data abstraction:** Sirf zaroori details dikhate hain, andar ki complexity chhupate hain (jaise gaadi chalane ke liye engine ka andar ka kaam jaanna zaroori nahi).

## 1.7 Applications of OOP

### 📌 Exam points (examples ke saath)

| Application Area | OOP kaise kaam aata hai? |
|---|---|
| **GUI Programming** | Window, Button, Menu — sab objects hain (Windows/Qt apps) |
| **Games** | Player, Enemy, Weapon — sab classes/objects |
| **Banking / ERP Software** | Account, Customer, Transaction objects |
| **Operating Systems ke parts** | File, Process, Device ko objects se model karte hain |
| **Database applications** | Table/rows ko objects se map karte hain (ORM) |
| **Simulation & Real-time systems** | Train, Flight, Traffic simulation objects se |
| **Mobile & Web apps** | Java/C++ se bane apps, frameworks |

> [!NOTE]
> Ek line me: **"Jahan real-world cheezein model karni hon aur program bada ho, wahan OOP use hota hai."**


---

## 1.8 Basic Concepts — Class, Object, Attributes, Methods ⭐⭐

### 1.8.1 Class

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **class** is a user-defined data type / blueprint (template) that describes what an object will look like — it defines the **attributes (data members)** and **behaviour (member functions)** that objects of that class will have. Class itself does not occupy memory; memory is given to objects.


#### 💡 Easy me samajho
Class = **naksha (blueprint)**. Jaise ghar ka naksha khud ghar nahi hota, usse bane ghar asal cheez hote hain. Waise hi class ek **design** hai, asal cheez **object** hai.

```
        CLASS  (naksha / blueprint)
   ┌─────────────────────────────┐
   │  Student                    │
   │  ─ data: roll, name         │     <- attributes (data members)
   │  ─ function: display()      │     <- methods (member functions)
   └──────────────┬──────────────┘
                  │  is nakse se bane hue asal objects
        ┌─────────┴─────────┐
        ▼                   ▼
   Object s1             Object s2
   roll=101, name=Amit   roll=102, name=Rahul
   (alag memory)         (alag memory)
```

### 1.8.2 Object

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> An **object** is an instance (a real copy) of a class. It is a runtime entity that has its own state (values of data members) and memory space. Many objects can be created from one class.


#### 💡 Easy me samajho
Class student ka **form/template** hai, object **saal me bhara hua ek actual student** hai. Har object ki apni copy hoti hai — s1 ka roll badalne se s2 par koi fark nahi padta.

| Class | Object |
|---|---|
| Blueprint / template hai | Blueprint se bani asal cheez hai |
| Memory occupy **nahi** karta | Memory occupy **karta** hai |
| Ek hi class hoti hai per type | Ek class ke **bahut saare** objects ban sakte hain |
| Sirf design batata hai | Design + actual values rakhta hai |

### 1.8.3 Attributes (Data Members)

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Attributes** are the data variables declared inside a class. They represent the **properties/state** of an object. In C++, attributes are called **data members**.


Example: class `Student` me `roll` aur `name` attributes hain.

### 1.8.4 Methods (Member Functions)

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Methods** are the functions declared inside a class. They represent the **behaviour/actions** that an object can perform. In C++, methods are called **member functions**.


Example: class `Student` ka `display()` ek method hai.

### 🧑‍💻 Code — Class & Object (syllabus: data members + member functions)

Poora code file: [`programs/Unit1/01_class_object.cpp`](programs/Unit1/01_class_object.cpp)

```cpp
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
```

**Output:**
```
Roll: 101, Name: Amit
```

> [!TIP]
> **Yaad karo:** Object banane ke baad data members ko `.` (dot operator) se access karte hain — `s1.roll`. Functions ko bhi `s1.display()`.


---

## 1.9 State, Behaviour aur Identity of an Object ⭐ (kuch saal se regular sawal)

Har object ko 3 cheezon se pehchante hain:

```mermaid
flowchart LR
    O["OBJECT"] --> S["State<br/>kya data hai?<br/>(attribute values)"]
    O --> B["Behaviour<br/>kya kar sakta hai?<br/>(methods)"]
    O --> I["Identity<br/>kaunsi cheez hai?<br/>(alag pehchan)"]
```

### 📌 DEFINITION — Exam me likhne ke liyes

| Term | Definition | Example (Student object) |
|---|---|---|
| **State** | The current values of an object's attributes at a particular time. | `roll = 101, name = Amit` — ye is object ka state hai. |
| **Behaviour** | The actions an object can perform, defined by its methods. | `display()`, `calculateResult()` — kya-kya kar sakta hai. |
| **Identity** | The unique identity that distinguishes one object from another, even if their states are same. | Do students ke naam/roll same ho sakte hain, par dono alag objects hain — memory me alag address = alag identity. |

#### 💡 Easy me samajho (ek hi example se teeno)
`Student s1` lo jiska `roll=101, name="Amit"` hai, aur jo `display()` kar sakta hai:
- **State** = uske andar kya pada hai (101, Amit)
- **Behaviour** = wo kya kar sakta hai (display karna)
- **Identity** = wo *kaun hai* — memory me uska address, jo use dusre student object se alag karta hai, chahe values same hon.

> [!TIP]
> **Memory trick:** **State = kya hai (data), Behaviour = kya karta hai (function), Identity = kaun hai (address/pehchan).**


---

## 1.10 Four Pillars of OOP ⭐⭐ (poora unit isi par khada hai)

OOP ki 4 main features ko **"Four Pillars of OOP"** kehte hain:

```mermaid
flowchart TD
    OOP["OOP ke 4 Pillars"] --> E["1. Encapsulation<br/>Data + functions ko<br/>ek jagah band karo"]
    OOP --> Ab["2. Abstraction<br/>Sirf zaroori cheez<br/>dikhao, andar chhupao"]
    OOP --> I["3. Inheritance<br/>Purani class se<br/>nayi class banao"]
    OOP --> P["4. Polymorphism<br/>Ek naam, kai roop<br/>(kaam)"]
```

### 1.10.1 Encapsulation (Data Hiding)

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Encapsulation** is the mechanism of binding data (attributes) and the functions that operate on them into a single unit (class), and restricting direct access to data from outside the class. It is also called **data hiding**.


#### 💡 Easy me samajho
Data ko public me khula mat rakho. Data ko **private** rakho (dabbe ke andar band), aur bahar walo ko sirf **methods** (darwaza) do. Jaise ATM: paisa andar band hai, sirf withdraw/deposit button use kar sakte ho, paisa seedha haath nahi laga sakte.

### 🧑‍💻 Code — Encapsulation

Poora code: [`programs/Unit1/02_encapsulation.cpp`](programs/Unit1/02_encapsulation.cpp)

```cpp
class BankAccount {
private:                 // data hidden from outside
    double balance = 0;
public:
    void deposit(double amt) {
        if (amt > 0) balance += amt;
    }
    void withdraw(double amt) {
        if (amt > 0 && amt <= balance) balance -= amt;
        else cout << "Invalid withdraw!" << endl;
    }
    double getBalance() { return balance; }
};
```
**Output:** `Balance: 3800` (5000 deposit − 1200 withdraw)

> [!NOTE]
> Dekho — `balance` ko koi bahar se `acc.balance = -5000;` nahi kar sakta. Sirf sahi method se amount badlega. Yahi encapsulation hai.


### 1.10.2 Abstraction

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Abstraction** means displaying only the essential features of an object and hiding the unnecessary implementation details from the user. The user interacts with the object through interfaces (methods), without knowing how it works inside.


#### 💡 Easy me samajho
Gaadi chalate ho — tumhe petrol engine ke andar piston kaise hota hai, ye jaanna zaroori nahi. Tumhe bas **steering, accelerator, brake** chahiye (interface). Andar ki complexity chhupi hai — wahi abstraction hai.

Calculator app ka `+` button bhi abstraction hai: tum result jaante ho, andar ka circuit nahi.

| | Encapsulation | Abstraction |
|---|---|---|
| **Kya chhupata hai?** | Data ko chhupata hai (private data) | Implementation details chhupata hai |
| **Focus** | "Data bahar se mat badlo" | "Sirf zaroori cheez dikhao" |
| **Kaise?** | Access specifiers (`private`) | Sirf interface methods dikhana |
| **Example** | BankAccount ka `balance` private | Car ke sirf controls dikhna |

> [!TIP]
> **Simple yaad:** Encapsulation = **data band karo**. Abstraction = **detail chhupao, sirf kaam dikhao**. Dono aksar saath kaam karte hain.


### 1.10.3 Inheritance (Intro — detail Unit 3 me)

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Inheritance** is the mechanism by which a new class (derived class) acquires the properties (data members and member functions) of an existing class (base class), so existing code can be reused.


#### 💡 Easy me samajho
Jaise baccha apne maa-baap se genes (properties) leta hai — aankhon ka rang, height wagera — waise hi nayi class purani class se properties **udhaar** leti hai. Baccha apni alag pehchan bhi rakhta hai, sab kuch copy nahi hota.

```
        Person  (base class)
          ▲
          │ inherits
        Student (derived class)
   = Person ki properties + apni khud ki properties
```

### 1.10.4 Polymorphism (Intro — detail Unit 3 me)

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Polymorphism** means "many forms". It is the ability of a function/object to behave differently in different situations. The same function name can perform different tasks depending on the object/caller.


#### 💡 Easy me samajho
"Draw" naam ka button shape par lagao: Circle par dabao to circle banta hai, Rectangle par dabao to rectangle. **Naam ek, kaam alag** — yahi polymorphism. (Polymorphism ke 2 types — overloading aur overriding — Unit 3 me detail me aayenge.)

---

## 1.11 Message Passing

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Message passing** is the mechanism by which objects communicate with each other. An object sends a **message** (a request / method call with parameters) to another object, and the receiving object performs the requested action and returns a result.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Objects aapas me **baat** karte hain. Ek object dusre ko "message" bhejta hai — matlab uska method call karta hai data ke saath.

```
  Object A                         Object B
  ┌──────────┐   message:          ┌──────────┐
  │ Student  │   "display()"  ───► │ Print    │
  │          │ ◄─── result ───     │          │
  └──────────┘                     └──────────┘
```

**Code me:**
```cpp
s1.display();   // "s1 ko message gaya: apna display() chalao"
```
> [!NOTE]
> `s1.display()` ek message hai. `display()` ka kaam object khud jaanta hai — tumhe nahi pata andar print kaise hota hai.


**3 hisse hote hain message ke:** (1) kisko message — object, (2) kya message — method ka naam, (3) saath me data — arguments.

---

## 1.12 Dynamic Binding (Intro — detail Unit 3 me)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Dynamic binding** (also called late binding) is the mechanism in which the decision of which function to call is made **at run time**, based on the actual object — not at compile time.


#### 💡 Easy me samajho
- **Static binding (compile time):** Compiler pehle se decide kar leta hai kaunsa function chalega.
- **Dynamic binding (run time):** Program chalte-chalte decide hota hai. Agar base class ke pointer se derived object call ho raha hai, to **asli object ka function** chalega.

**Example soch:** `Shape* s = new Circle(); s->draw();` — yahan `draw()` kaunsa chalega (Circle ka) ye program run hote time pata chalta hai, kyunki `s` ke andar asli object Circle hai. Ye Unit 3 me **virtual function** se karte hain.

```
Static Binding:   compiler decide karta hai  → function pehle se fix
Dynamic Binding:  program run hote time decide hota hai → asli object decide karta hai
```

---

## 1.13 Access Control & Access Specifiers ⭐⭐ (exam me table pakka aata hai)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Access specifiers** are keywords (`public`, `private`, `protected`) that define **who can access** the members (data members and member functions) of a class and from where.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Class ke andar 3 tarah ke zones hote hain — jaise ghar me:
- **Public** = drawing room — koi bhi andar aa sakta hai (bahar se sab access kar sakte hain).
- **Private** = bedroom / locker — sirf ghar wale (class ke apne methods) access kar sakte hain, bahar wala nahi.
- **Protected** = kitchen — ghar wale + unke bade hue bacche (derived classes) access kar sakte hain.

### Table — Access Specifiers

| Specifier | Class ke andar (apne methods) | Derived class (inheritance) | Bahar (main / dusri classes) |
|---|:---:|:---:|:---:|
| `public` | ✅ | ✅ | ✅ |
| `protected` | ✅ | ✅ | ❌ |
| `private` | ✅ | ❌ | ❌ |

**C++ rules:**
- Default access specifier **`private`** hota hai (agar kuch na likho to).
- `private` members ko bahar se `.` operator se access **nahi** kar sakte — error aata hai. Ye data hiding hai.
- `public` members ko object ke naam + `.` se access karte hain: `s1.roll = 101;`

```cpp
class Student {
private:
    int roll;        // bahar se access nahi hoga: s.roll = 101; // ERROR
public:
    string name;     // bahar se access hoga: s.name = "Amit";  // OK
};
```

---

## 1.14 Relationships between Objects & Classes ⭐⭐

Ek program me objects aapas me judhe hote hain. 3 tarah ke basic relationships syllabus me hain:

```mermaid
flowchart TD
    R["Relationships"] --> A["Association<br/>sirf 'connection'<br/>(jaanna-pehchanna)"]
    R --> Ag["Aggregation<br/>'has-a' kamzor<br/>(part bahar reh sakta hai)"]
    R --> Co["Composition<br/>'has-a' mazboot<br/>(part andar hi hai)"]
```

### 1.14.1 Association

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Association** is a relationship between two classes where one object is connected to another object, but neither owns the other. They simply interact/know each other.


#### 💡 Easy me samajho
Teacher aur Student ka relation — teacher student ko padhata hai, student teacher se padhta hai. Dono ek dusre ko **jaante** hain, par koi dusre ka **hissa nahi** hai. Teacher retire ho jaye to student gayab nahi hoga.

**Example:** `Teacher ──── Student` (padhana = association)

### 1.14.2 Aggregation ("Has-A", kamzor wala)

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Aggregation** is a "has-a" relationship in which one class contains another class as a part, but the part can **exist independently** of the whole. The part is not owned by the whole; usually it is held by reference/pointer.


#### 💡 Easy me samajho
**Department** me **Teacher** hota hai (department *has-a* teacher). Lekin teacher department ka hissa banke bhi **apni alag pehchan** rakhta hai — department band ho jaye to teacher kahi aur padha sakta hai. Teacher mar nahi jayega department ke saath.

```
Department ◇────── Teacher
   (whole)    has-a    (part — alag reh sakta hai)
```

### 1.14.3 Composition ("Has-A", mazboot wala)

#### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Composition** is a strong "has-a" relationship in which one class is made up of another class as its part, and the part **cannot exist independently** — the lifetime of the part is controlled by the whole. If the whole is destroyed, the parts are also destroyed.


#### 💡 Easy me samajho
**Car** me **Engine** hota hai. Engine car ka **hissa** hai — car khatam to engine bhi khatam (alag se engine car ke bina kaam nahi karta us context me). Engine ka jeevan (lifetime) car ke saath bandha hai.

```
Car ◆────────── Engine
(whole)   made-of   (part — car ke bina nahi reh sakta)
```

### 🧑‍💻 Code — Aggregation & Composition ka fark dikhane ke liye

Poora code: [`programs/Unit1/03_relationships.cpp`](programs/Unit1/03_relationships.cpp)

```cpp
// COMPOSITION: Car HAS-A Engine (Engine car ke ANDAR hai, owned)
class Engine {
public:
    void start() { cout << "Engine started" << endl; }
};
class Car {
    Engine eng;          // Engine object is INSIDE Car (owned)
public:
    void drive() { eng.start(); cout << "Car is moving" << endl; }
};

// AGGREGATION: Department HAS-A Teacher (Teacher bahar bhi reh sakta hai)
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
```
**Output:**
```
Engine started
Car is moving
Teacher in dept: Sharma Sir
```

### Table ⭐ — Association vs Aggregation vs Composition (15 marks pakka)

| Basis | Association | Aggregation | Composition |
|---|---|---|---|
| **Matlab** | Sirf connection / jaan-pehchan | Kamzor "has-a" | Mazboot "has-a" / made-of |
| **Ownership** | Koi ownership nahi | Part par ownership nahi (sirf reference) | Part ki **ownership** whole ke paas |
| **Part alag reh sakta hai?** | Haan, dono alag classes | **Haan** — part whole ke bina exist karta hai | **Nahi** — part whole ke bina exist nahi karta |
| **Whole khatam to part?** | Dusra object unaffected | Part unaffected (zinda rehta hai) | Part bhi khatam ho jata hai |
| **Example** | Teacher — Student (padhana) | Department — Teacher | Car — Engine; House — Room |
| **UML symbol** | `───` (simple line) | `◇──` (hollow diamond) | `◆──` (filled diamond) |

> [!NOTE]
> **Yaad rakhne ki trick:**
> - Association = **"jaan-pehchan"** (knows-a)
> - Aggregation = **"paas hai, par apna nahi"** (has-a, weak)
> - Composition = **"hissa hai, mere bina nahi"** (has-a, strong)


---

## ✅ Unit 1 — Revision Points (exam se pehle ek baar dekh lena)

1. Paradigm = style. Procedural = functions first (C). OOP = objects first (C++/Java).
2. OOP ki need: data security nahi thi, bade programs mushkil, reuse nahi hota tha.
3. Class = blueprint (memory nahi), Object = instance (memory hoti hai).
4. Attribute = data member (state), Method = member function (behaviour).
5. Object ki 3 pehchan: **State** (kya hai), **Behaviour** (kya karta hai), **Identity** (kaun hai/address).
6. 4 pillars: Encapsulation (data band), Abstraction (detail chhupao), Inheritance (reuse), Polymorphism (ek naam kai roop).
7. Message passing = object dusre object ko method call karke baat karta hai.
8. Dynamic binding = kaunsa function chalega, run time par decide hota hai.
9. Access specifiers: `public` (sab), `protected` (derived tak), `private` (sirf class ke andar). Default = private.
10. Relationships: Association (connection) < Aggregation (has-a weak, part alag reh sakta hai) < Composition (has-a strong, part nahi reh sakta).

**Sources / aage padho:** Unit 2 me in concepts ko C++ language me likhna seekhenge → [`Unit-2-Cpp-Basics.md`](Unit-2-Cpp-Basics.md)
