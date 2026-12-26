<div align="center">

# Unit 2 — Introduction to C++ (Basics)

### *C++ Basics • Language Foundation — Programs ke saath*

</div>

---

> [!NOTE]
> **Syllabus line:** *Introduction to C++: history and features of C++, structure of a C++ program, compilation and execution, tokens, variables, constants, and data types. Basic input and output operations. Control structures including conditional statements, switch statements, looping statements and break and continue statements. Function declaration and definition, parameters and return values, default arguments and function overloading.*


**Is unit me kya hai?** Ye C++ language ki **neev (foundation)** hai — program likhna, compile karna, data types, input-output, if-else/loops, aur functions. Yahan se **program-based sawal** sabse zyada aate hain (Section B/C me chhota program likhne ko milta hai).

---

## 2.1 History of C++

### 📌 DEFINITION — Exam me likhne ke liye / Points (5 marks)

| Year | Kya hua |
|---|---|
| **1979 (shuruaat), 1983** | **Bjarne Stroustrup** ne **Bell Telephone Laboratories (AT&T), USA** me C++ banaya. Pehle naam tha **"C with Classes"**. |
| **1985** | Pehli book *"The C++ Programming Language"* aayi, language public hui. |
| **1989-90** | **C++ 2.0** — multiple inheritance, protected members, abstract classes add hue. |
| **1998** | **ANSI/ISO Standard C++ (C++98)** official standard bana. |
| **2011, 2014, 2017, 2020...** | Naye versions aaye — C++11, C++14, C++17, C++20 — har baar language modern hoti gayi. |

**Ek line me yaad karo:**
> [!IMPORTANT]
> *C++ ko Bjarne Stroustrup ne 1979-83 me Bell Labs me banaya. Pehle iska naam "C with Classes" tha kyunki ye C me classes jodkar banayi gayi thi.*


**Naam "C++" kyon?** C++ me `++` matlab "ek level up / increment" — matlab "C se ek kadam aage". (`++` ko C me "plus plus" yani value badhana bolte hain.)

### 💡 Easy me samajho — ratna nahi, samajhna hai
1970s me C language aayi — fast thi par **bade programs** ke liye data safe nahi tha (Unit 1 wali problem). Isliye Stroustrup ne C ke upar **OOP (class/object)** jod diya taaki dono duniya ka fayda mile: C ki speed + OOP ki safety. Isi liye C++ ko **"C ka superset"** kehte hain — jo C me likha hai, aksar wo C++ me bhi chal jata hai.

---

## 2.2 Features of C++ ⭐ (list wala sawal — 5 marks)

### 📌 Exam me likhne wale features

1. **Object-Oriented (OOP support):** Class, object, inheritance, polymorphism, encapsulation sab milete hain.
2. **Mid-level language:** Low-level (hardware se baat) aur high-level (aasan coding) dono kaam kar sakti hai — system software aur applications dono ke liye.
3. **Fast & powerful:** C ke kareeb speed hai, memory ko seedha control kar sakte hain (pointers).
4. **Case-sensitive:** `Total`, `total`, `TOTAL` teeno alag hain.
5. **Free-form syntax:** Code likhne ka style flexible hai (spaces/newlines se farak nahi padta, sirf `;` important hai).
6. **Compiled language:** Pehle machine code me compile hota hai, isliye fast chalta hai.
7. **Rich library support:** Standard library (iostream, cmath, string, vector...) pehle se milti hai.
8. **Function & operator overloading:** Ek hi naam ke functions / operators alag kaam ke liye use ho sakte hain.
9. **User-defined data types:** `class`, `struct`, `enum`, `union` se apne khud ke types bana sakte hain.
10. **Multiple paradigms:** Sirf OOP nahi — procedural (C jaisa) aur generic (templates) style bhi likh sakte hain.
11. **Dynamic memory allocation:** `new` aur `delete` se program chalte time (runtime) memory le sakte hain.
12. **Portable:** Ek OS ke liye likha code dusre OS par bhi (thode changes ke saath) chal jata hai.

