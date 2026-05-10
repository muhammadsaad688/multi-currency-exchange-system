#ifndef ADMIN_H
#define ADMIN_H
#include "User.h"

// Admin inherits from User
class Admin : public User {
public:
    void showMenu() override; // Polymorphism
};

#endif