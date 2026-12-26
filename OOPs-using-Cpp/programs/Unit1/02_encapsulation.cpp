// Unit 1: Encapsulation (data hiding with public methods)
#include <iostream>
using namespace std;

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

int main() {
    BankAccount acc;
    acc.deposit(5000);
    acc.withdraw(1200);
    cout << "Balance: " << acc.getBalance() << endl;
    return 0;
}
