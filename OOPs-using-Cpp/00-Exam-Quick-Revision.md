<div align="center">

# 🎯 Exam Quick Revision — Units 1, 2, 3 (Night-before-exam file)

### *Exam se pehli raat — sirf ye file padho (15–20 minute)*

</div>

---

> [!NOTE]
> **Kaise use karo:** Exam se pehli raat sirf ye file padho (15-20 minute). Unit-wise `1-line definition → table → diagram` format me sabse important cheezein hain. Detail notes: [Unit 1](Unit-1-OOP-Concepts.md) · [Unit 2](Unit-2-Cpp-Basics.md) · [Unit 3](Unit-3-Classes-Inheritance-Polymorphism.md)


---

## Unit 1 — OOP Concepts (1-page)

| Topic | 1-line me yaad rakho |
|---|---|
| **Paradigm** | Programming ka style/soch. Procedural = functions first (C). OOP = objects first (C++/Java). |
| **Procedural problem** | Data alag pada tha, koi security nahi; bada program = gadbad; code reuse nahi hoti thi. |
| **OOP definition** | Program objects me banta hai; object = data + functions ek unit me bandhe; objects message passing se baat karte hain. |
| **Class** | Blueprint/template — attributes + methods define karta hai, memory nahi leta. |
| **Object** | Class ka instance — asal cheez, memory leta hai, har object ki apni values. |
| **Attribute** | Data member — object ka state (data). |
| **Method** | Member function — object ka behaviour (kaam). |
| **State** | **Kya hai** — attributes ki current values. |
| **Behaviour** | **Kya karta hai** — methods se kiye actions. |
| **Identity** | **Kaun hai** — memory address; same values wale 2 objects ki identity alag hoti hai. |
| **Encapsulation** | Data + functions ko ek unit (class) me band karo + data ko private rakho (data hiding). |
| **Abstraction** | Sirf zaroori cheez dikhao, andar ki detail chhupao (jaise car ke controls). |
| **Inheritance** | Nayi class purani class ki properties le sakti hai → code reuse. |
| **Polymorphism** | Ek naam, kai roop — same function alag situations me alag kaam. |
| **Message passing** | Object dusre object ko method call (message + arguments) bhejta hai. |
| **Dynamic binding** | Kaunsa function chalega ye **run time** par decide hota hai (asli object se). |
| **Access specifiers** | `public` = sabko, `protected` = class + derived ko, `private` = sirf class ko. Default = private. |
| **Association** | Sirf connection/jaan-pehchan (Teacher–Student). Ownership nahi. |
| **Aggregation** | Kamzor has-a — part whole ke **bina reh sakta hai** (Department–Teacher). |
| **Composition** | Mazboot has-a — part whole ke **bina nahi reh sakta** (Car–Engine). |

**Procedural vs OOP — 6-line table:** Focus (functions vs objects) · Data (alag vs bandha) · Security (nahi vs private) · Approach (top-down vs bottom-up) · Reuse (mushkil vs inheritance se aasan) · Example (C vs C++/Java).

**Relationships trick:** Association = *jaan-pehchan*, Aggregation = *paas hai par apna nahi*, Composition = *hissa hai mere bina nahi*.

---

## Unit 2 — C++ Basics (1-page)

