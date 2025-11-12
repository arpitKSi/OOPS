// ====================================================================
// 🌟 OBJECT-ORIENTED PROGRAMMING IN JAVA (Clean, Corrected Version)
// ====================================================================

// --------------------------------------------------------------------
// 1. ABSTRACTION (Abstract Class Example)
// --------------------------------------------------------------------
abstract class Vehicle {
    abstract void fuelType(); // abstract method

    void startEngine() {
        System.out.println("Engine started.");
    }
}

class Sedan extends Vehicle {
    @Override
    void fuelType() {
        System.out.println("Fuel type: Gasoline.");
    }
}

class ElectricCar extends Vehicle {
    @Override
    void fuelType() {
        System.out.println("Fuel type: Electric.");
    }
}

// --------------------------------------------------------------------
// 2. CLASSES, STATIC & INSTANCE MEMBERS
// --------------------------------------------------------------------
class Employee {
    String name;
    int age;

    Employee(String nm, int ag) {
        this.name = nm;
        this.age = ag;
    }

    void display() {
        System.out.println("Name: " + name + ", Age: " + age);
    }
}

class Product {
    static double taxRate = 0.18; // static (class-level) variable
    String name;
    double price;

    Product(String nm, double pr) {
        this.name = nm;
        this.price = pr;
    }

    static double calcFinalPriceStatic(double basePrice) {
        return basePrice + (taxRate * basePrice);
    }

    double calcFinalPriceInstance() {
        return price + (taxRate * price);
    }
}

// --------------------------------------------------------------------
// 3. ENCAPSULATION
// --------------------------------------------------------------------
class ProductEncapsulated {
    private double price;
    private String name;

    ProductEncapsulated(String nm, double pr) {
        this.name = nm;
        this.price = pr;
    }

    double getPrice() {
        return price;
    }

    void setPrice(double pr) {
        if (pr > 0) {
            this.price = pr;
        } else {
            System.out.println("Error: Price must be positive.");
        }
    }
}

// --------------------------------------------------------------------
// 4. INHERITANCE
// --------------------------------------------------------------------
class Electronics extends Product {
    int warranty;

    Electronics(String nm, double pr, int w) {
        super(nm, pr);
        this.warranty = w;
    }

    void getDetails() {
        System.out.println("Electronics: " + name + ", Price: " + price +
                           ", Warranty: " + warranty + " months");
    }
}

// --------------------------------------------------------------------
// 5. POLYMORPHISM
// --------------------------------------------------------------------
class ProductBase {
    void display() {
        System.out.println("Base Product Display");
    }
}

class PerishableProduct extends ProductBase {
    String name;
    double price;
    String expiry;

    PerishableProduct(String nm, double pr, String exp) {
        this.name = nm;
        this.price = pr;
        this.expiry = exp;
    }

    @Override
    void display() {
        System.out.println("Product: " + name + ", Price: " + price + ", Expiry: " + expiry);
    }
}

// --------------------------------------------------------------------
// 6. "OPERATOR OVERLOADING" (Simulated using Methods)
// --------------------------------------------------------------------
class Vector {
    int x, y;

    Vector(int a, int b) {
        this.x = a;
        this.y = b;
    }

    Vector add(Vector v) {
        return new Vector(this.x + v.x, this.y + v.y);
    }

    @Override
    public boolean equals(Object obj) {
        if (!(obj instanceof Vector)) return false;
        Vector v = (Vector) obj;
        return this.x == v.x && this.y == v.y;
    }

    void display() {
        System.out.println("Vector(" + x + ", " + y + ")");
    }
}

// --------------------------------------------------------------------
// 7. CONSTRUCTOR OVERLOADING
// --------------------------------------------------------------------
class Student {
    String name;
    int age;

    Student() {
        this("Unknown", 0);
    }

    Student(String nm) {
        this(nm, 0);
    }

    Student(String nm, int ag) {
        this.name = nm;
        this.age = ag;
    }

    void show() {
        System.out.println("Student Name: " + name + ", Age: " + age);
    }
}

// --------------------------------------------------------------------
// 8. MAIN CLASS
// --------------------------------------------------------------------
public class oops1 {
    public static void main(String[] args) {
        System.out.println("\n--- 1. Class & Object ---");
        Employee e1 = new Employee("Arpit", 21);
        e1.display();

        System.out.println("\n--- 2. Static and Instance Methods ---");
        System.out.println("Class method final price: " + Product.calcFinalPriceStatic(60000));
        Product p = new Product("Laptop", 60000);
        System.out.println("Instance method final price: " + p.calcFinalPriceInstance());

        System.out.println("\n--- 3. Encapsulation ---");
        ProductEncapsulated pe = new ProductEncapsulated("Monitor", 25000);
        System.out.println("Price via Getter: " + pe.getPrice());

        System.out.println("\n--- 4. Inheritance ---");
        Electronics tv = new Electronics("Smart TV", 120000, 6);
        tv.getDetails();

        System.out.println("\n--- 5. Polymorphism ---");
        ProductBase baseRef = new PerishableProduct("Milk", 50, "2025-12-30");
        baseRef.display(); // Runtime polymorphism

        System.out.println("\n--- 6. Operator Overloading (via Methods) ---");
        Vector v1 = new Vector(2, 3);
        Vector v2 = new Vector(4, 5);
        Vector v3 = v1.add(v2);
        v3.display();
        System.out.println("v1 == v2 : " + v1.equals(v2));

        System.out.println("\n--- 7. Abstraction ---");
        Sedan s = new Sedan();
        s.startEngine();
        s.fuelType();

        System.out.println("\n--- 8. Constructor Overloading ---");
        Student s1 = new Student("Rahul", 22);
        Student s2 = new Student("Priya");
        Student s3 = new Student();
        s1.show();
        s2.show();
        s3.show();
    }
}
