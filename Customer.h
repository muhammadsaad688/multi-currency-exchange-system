#ifndef CUSTOMER_H
#define CUSTOMER_H
#include "User.h"

// Customer inherits from User
class Customer : public User {
public:
    void showMenu() override; // Polymorphism
};

#endif