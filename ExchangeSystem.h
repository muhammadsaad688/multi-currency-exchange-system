#ifndef EXCHANGESYSTEM_H
#define EXCHANGESYSTEM_H

#include <iostream>
#include <vector>
#include <fstream>
#include <stdexcept>
#include <string>
#include "Currency.h"
#include "Transaction.h"
#include "ExchangeOperations.h"

using namespace std;

// Inherits abstraction interface
class ExchangeSystem : public ExchangeOperations {
private:
    // STL Vectors (Composition/Aggregation)
    vector<Currency> currencies;
    vector<Transaction> transactionHistory;
    
    // --- DESIGN PATTERN: SINGLETON ---
    // 1. Private static instance pointer ensures only one instance can exist.
    static ExchangeSystem* instance;
    
    // 2. Private constructor prevents direct instantiation from outside.
    ExchangeSystem();

public:
    // 3. Public static method provides global access to the single instance.
    static ExchangeSystem* getInstance();
    
    void loadDefaultCurrencies();
    void addCurrency(string code, double rate);
    void displayCurrencies();
    void updateCurrencyRate(string code, double newRate);
    
    void convertCurrency() override; // From ExchangeOperations
    void showTransactionHistory();
    void saveHistoryToFile();
    
    // --- TEMPLATE FUNCTION ---
    // Calculates conversion regardless of the numeric data type
    template <typename T>
    T calculateConversion(T amount, T targetRate, T sourceRate) {
        return amount * (targetRate / sourceRate);
    }
};

#endif