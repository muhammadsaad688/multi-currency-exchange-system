#include "Admin.h"
#include "ExchangeSystem.h"

void Admin::showMenu() {
    ExchangeSystem* system = ExchangeSystem::getInstance();
    int choice;
    do {
        cout << "\n========== ADMIN DASHBOARD ==========\n";
        cout << "1. View All Exchange Rates\n";
        cout << "2. Add New Currency\n";
        cout << "3. Update Existing Currency Rate\n";
        cout << "4. View Transaction History\n";
        cout << "5. Save History To File\n";
        cout << "6. Logout (Back to Main Menu)\n";
        cout << "Enter Choice: ";
        
        if (!(cin >> choice)) {
            cin.clear(); cin.ignore(10000, '\n'); continue;
        }

        switch(choice) {
            case 1: 
                system->displayCurrencies(); 
                break;
            case 2: {
                string code; double rate;
                cout << "Enter Currency Code (e.g., AUD): "; cin >> code;
                cout << "Enter Rate (relative to USD): "; cin >> rate;
                system->addCurrency(code, rate);
                break;
            }
            case 3: {
                string code; double rate;
                cout << "Enter Currency Code to Update: "; cin >> code;
                cout << "Enter New Rate: "; cin >> rate;
                system->updateCurrencyRate(code, rate);
                break;
            }
            case 4: 
                system->showTransactionHistory(); 
                break;
            case 5: 
                system->saveHistoryToFile(); 
                break;
            case 6: 
                cout << "Logging out Admin...\n"; 
                break;
            default: 
                cout << "Invalid Choice. Please try again.\n";
        }
    } while(choice != 6);
}