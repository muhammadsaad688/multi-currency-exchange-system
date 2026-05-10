#ifndef CURRENCY_H
#define CURRENCY_H
#include <iostream>
#include <string>

using namespace std;

class Currency {
private:
    // Encapsulation: Keeping data secure
    string currencyCode;
    double exchangeRate;

public:
    Currency();
    Currency(string code, double rate);
    
    void setCurrencyCode(string code);
    void setExchangeRate(double rate);
    
    string getCurrencyCode() const;
    double getExchangeRate() const;
    
    // Friend Function: Allowed to access private members
    friend void displayCurrency(Currency c);
};

#endif