> [!TIP]
> **Exam tip:** 5 marks me upar wale **6-8 features + 1 line each** likho. Zyada lamba ratna mat, points yaad rakho.


---

## 2.3 Structure of a C++ Program ⭐ (diagram wala sawal)

Har C++ program ke **4 hisse** hote hain:

```mermaid
flowchart TD
    A["1. Preprocessor Directive<br/>#include ..."] --> B["2. Namespace / using namespace std;"]
    B --> C["3. main() function<br/>program yahan se shuru hota hai"]
    C --> D["4. Statements / Body<br/>{ ... return 0; }"]
```

### 🧑‍💻 Code — Sabse chhota sahi program

```cpp
#include <iostream>     // 1. Preprocessor: header file jodo (input-output ke liye)
using namespace std;    // 2. Namespace: std ke naam (cin/cout) seedha use kar sakte ho

int main() {            // 3. main() — program yahi se start hota hai
    cout << "Hello, C++!";   // 4. Statement ( ; se khatam hota hai)
    return 0;           // program successfully khatam
}                       // 4. Body close
```

**Output:**
```
Hello, C++!
```

### Har hisse ka matlab

| Hissa | Kaam | Exam line |
|---|---|---|
| `#include <iostream>` | **Preprocessor directive.** Compile hone se pehle "iostream" file ka content program me daal deta hai. `iostream` = input/output stream (cin/cout ke liye). | `#` se shuru hota hai, compiler se pehle processor (preprocessor) ise handle karta hai. |
| `using namespace std;` | `std` namespace ke naam (`cout`, `cin`) bina `std::` likhe use kar sakte ho. | `std` = standard library namespace. |
| `int main()` | Program ka **entry point**. Har program me **ek hi** `main()` hota hai, bina main ke program start nahi hota. | `int` matlab ye number (0) wapas deta hai — 0 ka matlab "sab sahi chala". |
| `{ ... }` | Block — statements ka group. | |
| `return 0;` | Operating system ko batata hai ki program sahi se khatam hua. | |
| `;` | **Statement terminator.** Bina `;` ke line khatam nahi hoti — sabse common error yehi hai. | |

> [!TIP]
> **Exam me agar "structure of C++ program" aaye to ye diagram + upar wali table + hello world program likhna — full marks pakke.**


---

## 2.4 Compilation and Execution ⭐ (command + diagram wala sawal)

Program likhne se chalne tak ka safar:

```mermaid
flowchart LR
    A["1. Source Code<br/>program.cpp<br/>(insaan ki bhasha)"] --> B["2. Compiler<br/>preprocess → compile<br/>(machine code .o)"]
    B --> C["3. Linker<br/>saare object + library<br/>jodta hai → .exe"]
    C --> D["4. Loader<br/>program ko memory<br/>me bharata hai"]
    D --> E["5. Execution<br/>CPU program<br/>chalata hai → Output"]
```

### Har step easy me

| Step | Kya hota hai |
|---|---|
| **1. Writing (Editor)** | Tum `.cpp` file me code likhte ho (notepad/VS Code). Ise **source code** kehte hain — computer ise seedha nahi samajhta. |
| **2. Compilation (Compiler)** | Compiler code ko check karke **machine code (0 aur 1)** me badalta hai. Agar syntax error hai to yahi pakda jata hai. Pehle preprocessor `#include` wali files jodta hai. |
| **3. Linking (Linker)** | Tumhara code + library functions (jaise `cout` ka andar ka code) ko jodkar ek **executable file** (Windows me `.exe`) banata hai. |
| **4. Loading (Loader)** | Jab tum program chalate ho, loader executable ko RAM (memory) me bhar deta hai. |
| **5. Execution (CPU)** | CPU RAM se instructions ek-ek karke chalata hai — tumhe output dikhta hai. |