| Topic | 1-line me yaad rakho |
|---|---|
| **History** | Bjarne Stroustrup, Bell Labs, 1979-83; pehle naam "C with Classes"; C++98 standard; C++11/14/17/20 naye versions. |
| **Features** | OOP support · mid-level · fast · case-sensitive · compiled · rich library · overloading · user-defined types · `new`/`delete` · portable. |
| **Program structure** | `#include` → `using namespace std;` → `int main()` → statements → `return 0;` |
| **Compilation** | Source (.cpp) → Compiler (machine code) → Linker (+libraries = .exe) → Loader (memory) → Execution (CPU). |
| **Token** | Program ki sabse chhoti meaningful unit. 5 types: keywords, identifiers, literals, operators, punctuators. |
| **Identifier rule** | Letter/`_` se shuru ho, digit se nahi; keyword nahi ho sakta; case-sensitive. |
| **Variable** | Naam wala dabba, value badal sakti hai. Declaration ≠ Initialization ≠ Assignment. |
| **Constant** | `const` wala dabba — value 1 baar fix, badal nahi sakti. |
| **`int` / `char` / `float` / `double` / `bool`** | 4B / 1B / 4B / 8B / 1B. `true` print hone par `1` aata hai. |
| **`cin >>` / `cout <<`** | Input (`>>` andar ki taraf) / Output (`<<` bahar ki taraf). `endl` = nayi line. |
| **Manipulators** | `setw(n)` width · `setprecision(n)` decimal digits · `fixed` fixed decimals. Header: `<iomanip>`. |
| **`switch`** | `case` ke baad `break` zaroori — nahi to fall-through. `default` = koi match nahi to. |
| **`for` vs `while`** | `for` = count pata hai · `while` = condition par depend. Dono condition pehle check karte hain (0 baar chal sakte hain). |
| **`do-while`** | Body pehle, condition baad me → **kam se kam 1 baar** pakka chalega. |
| **`break` vs `continue`** | `break` = loop khatam · `continue` = ye round skip, agla round chalao. |
| **Function declaration** | Prototype: `int add(int,int);` — naam/params/return type batata hai. |
| **Function definition** | Asli body: `int add(int a,int b){ return a+b; }` |
| **Parameter vs Argument** | Parameter = definition ke naam (`a,b`) · Argument = call par bheji value (`10,20`). |
| **Default argument** | Na mile to default value chalti hai. Hamesha **right side** se dena shuru karo. |
| **Function overloading** | Same naam, **alag parameters** (number/type). Sirf return type alag hone se nahi hota. Compile time par compiler chunta hai. |

**Yaad karo order:** *Source → Compiler → Object → Linker → Executable → Loader → Execution.*

---

## Unit 3 — Classes, Inheritance, Polymorphism (1-page)

| Topic | 1-line me yaad rakho |
|---|---|
| **Class define** | `class Name { ... };` — semicolon zaroori! Access: `s1.member` (dot operator). |
| **Member function bahar** | `void Student::display() {...}` — `::` = scope resolution operator. |
| **Constructor** | Class ke naam wala special function, **no return type**, object bante hi khud chalta hai, initialize karta hai. |
| **Default constructor** | Bina parameters: `Student()` → `Student s1;` par chalta hai. Tum na likho to compiler bana deta hai. |
| **Parameterized constructor** | Parameters ke saath: `Student(int, string)` → `Student s2(102,"Rahul");` |
| **Copy constructor** | `Student(const Student &s)` → `Student s3 = s2;` par chalta hai. Default = shallow copy; apna likho to deep copy. |
| **Constructor overloading** | Ek class me kai constructors, parameters alag-alag. |
| **Destructor** | `~Student()` — no params, **overload nahi hota**, object khatam hote hi khud chalta hai, memory free karta hai. Order: reverse (last object pehle). |
| **Single inheritance** | 1 base → 1 derived. (Animal → Dog) |
| **Multiple inheritance** | Kai base → 1 derived. (Father+Mother → Child) Diamond problem possible. |
| **Multilevel** | Chain: A → B → C. (Person → Employee → Manager) |
| **Hierarchical** | 1 base → kai derived. (Vehicle → Car, Bike) |
| **Hybrid** | 2+ types ka mix. Solution: **virtual inheritance**. |
| **Access in inheritance** | `public` mode: public→public, protected→protected. Base ka `private` member derived ko **kabhi nahi** milta. |
| **Polymorphism** | Ek naam kai roop. Compile-time = overloading (compiler chunta hai) · Run-time = overriding (asli object chunta hai). |
| **Overloading** | Same class, same naam, **alag params** → compile time. |
| **Overriding** | Base vs derived, same naam **same signature** → run time, `virtual` se. |
| **Virtual function** | `virtual void draw()` — bina iske base pointer base ka function chalata hai (galat); iske saath derived ka chalta hai (sahi). |
| **Pure virtual** | `virtual void draw() = 0;` — base me body nahi, derived ko banana **padega**. |
| **Abstract class** | Kam se kam 1 pure virtual wala class. **Object nahi ban sakta**, pointer ban sakta hai. |

### ⭐ Access Control in Inheritance — table (rat lo!)

| Base member | `public` inheritance | `protected` inheritance | `private` inheritance |
|---|---|---|---|
| `public` | public | protected | private |
| `protected` | protected | protected | private |
| `private` | ❌ nahi milta | ❌ nahi milta | ❌ nahi milta |

