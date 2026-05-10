#ifndef EXCHANGEOPERATIONS_H
#define EXCHANGEOPERATIONS_H

// Abstraction interface
class ExchangeOperations {
public:
    virtual void convertCurrency() = 0;
    virtual ~ExchangeOperations() {}
};

#endif