### Terminal commands (lab me yehi use hota hai)

```bash
g++ program.cpp -o program     # compile + link → executable 'program' bana
./program                      # run karo (Linux) / program.exe (Windows)
```

> [!TIP]
> **Yaad karo order:** **Source → Compiler → Object code → Linker → Executable → Loader → Memory → CPU Execution.**


---

## 2.5 Tokens ⭐ (Section A me 1-mark pakka)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **token** is the **smallest meaningful unit** of a C++ program — the building blocks of the language. The compiler breaks the program into tokens and analyzes them.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Jaise vaaky ko todne se words milte hain ("Ram school gaya" → Ram / school / gaya), waise program ko todne se tokens milte hain.

**Example line lo:**
```cpp
int total = 500;
```
Iske tokens: `int` (keyword) | `total` (identifier) | `=` (operator) | `500` (literal/constant) | `;` (punctuator)

### C++ ke 5 tarah ke tokens

| # | Token Type | Matlab | Example |
|---|---|---|---|
| 1 | **Keywords** | Language ke **reserved words**, jin ka matlab pehle se fix hota hai. Tum inko variable naam ke liye use **nahi** kar sakte. | `int, float, if, else, for, while, class, return, void` |
| 2 | **Identifiers** | Tumhare diye hue **naam** — variable, function, class ke naam. | `total, student, marks, display` |
| 3 | **Literals (Constants)** | Fixed values jo code me seedha likhi hain. | `500, 3.14, 'A', "Hello", true` |
| 4 | **Operators** | Kaam karne wale symbols. | `+ - * / % = == < > && ++` |
| 5 | **Punctuators** | Alag karne wale symbols. | `; , ( ) { } [ ] : .` |

### Identifier ke rules (ye bhi MCQ me aata hai)
- Letter, digit ya `_` (underscore) se banta hai — **pehla character letter ya `_` hona chahiye**, digit se shuru nahi ho sakta (`2marks` ❌, `marks2` ✅).
- Beech me space nahi ho sakta (`my marks` ❌, `my_marks` ✅).
- Keyword ko identifier ke roop me use nahi kar sakte (`int` naam ka variable nahi banega ❌).
- C++ **case-sensitive** hai: `Marks` aur `marks` alag hain.

---

## 2.6 Variables ⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **variable** is a named memory location used to store a value that can change during program execution. It has a name, a data type, a value and a memory address.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Variable = **naam wala dabba (box)** jisme value pada hai. Naam se dabba pehchante ho, andar jo rakha hai wo tum badal sakte ho.

```
   int marks = 85;
   ┌─────────────┐
   │  marks      │  <- naam (identifier)
   │  85         │  <- value (badal sakti hai)
   │  (address)  │  <- memory me jagah
   └─────────────┘
      data type: int
```

### Declaration, Initialization, Assignment — fark samjho

```cpp
int marks;          // Declaration: dabba banaya, naam + type diya (value garbage)
int roll = 101;     // Initialization: dabba banaya + shuru me hi value daali
marks = 90;         // Assignment: pehle se bane dabbe me nayi value daali
```

| Term | Matlab |
|---|---|
| **Declaration** | Variable ka naam aur type batana (`int marks;`) |
| **Initialization** | Declaration ke time hi value dena (`int marks = 85;`) |
| **Assignment** | Baad me value badalna (`marks = 90;`) |

---

## 2.7 Constants

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **constant** is a named memory location whose value **cannot be changed** once initialized. In C++, constants are created using the `const` keyword or by writing literal values directly.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Variable wala dabba hai jisme **taala laga hai** — value ek baar daali, phir badal nahi sakte. `PI = 3.14` jaisi fixed values ke liye use hota hai.

```cpp
const int MAX_MARKS = 100;   // constant
// MAX_MARKS = 120;          // ERROR! const ki value change nahi hoti
```

