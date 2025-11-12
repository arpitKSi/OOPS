// ====================================================================
// 🌟 OBJECT-ORIENTED PROGRAMMING IN C++ (Clean, Corrected Version)
// ====================================================================

#include <iostream>
#include <string>
using namespace std;

// --------------------------------------------------------------------
// 1. CLASSES AND OBJECTS
// --------------------------------------------------------------------
class Demo {
    // Minimal empty class
};

// Class with attributes and methods
class Employee {
public:
    string name;
    int age;

    // Constructor
    Employee(string nm, int ag) {
        name = nm;
        age = ag;
    }

    void display() const {
        cout << "Name: " << name << ", Age: " << age << endl;
    }
};

// --------------------------------------------------------------------
// 2. CLASS ATTRIBUTES, STATIC METHODS, INSTANCE METHODS
// --------------------------------------------------------------------
class Product {
public:
    static float taxRate;  // static = class attribute
    string name;
    float price;

    Product(string nm, float pr) {
        name = nm;
        price = pr;
    }

    static float calcFinalPriceStatic(float basePrice) {
        return basePrice + (taxRate * basePrice);
    }

    float calcFinalPriceInstance() const {
        return price + (taxRate * price);
    }
};

// Define static variable
float Product::taxRate = 0.18f;

// --------------------------------------------------------------------
// 3. ENCAPSULATION (private data + getters/setters)
// --------------------------------------------------------------------
class ProductEncapsulated {
private:
    string name;
    float price;

public:
    ProductEncapsulated(string nm, float pr) {
        name = nm;
        price = pr;
    }

    float getPrice() const { return price; }

    void setPrice(float pr) {
        if (pr > 0)
            price = pr;
        else
            cout << "Error: Price must be positive." << endl;
    }
};

// --------------------------------------------------------------------
// 4. INHERITANCE
// --------------------------------------------------------------------
class Electronics : public Product {
public:
    int warranty;
    Electronics(string nm, float pr, int w) : Product(nm, pr) {
        warranty = w;
    }

    void getDetails() const {
        cout << "Electronics: " << name
             << ", Price: " << price
             << ", Warranty: " << warranty << " months" << endl;
    }
};

// --------------------------------------------------------------------
// 5. POLYMORPHISM (Method Overriding)
// --------------------------------------------------------------------
class ProductBase {
public:
    virtual void display() const {
        cout << "Base Product Display" << endl;
    }
};

class PerishableProduct : public ProductBase {
public:
    string expiryDate;

    PerishableProduct(string date) {
        expiryDate = date;
    }

    void display() const override {
        cout << "Perishable Product (Expiry: " << expiryDate << ")" << endl;
    }
};

// --------------------------------------------------------------------
// 6. OPERATOR OVERLOADING
// --------------------------------------------------------------------
class Vector {
public:
    int x, y;
    Vector(int a, int b) {
        x = a;
        y = b;
    }

    Vector operator+(const Vector &v) const {
        return Vector(x + v.x, y + v.y);
    }

    bool operator==(const Vector &v) const {
        return x == v.x && y == v.y;
    }

    void display() const {
        cout << "Vector(" << x << ", " << y << ")" << endl;
    }
};

// --------------------------------------------------------------------
// 7. ABSTRACTION (Abstract Class)
// --------------------------------------------------------------------
class Vehicle {
public:
    virtual void fuelType() = 0;  // pure virtual function
    void startEngine() const {
        cout << "Engine started." << endl;
    }
};

class Sedan : public Vehicle {
public:
    void fuelType() override {
        cout << "Fuel type: Gasoline." << endl;
    }
};

class ElectricCar : public Vehicle {
public:
    void fuelType() override {
        cout << "Fuel type: Electric." << endl;
    }
};

// --------------------------------------------------------------------
// 8. CONSTRUCTOR OVERLOADING
// --------------------------------------------------------------------
class Student {
public:
    string name;
    int age;

    Student() {
        name = "Unknown";
        age = 0;
    }

    Student(string nm) {
        name = nm;
        age = 0;
    }

    Student(string nm, int ag) {
        name = nm;
        age = ag;
    }

    void show() const {
        cout << "Student Name: " << name << ", Age: " << age << endl;
    }
};

// --------------------------------------------------------------------
// MAIN FUNCTION
// --------------------------------------------------------------------
int main() {
    cout << "\n--- 1. Employee Class Basics ---" << endl;
    Demo d1;
    Employee e1("Arpit", 21);
    Employee e2("Omkar", 26);
    e1.display();
    e2.display();

    cout << "\n--- 2. Static and Instance Methods ---" << endl;
    cout << "Class method final price: " << Product::calcFinalPriceStatic(60000) << endl;
    Product p1("Laptop", 60000);
    cout << "Instance method final price: " << p1.calcFinalPriceInstance() << endl;

    cout << "\n--- 3. Encapsulation Example ---" << endl;
    ProductEncapsulated mon("Monitor", 25000);
    cout << "Price via Getter: " << mon.getPrice() << endl;

    cout << "\n--- 4. Inheritance Example ---" << endl;
    Electronics tv("Smart TV", 120000, 6);
    tv.getDetails();

    cout << "\n--- 5. Polymorphism Example ---" << endl;
    ProductBase *ptr;
    PerishableProduct milk("2025-12-30");
    ptr = &milk;
    ptr->display();  // runtime polymorphism

    cout << "\n--- 6. Operator Overloading ---" << endl;
    Vector v1(2, 3), v2(4, 5);
    Vector v3 = v1 + v2;
    v3.display();
    cout << "v1 == v2 : " << (v1 == v2 ? "True" : "False") << endl;

    cout << "\n--- 7. Abstraction Example ---" << endl;
    Sedan s;
    s.startEngine();
    s.fuelType();

    cout << "\n--- 8. Constructor Overloading ---" << endl;
    Student s1("Rahul", 22), s2("Priya"), s3;
    s1.show();
    s2.show();
    s3.show();

    return 0;
}
