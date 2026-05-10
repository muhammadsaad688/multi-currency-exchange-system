======================================================
         MULTI CURRENCY EXCHANGE SYSTEM
======================================================
Course: CT-260 Object Oriented Programming
Activity: Complex Computing Activity (CCA)
Institution: NED University of Engineering & Technology

TEAM MEMBERS (Group Contribution):
1. Mangesh Kumar - [CT-293]
2. M.Saad Shafique - [CT-292]
3. Hussain Ahmed - [CT-286]

PROBLEM DOMAIN:
This project simulates a real-world multi-currency exchange system suitable for financial sectors. It handles dynamic currency conversion, live exchange rate management, and maintains a secure transaction history, solving the complex problem of accurate multi-currency tracking.

HOW TO COMPILE & RUN (G++ Compiler):
1. Open terminal/command prompt in the project folder.
2. Run compilation command:
   g++ main.cpp Currency.cpp Transaction.cpp Admin.cpp Customer.cpp ExchangeSystem.cpp -o exchange
3. Run executable:
   ./exchange (For Mac/Linux)
   .\exchange.exe (For Windows)

IMPLEMENTED OOP FEATURES (CT-260 Rubric Mapping):
- Encapsulation: Private members in 'Currency' class with public getters/setters.
- Inheritance: 'Admin' and 'Customer' derive from base 'User' class.
- Polymorphism: showMenu() is overridden in derived classes.
- Abstraction: 'ExchangeOperations' acts as an abstract class interface.
- Static Members: 'totalTransactions' tracks system-wide conversions securely.
- Friend Function: displayCurrency() safely accesses private Currency data.
- Composition: 'ExchangeSystem' HAS-A 'Currency'.
- Templates: calculateConversion() uses generic types <T> for math flexibility.
- STL Containers: std::vector used to store currencies and transaction history.
- Exception Handling: try/catch/throw implemented for invalid inputs and negative amounts.
- File Handling: Transaction records are safely exported to 'history.txt'.
- Design Pattern: Singleton Pattern ensures only a single, unified state of exchange rates exists globally across the application.