**Constants ke types:** numeric (`500`), character (`'A'`), string (`"MCA"`), boolean (`true/false`).

| Variable | Constant |
|---|---|
| Value badal sakti hai | Value fix hoti hai |
| `int marks = 85; marks = 90;` ✅ | `const int MAX = 100; MAX = 120;` ❌ Error |

---

## 2.8 Data Types ⭐⭐ (table wala sawal)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **data type** specifies the type of data a variable can hold and the operations that can be performed on it. It tells the compiler how much memory to allocate and how to interpret the value.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Jaise dabbe par likha hota hai "ye dabba paani ke liye hai, ye aata ke liye" — waise hi data type compiler ko batata hai is dabbe me kya ayega (number? letter?) aur kitni jagah chahiye.

```mermaid
flowchart TD
    DT["Data Types"] --> B["Built-in<br/>(pehle se mile hue)"]
    DT --> D["Derived<br/>(built-in se bane)"]
    DT --> U["User-defined<br/>(khud ke banaye)"]
    B --> B1["int, float, double<br/>char, bool, void"]
    D --> D1["array, pointer<br/>reference"]
    U --> U1["class, struct<br/>enum, union"]
```

### Table — Built-in data types (main types)

| Data Type | Kya store karta hai | Size (aam compiler) | Range / Example |
|---|---|---|---|
| `int` | Integer (bina decimal number) | 4 bytes | `-2,147,483,648` to `2,147,483,647` |
| `char` | Single character | 1 byte | `'A', 'a', '5'` |
| `float` | Decimal number (chhota) | 4 bytes | `85.5f` |
| `double` | Decimal number (bada/zyada sahi) | 8 bytes | `7500.75` |
| `bool` | True / False | 1 byte | `true` (=1), `false` (=0) |
| `void` | Koi value nahi (khaali) | — | functions ke return type me |

### Type modifiers (int/float ke aage lagne wale words)

`short`, `long`, `long long`, `signed`, `unsigned` — ye type ka size/range badalte hain.

| Modifier ke saath | Example |
|---|---|
| `short int` | chhota integer |
| `long int` | bada integer |
| `unsigned int` | sirf positive numbers (0 se upar) |
| `long double` | bahut bada decimal |

### Derived & User-defined data types

| Type | Matlab | Example |
|---|---|---|
| **Array** | Ek hi type ki kayi values ek saath | `int marks[5];` |
| **Pointer** | Dusre variable ka address rakhta hai | `int* p;` |
| **Reference** | Variable ka dusra naam (alias) | `int& ref = marks;` |
| **Struct / Class** | Khud ka banaya type (data + functions) | `class Student {...};` |
| **Enum** | Fixed choices wali list | `enum Day {Mon, Tue, Wed};` |
| **Union** | Ek time par sirf ek value | `union Data {int i; float f;};` |

### 🧑‍💻 Code — Variables, Constants, Data Types ek saath

Poora code: [`programs/Unit2/01_structure_and_types.cpp`](programs/Unit2/01_structure_and_types.cpp)

```cpp
#include <iostream>
using namespace std;

int main() {
    int roll = 101;                 // variable (integer)
    char grade = 'A';               // variable (character)
    float percentage = 85.5;        // variable (decimal)
    double salary = 7500.75;        // variable (big decimal)
    bool passed = true;             // variable (true/false)

    const int MAX_MARKS = 100;      // constant: value cannot change

    cout << "Roll = " << roll << endl;
    cout << "Grade = " << grade << endl;
    cout << "Percentage = " << percentage << endl;
    cout << "Salary = " << salary << endl;
    cout << "Passed = " << passed << endl;
    cout << "Max Marks (constant) = " << MAX_MARKS << endl;
    return 0;
}
```

**Output:**
```
Roll = 101
Grade = A
Percentage = 85.5
Salary = 7500.75
Passed = 1
Max Marks (constant) = 100
```

