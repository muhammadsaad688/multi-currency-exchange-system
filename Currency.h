# 💱 Multi Currency Exchange System

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://YOUR-APP-NAME.streamlit.app)
[![C++](https://img.shields.io/badge/Language-C%2B%2B-blue.svg)](https://isocpp.org/)
[![Python](https://img.shields.io/badge/Python-3.12-green.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📖 Overview

The **Multi Currency Exchange System** is a full-featured currency conversion platform developed as part of the CT-260 Object-Oriented Programming course at NED University of Engineering & Technology. The system simulates a real-world financial exchange platform capable of dynamic currency conversion, live exchange rate management, and secure transaction history tracking — solving the complex problem of accurate multi-currency management using core OOP principles in C++, with a modern interactive web interface built in Python using Streamlit.

---

## 🌐 Live Demo

> **[🚀 Click here to open the live app](https://YOUR-APP-NAME.streamlit.app)**

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🔐 Role-Based Login | Separate Admin and Customer dashboards |
| 📊 Live Dashboard | Real-time stats: currencies count, total transactions, volume |
| 💰 Exchange Rates | View all currency rates relative to USD |
| 🔄 Currency Conversion | Convert any amount between any supported currencies |
| ➕ Add Currency | Admin can add new currencies with custom rates |
| ✏️ Update Rate | Admin can modify existing exchange rates |
| 🗑️ Delete Currency | Admin can remove currencies from the system |
| 📜 Transaction History | Full log of all conversions with timestamps |
| 💾 Export History | Save transaction history to history.txt |
| 🌙 Dark Professional UI | Custom dark theme, not default Streamlit look |
| 💾 JSON Persistence | Data auto-saved to JSON files between sessions |

---

## 🧠 OOP Concepts Implemented

| OOP Concept | How It's Used in This Project |
|-------------|-------------------------------|
| **Encapsulation** | `Currency` class has private `currencyCode` and `exchangeRate` with public getters/setters |
| **Inheritance** | `Admin` and `Customer` both derive from abstract base class `User` |
| **Polymorphism** | `showMenu()` is a virtual function overridden differently in `Admin` and `Customer` |
| **Abstraction** | `ExchangeOperations` is a pure abstract interface with `convertCurrency() = 0` |
| **Singleton Pattern** | `ExchangeSystem` uses a private constructor + static instance pointer for one global state |
| **Templates** | `calculateConversion<T>()` is a generic template function for type-flexible math |
| **STL Containers** | `std::vector<Currency>` and `std::vector<Transaction>` used for data storage |
| **Exception Handling** | `try/catch/throw` for invalid amounts (≤0) and unknown currency codes |
| **File I/O** | `ofstream` writes transaction history to `history.txt` |
| **Friend Function** | `displayCurrency()` accesses private members of `Currency` class |
| **Static Members** | `Transaction::totalTransactions` tracks system-wide conversion count |
| **Composition** | `ExchangeSystem` HAS-A `Currency` and HAS-A `Transaction` (via vectors) |

---

## 🗂️ UML Class Diagram

![UML Class Diagram](uml_diagram.png)

---

## ⚙️ How to Run — C++ Console Version

**Prerequisites:** g++ compiler installed

```bash
# Step 1: Navigate to project folder
cd path/to/project

# Step 2: Compile all files
g++ main.cpp Currency.cpp Transaction.cpp Admin.cpp Customer.cpp ExchangeSystem.cpp -o exchange

# Step 3: Run the program
./exchange          # Mac / Linux
.\exchange.exe      # Windows
```

---

## 🌐 How to Run — Streamlit Web App

**Prerequisites:** Python 3.12 installed

```bash
# Step 1: Navigate to project folder
cd path/to/project

# Step 2: Install dependencies
py -3.12 -m pip install streamlit

# Step 3: Run the app
py -3.12 -m streamlit run app.py

# Step 4: Open browser at
# http://localhost:8501
```

---

## 👥 Team Members

| Name | Roll Number | Contribution |
|------|-------------|--------------|
| Mangesh Kumar | CT-293 | Currency & Transaction classes, File Handling, Exception Handling |
| M. Saad Shafique | CT-292 | ExchangeSystem (Singleton), STL, Template Function |
| Hussain Ahmed | CT-286 | Admin/Customer/User classes, Inheritance, Polymorphism, main.cpp |

---

## 🎓 Course Information

| Field | Details |
|-------|---------|
| **Course** | CT-260 Object Oriented Programming |
| **Activity** | Complex Computing Activity (CCA) & Complex Computing Problem (CCP) |
| **Institution** | NED University of Engineering & Technology |
| **Department** | Computer Science & Information Technology |
| **Semester** | Spring 2026 |
| **Instructor** | — |

---

<p align="center">Made with ❤️ at NED University — CT-260 OOP Spring 2026</p>
