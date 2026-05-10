#ifndef TRANSACTION_H
#define TRANSACTION_H
#include <iostream>
#include <string>

using namespace std;

class Transaction {
private:
    string fromCurrency;
    string toCurrency;
    double amount;
    double convertedAmount;

public:
    // Static Member: Tracks total transactions across the entire system
    static int totalTransactions;
    
    Transaction();
    Transaction(string from, string to, double amt, double converted);
    
    void displayTransaction() const;
    string getTransactionData() const;
};

#endif