### ⭐ Overloading vs Overriding — 1 line

> [!NOTE]
> Over**loading** = ek class, ek naam, kai param (compiler chunta hai).
> Over**riding** = do classes, ek naam, ek signature (derived wala run time par jeet ta hai).


---

## 🔑 Section C (15 marks) ke liye "taiyaar jawab" list

Agar ye 5 sawal taiyaar hon to Section C me Units 1-3 se pakka cover ho jayega:

1. **Procedural vs OOP** — table + example + conclusion.
2. **Inheritance ke types** — 5 types ke diagrams + 1-1 example code.
3. **Access control in inheritance** — upar wali table + code example.
4. **Polymorphism types + overloading vs overriding** — diagram + table + code.
5. **Constructors (default/parameterized/copy + destructor)** — definitions + example code + output.
6. **Association vs Aggregation vs Composition** — table + examples (bonus question jab aaye).

**Har 15-mark answer ka formula:** `Definition (2 line) → Diagram/Table → Points explanation → Code example → Output → Conclusion line.`

---

## ❓ Important MCQs (Section A practice)

1. C++ ke father kaun hain? → **Bjarne Stroustrup**
2. C++ pehle kis naam se jana jata tha? → **"C with Classes"**
3. Default access specifier in class? → **`private`**
4. Compiler object code banata hai, executable kaun banata hai? → **Linker**
5. `true` ko cout se print karne par kya aayega? → **`1`**
6. Kaunsa loop kam se kam 1 baar chalega? → **`do-while`**
7. switch me break na lagane par kya hoga? → **Fall-through** (neeche wale cases bhi chalenge)
8. Default arguments kahan se diye jate hain? → **Right (last parameter) se**
9. Sirf return type alag hone se overloading hogi? → **Nahi** (parameters alag chahiye)
10. Constructor ka return type kya hota hai? → **Kuch nahi** (na `void`, na koi type)
11. Destructor ko overload kar sakte hain? → **Nahi**
12. Destructor object ke khatam hone par ultay order me chalte hain? → **Haan** (last object pehle)
13. Base class ka private member derived ko milta hai? → **Nahi, kabhi nahi**
14. Diamond problem kis type me aati hai? → **Hybrid / Multiple inheritance** (solution: virtual inheritance)
15. Pure virtual function ka syntax? → **`virtual void f() = 0;`**
16. Abstract class ka object ban sakta hai? → **Nahi** (pointer/reference ban sakta hai)
17. Virtual function ke bina base pointer derived object par kaunsa function chalata hai? → **Base class ka** (galat behaviour)
18. `Student::display()` me `::` ko kya kehte hain? → **Scope resolution operator**
19. `int` ka size (modern compiler)? → **4 bytes**
20. Car–Engine relationship kaisa hai? → **Composition** (mazboot has-a)

---

## 🎤 Viva ke 10 sabse common sawal (javab 1 line me)

| # | Sawal | Jawaab |
|---|---|---|
| 1 | Encapsulation vs Abstraction? | Encapsulation data band karta hai; abstraction detail chhupata hai. |
| 2 | break vs continue? | break loop khatam, continue round skip. |
| 3 | Declaration vs Definition? | Declaration = prototype (`;`); Definition = asli body (`{}`). |
| 4 | Parameter vs Argument? | Param = definition ke naam; Argument = call par bheji gayi value. |
| 5 | Constructor vs Destructor? | Constructor janm par initialize karta hai; Destructor marne par memory free karta hai. |
| 6 | Shallow vs Deep copy? | Shallow = same memory share; Deep = alag copy banti hai. |
| 7 | Overloading vs Overriding? | Overloading same class/alag params (compile time); Overriding base-derived/same signature (run time). |
| 8 | Virtual function kyon? | Base pointer se derived ka function chalane ke liye (runtime polymorphism). |
| 9 | Abstract class object kyon nahi banta? | Kyunki usme adhoora (pure virtual) function hota hai jiska base me koi matlab nahi. |
| 10 | Diamond problem ka solution? | Virtual inheritance (`virtual public Base`). |

---
**Ab exams ke liye taiyaar ho!** Samajh nahi aaye to wapas Unit file me us topic ka section padho — har topic pe code example diya hai. All the best! 🎓
