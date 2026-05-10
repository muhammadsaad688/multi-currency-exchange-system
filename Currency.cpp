#include "Currency.h"

Currency::Currency() {
    currencyCode = "";
    exchangeRate = 0;
}

Currency::Currency(string code, double rate) {
    currencyCode = code;
    exchangeRate = rate;
}

void Currency::setCurrencyCode(string code) {
    currencyCode = code;
}

void Currency::setExchangeRate(double rate) {
    exchangeRate = rate;
}

string Currency::getCurrencyCode() const {
    return currencyCode;
}

double Currency::getExchangeRate() const {
    return exchangeRate;
}

// Friend function implementation
void displayCurrency(Currency c) {
    cout << c.currencyCode << " : " << c.exchangeRate << endl;
}