> [!TIP]
> **Dhyaan do:** `bool passed = true` print karne par `1` aaya — kyunki `cout` bool ko number (1/0) ki tarah dikhata hai. Ye MCQ me aata hai!


---

## 2.9 Basic Input / Output Operations ⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> Input operation takes data from the user, and output operation displays results on the screen, using the standard streams of C++ (`cin` for input, `cout` for output) defined in the `iostream` header file.


| Tool | Kaam | Symbol | Example |
|---|---|---|---|
| `cin` | **Input** — keyboard se data lena | `>>` (arrow andar ki taraf) | `cin >> age;` |
| `cout` | **Output** — screen par dikhana | `<<` (arrow bahar ki taraf) | `cout << age;` |
| `endl` | Nayi line + flush | — | `cout << "Hi" << endl;` |
| `\n` | Sirf nayi line | — | `cout << "Hi\n";` |

**Yaad karne ka trick:** `>>` matlab data **andar aa raha** hai (tumhare keyboard se program ke andar). `<<` matlab data **bahar ja raha** hai (program se screen par).

### 🧑‍💻 Code — Input + output + manipulators

Poora code: [`programs/Unit2/02_io_manipulators.cpp`](programs/Unit2/02_io_manipulators.cpp)

```cpp
#include <iostream>
#include <iomanip>      // for setw, setprecision, fixed
using namespace std;

int main() {
    string name; int age; double marks;

    cout << "Enter name: ";  cin >> name;
    cout << "Enter age: ";   cin >> age;
    cout << "Enter marks: "; cin >> marks;

    cout << "\n--- Result ---" << endl;
    cout << "Name : " << setw(10) << name << endl;
    cout << "Age  : " << setw(10) << age << endl;
    cout << "Marks: " << fixed << setprecision(2) << marks << endl;
    return 0;
}
```
Input diya: `Amit`, `20`, `85.567` → **Output:**
```
Enter name: Enter age: Enter marks:
--- Result ---
Name :       Amit
Age  :         20
Marks: 85.57
```

### Output manipulators (Section A/B ke 1-2 sawal pakke)

| Manipulator | Kaam | Example |
|---|---|---|
| `setw(n)` | Agli value ko n width ki jagah me dikhao | `setw(10)` |
| `setprecision(n)` | Decimal ke baad n digits | `setprecision(2)` → `85.57` |
| `fixed` | Hamesha fixed decimal points dikhao | `fixed << setprecision(2)` |
| `endl` | Line break + buffer saaf karo | `<< endl` |
| `left` / `right` | Text ko left/right align karo | `<< left` |

---

## 2.10 Control Structures ⭐⭐

Program me flow decide karne ko **control structures** kehte hain. 3 tarah ke hote hain: **Sequential** (ek ke baad ek), **Decision (Conditional)** (if/else/switch — chuno), **Looping** (baar-baar chalao).

```mermaid
flowchart TD
    CS["Control Structures"] --> S["Sequential<br/>upar se neeche<br/>ek-ek line"]
    CS --> D["Conditional / Decision<br/>if, if-else, switch<br/>(choose karo)"]
    CS --> L["Looping<br/>for, while, do-while<br/>(repeat karo)"]
```

### 2.10.1 if, if-else, if-else-if Ladder

Flow: condition true → uska block; false → else ka block.

```mermaid
flowchart TD
    A["Start"] --> B{"Condition<br/>true?"}
    B -- "Haan" --> C["if ka block chalao"]
    B -- "Nahi" --> D["else ka block chalao"]
    C --> E["End"]
    D --> E
```

```cpp
int marks = 85;
if (marks >= 90)      cout << "Grade A+";
else if (marks >= 75) cout << "Grade A";   // ye wala chalega (85 >= 75)
else if (marks >= 60) cout << "Grade B";
else                  cout << "Grade C";
```
**Output:** `Grade A`

