#include "Customer.h"
#include "ExchangeSystem.h"

void Customer::showMenu() {
    ExchangeSystem* system = ExchangeSystem::getInstance();
    int choice;
    do {
        cout << "\n========== CUSTOMER DASHBOARD ==========\n";
        cout << "1. View Exchange Rates\n";
        cout << "2. Convert Currency\n";
        cout << "3. View My Transaction History\n";
        cout << "4. Logout (Back to Main Menu)\n";
        cout << "Enter Choice: ";
        
        if (!(cin >> choice)) {
            cin.clear(); cin.ignore(10000, '\n'); continue;
        }

        switch(choice) {
            case 1: 
                system->displayCurrencies(); 
                break;
            case 2: 
                system->convertCurrency(); 
                break;
            case 3: 
                system->showTransactionHistory(); 
                break;
            case 4: 
                cout << "Logging out Customer...\n"; 
                break;
            default: 
                cout << "Invalid Choice. Please try again.\n";
        }
    } while(choice != 4);
}