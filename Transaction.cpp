#include "Transaction.h"
#include <sstream>

// Initialize static member
int Transaction::totalTransactions = 0;

Transaction::Transaction() {
    fromCurrency = "";
    toCurrency = "";
    amount = 0;
    convertedAmount = 0;
}

Transaction::Transaction(string from, string to, double amt, double converted) {
    fromCurrency = from;
    toCurrency = to;
    amount = amt;
    convertedAmount = converted;
    totalTransactions++; // Increment on every new transaction
}

void Transaction::displayTransaction() const {
    cout << amount << " " << fromCurrency << " -> " 
         << convertedAmount << " " << toCurrency << endl;
}

string Transaction::getTransactionData() const {
    stringstream ss;
    ss << amount << " " << fromCurrency << " -> " 
       << convertedAmount << " " << toCurrency;
    return ss.str();
}