**Rules yaad karo:**
- `else` ke saath condition nahi hoti.
- `else if` ladder me upar se neeche check hota hai — pehli true condition wala block chalega, baaki skip.
- Condition `( )` ke andar aati hai, block `{ }` ke andar.

### 2.10.2 switch Statement ⭐ (break wala sawal aksar aata hai)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> `switch` is a multi-way decision statement that selects one block of code to execute based on the value of an expression, matching it against a list of constant cases. A `break` statement is used to exit the switch after a case is executed; `default` handles the case when no match is found.


```cpp
int day = 3;
switch (day) {
    case 1: cout << "Monday";    break;
    case 2: cout << "Tuesday";   break;
    case 3: cout << "Wednesday"; break;   // ye chalega, fir break -> switch khatam
    default: cout << "Invalid day";       // koi match na ho to ye
}
```
**Output:** `Wednesday`

**switch ke rules (MCQ points):**
1. Har `case` ke baad **`break` zaroori hai** — nahi to wo neeche wale saare cases bhi chal jayenge (use **fall-through** kehte hain).
2. `case` ki value **constant** honi chahiye (variable nahi chalega), aur duplicate case nahi ho sakte.
3. `default` optional hai — koi match na mile to ye chalta hai.

### 2.10.3 Looping Statements — for, while, do-while ⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> Looping statements execute a block of code **repeatedly** until a condition becomes false. C++ provides `for`, `while` and `do-while` loops.


```mermaid
flowchart LR
    subgraph FOR["for loop"]
        F1["Initialization"] --> F2{"Condition?"}
        F2 -- true --> F3["Body chalao"] --> F4["Update<br/>(i++)"] --> F2
        F2 -- false --> F5["Loop band"]
    end
```

```cpp
// for loop:  "kitni baar chalega pata hai" -> table 1..5
for (int i = 1; i <= 5; i++) {
    cout << i << " ";
}   // Output: 1 2 3 4 5

// while loop: "jab tak condition true" -> chalao (condition pehle check)
int n = 5;
while (n >= 1) {
    cout << n << " ";
    n--;                    // n-- zaroori hai, nahi to infinite loop!
}   // Output: 5 4 3 2 1

// do-while loop: pehle ek baar chalao, phir condition check karo
int m = 1;
do {
    cout << m << " ";
    m++;
} while (m <= 3);   // Output: 1 2 3
```

### Table ⭐ — for vs while vs do-while (difference wala sawal)

> [!IMPORTANT]
> ⭐ **`do-while` wali line sabse zyada poochi jati hai — pakka yaad rakho!**

| Basis | `for` loop | `while` loop | `do-while` loop |
|---|---|---|---|
| **Kahan use?** | Jab iterations (baaar ki sankhya) pehle se pata ho | Jab condition par depend ho, count pehle se na pata ho | Jab body **kam se kam ek baar** chalani ho |
| **Structure** | `for (init; condition; update)` ek hi line me | Sirf condition `( )` me | Condition end me `while(...)` |
| **Condition check** | Har iteration se **pehle** | Har iteration se **pehle** | Har iteration ke **baad** |
| **Kam se kam kitni baar chalega?** | 0 baar (condition pehle se false ho to) | 0 baar | **1 baar** (chahe condition false ho) ⭐ |
| **Example** | `for (i=1; i<=10; i++)` | `while (n != 0)` | `do {...} while (choice != 0);` (menu program) |

> [!TIP]
> **Sabse important line:** `do-while` me body pehle chalti hai, condition baad me check hoti hai — isliye kam se kam **1 baar** to chalega hi. Baaki dono me 0 baar bhi chal sakta hai.


### 2.10.4 break aur continue ⭐

```cpp
for (int i = 1; i <= 10; i++) {
    if (i == 5) continue;   // i=5 ko SKIP karo, agle iteration par jao
    if (i > 8) break;       // loop hi KHATAM karo
    cout << i << " ";
}
// Output: 1 2 3 4 6 7 8
```

