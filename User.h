#ifndef USER_H
#define USER_H
#include <iostream>
#include <string>

using namespace std;

// Base Class demonstrating Inheritance and Polymorphism
class User {
protected:
    string userName;

public:
    // Pure virtual function making this an abstract class
    virtual void showMenu() = 0; 
    virtual ~User() {}
};

#endif