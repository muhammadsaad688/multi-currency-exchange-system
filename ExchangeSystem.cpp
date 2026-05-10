#include "ExchangeSystem.h"

// --- DESIGN PATTERN: SINGLETON INITIALIZATION ---
ExchangeSystem* ExchangeSystem::instance = nullptr;

ExchangeSystem::ExchangeSystem() {}

ExchangeSystem* ExchangeSystem::getInstance() {
    if(instance == nullptr) {
        instance = new ExchangeSystem();
    }
    return instance;
}

void ExchangeSystem::loadDefaultCurrencies() {
    addCurrency("USD", 1);
    addCurrency("PKR", 280); // Updated to more realistic recent rate
    addCurrency("EUR", 0.92);
    addCurrency("AED", 3.67);
    addCurrency("GBP", 0.79);
    addCurrency("SAR", 3.75);
}

void ExchangeSystem::addCurrency(string code, double rate) {
    currencies.push_back(Currency(code, rate));
    cout << "Currency Added Successfully.\n";
}

void ExchangeSystem::displayCurrencies() {
    cout << "\n========== AVAILABLE CURRENCIES ==========\n";
    for(size_t i = 0; i < currencies.size(); i++) {
        displayCurrency(currencies[i]); // Using Friend Function
    }
}

void ExchangeSystem::updateCurrencyRate(string code, double newRate) {
    bool found = false;
    for(size_t i = 0; i < currencies.size(); i++) {
        if(currencies[i].getCurrencyCode() == code) {
            currencies[i].setExchangeRate(newRate);
            found = true;
            cout << "Rate Updated Successfully.\n";
        }
    }
    if(!found) {
        cout << "Error: Currency Not Found.\n";
    }
}

void ExchangeSystem::convertCurrency() {
    string fromCurrency, toCurrency;
    double amount;

    try {
        cout << "Enter Source Currency Code (e.g., USD): ";
        cin >> fromCurrency;
        cout << "Enter Target Currency Code (e.g., PKR): ";
        cin >> toCurrency;
        cout << "Enter Amount: ";
        cin >> amount;

        // Exception Handling: Check for negative values
        if(amount <= 0) {
            throw invalid_argument("Amount must be a positive number.");
        }

        double sourceRate = 0;
        double targetRate = 0;

        for(size_t i = 0; i < currencies.size(); i++) {
            if(currencies[i].getCurrencyCode() == fromCurrency) {
                sourceRate = currencies[i].getExchangeRate();
            }
            if(currencies[i].getCurrencyCode() == toCurrency) {
                targetRate = currencies[i].getExchangeRate();
            }
        }

        // Exception Handling: Check for invalid codes
        if(sourceRate == 0 || targetRate == 0) {
            throw runtime_error("Invalid currency code entered.");
        }

        // Using Template Function
        double result = calculateConversion(amount, targetRate, sourceRate);
        
        cout << "Converted Amount = " << result << " " << toCurrency << "\n";
        
        // Save to transaction history
        transactionHistory.push_back(Transaction(fromCurrency, toCurrency, amount, result));
    }
    catch(exception &e) {
        cout << "Error: " << e.what() << "\n";
    }
}

void ExchangeSystem::showTransactionHistory() {
    cout << "\n========== TRANSACTION HISTORY ==========\n";
    for(size_t i = 0; i < transactionHistory.size(); i++) {
        transactionHistory[i].displayTransaction();
    }
    cout << "Total Transactions Processed: " << Transaction::totalTransactions << "\n";
}

void ExchangeSystem::saveHistoryToFile() {
    ofstream file("history.txt");
    if(!file) {
        cout << "File Opening Error.\n";
        return;
    }
    file << "--- SYSTEM TRANSACTION HISTORY ---\n";
    for(size_t i = 0; i < transactionHistory.size(); i++) {
        file << transactionHistory[i].getTransactionData() << "\n";
    }
    file.close();
    cout << "History Saved Successfully to history.txt.\n";
}