| | `break` | `continue` |
|---|---|---|
| **Kaam** | Loop/switch **wahi khatam** kar deta hai | Sirf **current iteration skip** karta hai, loop agle round se chalta hai |
| **Example** | Search me number mil gaya → loop band | 5 ko print nahi karna, baaki print karna hai |
| **Output** | `1 2 3 4` (5 par ruk jayega) | `1 2 3 4 6 7 8 9 10` (5 skip, baaki chale) |

### 🧑‍💻 Poora code — control structures ek saath

Poora code: [`programs/Unit2/03_control_structures.cpp`](programs/Unit2/03_control_structures.cpp) — if-else ladder, switch, loop + break/continue. Output:
```
Grade A
Wednesday
Numbers 1 to 10 (skip 5, stop after 8): 1 2 3 4 6 7 8
```

---

## 2.11 Functions ⭐⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **function** is a block of reusable code that performs a specific task. It takes input (parameters), processes it, and optionally returns a result. Functions make a program modular, reusable and easy to debug.


### 💡 Easy me samajho — ratna nahi, samajhna hai
Function = **ready-made kaam wala dabba**. Jaise `add()` ek dabba hai: andar 2 numbers daalo, bahar answer aata hai. Har baar jod ka code likhne ki zaroorat nahi — ek baar banao, hazaar baar use karo.

```mermaid
flowchart LR
    Caller["Calling code<br/>(main)"] -- "arguments bhejo<br/>add(10, 20)" --> Func["Function<br/>add(a, b)<br/>{ return a+b; }"]
    Func -- "return value wapas<br/>30" --> Caller
```

### Function Declaration vs Definition ⭐ (table pakka aata hai)

| Basis | Function Declaration (Prototype) | Function Definition |
|---|---|---|
| **Matlab** | Sirf **bataya** hai function hai — naam, parameters, return type | Function ka **asar asal code (body)** likha hai `{ ... }` |
| **Syntax** | `int add(int, int);` ( `;` se khatam) | `int add(int a, int b) { return a+b; }` |
| **Kab likhte hain?** | Agar function ko call karne se **pehle** define nahi kiya hai | Kahin bhi likh sakte ho, bas call se pehle hona chahiye (ya declaration pehle) |
| **Example line** | "Compiler, is naam ka function aage milega, tension mat lo" | Asli kaam yahan hota hai |

### Parameters aur Return Values

```cpp
int add(int a, int b) {   // a, b = PARAMETERS (function ke andar ke naam)
    return a + b;         // RETURN VALUE = 30 wapas bhejta hai
}

int main() {
    int result = add(10, 20);   // 10, 20 = ARGUMENTS (bheji gayi values)
    // result = 30
}
```

```mermaid
flowchart LR
    A["Arguments<br/>add(10, 20)<br/>(bheji gayi values)"] --> B["Parameters<br/>a = 10, b = 20<br/>(function ke andar)"]
    B --> C["return a+b<br/>= 30 wapas"]
```

| Term | Matlab |
|---|---|
| **Parameter** | Function definition me likhe gaye naam (`int a, int b`) |
| **Argument** | Function call karte time bheji gayi asal value (`10, 20`) |
| **Return value** | Function jo result wapas bhejta hai (`return`) |
| **return type** | Wapas kya ayega — `int`, `double`, ya kuch nahi (`void`) |

> [!NOTE]
> **`void` matlab "kuch wapas nahi aayega"** — jaise `void greet()` sirf print karta hai, number wapas nahi deta.


### 2.11.1 Default Arguments ⭐

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> A **default argument** is a value given to a function parameter in the declaration, which is used automatically if the caller does not pass any value for that parameter.


