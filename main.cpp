#include <iostream>
#include "ExchangeSystem.h"
#include "Admin.h"
#include "Customer.h"

using namespace std;

int main() {
    // System Initialization
    ExchangeSystem* system = ExchangeSystem::getInstance();
    system->loadDefaultCurrencies();
    
    Admin admin;
    Customer customer;
    int role;
    
    do {
        cout << "\n=======================================\n";
        cout << "    MULTI CURRENCY EXCHANGE SYSTEM     \n";
        cout << "=======================================\n";
        cout << "Login As:\n";
        cout << "1. Admin\n";
        cout << "2. Customer\n";
        cout << "3. Exit System\n";
        cout << "Choice: ";
        
        if (!(cin >> role)) {
            cout << "Invalid input. Please enter a number.\n";
            cin.clear();
            cin.ignore(10000, '\n');
            continue;
        }

        if (role == 1) {
            admin.showMenu(); // Goes directly into Admin Loop
        } else if (role == 2) {
            customer.showMenu(); // Goes directly into Customer Loop
        } else if (role == 3) {
            cout << "Program Exiting... Khuda Hafiz!\n";
        } else {
            cout << "Invalid Choice. Try again.\n";
        }
    } while(role != 3);
    
    return 0;
}