#### 💡 Easy me samajho
Function me ek "default setting" de di. User value de to wo use hogi, na de to default wali chalegi. Jaise ATM PIN — try nahi kiya to default... thik hai, example se samjho:

```cpp
void greet(string name = "Student");   // default argument: "Student"

greet();           // koi value nahi di -> "Hello, Student!"
greet("Rahul");    // value di -> "Hello, Rahul!"
```

**Default argument ke rules (MCQ points):**
1. **Default arguments hamesha right side (end) se dena shuru hote hain.** ❌ `void f(int a = 5, int b)` galat hai. ✅ `void f(int a, int b = 5)` sahi hai.
2. Default value declaration (prototype) me **ek hi baar** di jati hai.
3. Agar caller value de de to **default ignore** ho jati hai.

### 2.11.2 Function Overloading ⭐ (Unit 3 me polymorphism ke saath dobara aayega)

### 📌 DEFINITION — Exam me likhne ke liye
> [!IMPORTANT]
> **Function overloading** means defining **two or more functions with the same name** in the same scope, but with **different parameters** (different number of arguments or different types). The compiler selects the correct function based on the arguments passed.


#### 💡 Easy me samajho
Ek naam, kayi kaam — bas parameter dekh kar compiler samajh jayega kaunsa wala chalana hai. Jaise "add" naam se tum numbers bhi jod sakte ho, decimal bhi, teeno numbers bhi.

```cpp
int multiply(int a, int b) { return a * b; }           // 2 int
double multiply(double a, double b) { return a * b; }  // 2 double — naam same, type alag

multiply(4, 5);      // int wala chalega -> 20
multiply(2.5, 4.0);  // double wala chalega -> 10
```

```
                 multiply()
                     │
          ┌──────────┴──────────┐
     arguments (int,int)    arguments (double,double)
          ▼                      ▼
     int multiply()         double multiply()
          │                      │
        20 wapas              10 wapas
```

> [!NOTE]
> **Important:** Sirf **return type** alag hone se overloading **nahi** hoti — parameters (number/type) alag hone chahiye. `int f()` aur `double f()` same parameters ke saath overload nahi honge.


### 🧑‍💻 Poora code — declaration, definition, default args, overloading

Poora code: [`programs/Unit2/04_functions.cpp`](programs/Unit2/04_functions.cpp) — output:
```
add(10,20) = 30
Hello, Student!
Hello, Rahul!
multiply(int)    = 20
multiply(double) = 10
```

---

## ✅ Unit 2 — Revision Points

1. C++ = Bjarne Stroustrup, Bell Labs, 1979-83, pehle naam "C with Classes".
2. Program structure: `#include` → `using namespace std;` → `main()` → statements → `return 0;`
3. Compilation flow: Source → Compiler → Object code → Linker → Executable → Loader → Execution.
4. Tokens (5): keywords, identifiers, literals, operators, punctuators. Identifier digit se shuru nahi hota.
5. Variable = badal sakta hai, Constant (`const`) = nahi badal sakta.
6. Data types: `int` (4B), `char` (1B), `float` (4B), `double` (8B), `bool` (1B), `void` (khaali).
7. `cin >>` input, `cout <<` output, `endl` nayi line. `setw` width, `setprecision` decimal digits.
8. `if-else` / `else-if ladder`, `switch` me `break` zaroori (fall-through rokne ke liye).
9. `do-while` kam se kam 1 baar chalta hai; baaki loops 0 baar bhi chal sakte hain.
10. `break` = loop khatam, `continue` = is round ko skip karke agla round.
11. Function declaration = prototype (`;`), definition = body (`{}`).
12. Default arguments hamesha right se; overloading = same naam, alag parameters (sirf return type se nahi hota).

**Aage:** Unit 3 me class/code ka asal khel — constructors, inheritance, polymorphism → [`Unit-3-Classes-Inheritance-Polymorphism.md`](Unit-3-Classes-Inheritance-Polymorphism.md)
