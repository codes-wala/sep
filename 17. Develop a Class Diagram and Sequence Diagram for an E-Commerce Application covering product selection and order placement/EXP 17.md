# Experiment 17: E-Commerce Application (Class and Sequence Diagram)

## Aim
To draw a Class Diagram and Sequence Diagram for an E-Commerce Application (product selection and order placement).

## Tool
StarUML

## Theory
- **Class diagram** shows the **structure**: classes, their attributes, methods and relationships.
- **Sequence diagram** shows the **flow**: which object sends which message, in time order (top to bottom).

| Symbol           | Meaning                                |
|------------------|----------------------------------------|
| Hollow triangle  | Inheritance ("is a")                   |
| Plain line       | Association (connected)                |
| Filled diamond ◆ | Composition (part dies with the whole) |
| Hollow diamond ◇ | Aggregation (part can live alone)      |
| Solid arrow →    | Message / call                         |
| Dashed arrow ⇢   | Reply / return                         |
| alt box          | If-else                                |

## Classes

| Class           | Attributes                    | Methods                     |
|-----------------|-------------------------------|-----------------------------|
| User (abstract) | userId, name, email           | login()                     |
| Customer        | phone, address                | addToCart(), placeOrder()   |
| Admin           | role                          | addProduct()                |
| Product         | productId, name, price, stock | isInStock()                 |
| Category        | name                          | getProducts()               |
| Cart            | total                         | addItem(), calculateTotal() |
| CartItem        | quantity                      | subtotal()                  |
| Order           | orderId, date, status         | confirm(), cancel()         |
| OrderItem       | quantity                      | subtotal()                  |
| Payment         | mode                          | process()                   |

## Relationships

| Type          | Between                       | Multiplicity |
|---------------|-------------------------------|--------------|
| Inheritance   | Customer → User, Admin → User | —            |
| Association   | Customer — Cart               | 1 to 1       |
| Association   | Customer — Order              | 1 to many    |
| Composition ◆ | Cart — CartItem               | 1 to many    |
| Composition ◆ | Order — OrderItem             | 1 to many    |
| Aggregation ◇ | Category — Product            | 1 to many    |
| Association   | Order — Payment               | 1 to 1       |

## Sequence Diagram (messages in order)

**Objects:** Customer, UI, Catalog, Cart, OrderService, Inventory, Payment

1. Customer → UI: search product
2. UI → Catalog: search()
3. Catalog ⇢ UI: product list
4. Customer → UI: select product
5. Customer → UI: addToCart()
6. UI → Cart: addItem()
7. Cart → Cart: calculateTotal() *(self-message)*
8. Customer → UI: checkout()
9. UI → OrderService: createOrder()
10. OrderService → Inventory: checkStock()
11. **alt [in stock]:** OrderService → Payment: pay() → success → Inventory: reduceStock() → UI gets orderId
12. **alt [out of stock]:** OrderService ⇢ UI: "unavailable"
13. UI → Customer: show confirmation

## Procedure (StarUML)

**Class diagram**
1. Open StarUML. Right-click **Model → Add Diagram → Class Diagram**.
2. Click **Class** and click on the page. Add all 10 classes with their attributes and methods.
3. Use **Generalization** for Customer → User and Admin → User.
4. Use **Association** for plain lines and set multiplicity (1, 0..*).
5. For Cart–CartItem and Order–OrderItem, set aggregation to **composite** (filled diamond).
6. For Category–Product, set aggregation to **shared** (hollow diamond).

**Sequence diagram**

7. Right-click **Model → Add Diagram → Sequence Diagram**.
8. Add an **Actor** (Customer) and 6 **Lifelines** (UI, Catalog, Cart, OrderService, Inventory, Payment).
9. Draw calls with **Message** and replies with **Reply Message**, top to bottom.
10. Add a **Combined Fragment**, set it to **alt**, add guards *in stock* / *out of stock*.
11. Save (**Ctrl + S**) and export: **File → Export Diagram As → PNG**.

## Output
A class diagram with 10 classes and a sequence diagram showing product selection and order placement.

## Conclusion
Thus we drew the class diagram and sequence diagram for an E-Commerce Application using StarUML.

> **Easy to remember:** Class diagram = **what the system is made of**. Sequence diagram = **what happens, step by step**. Cart ◆ CartItem (die together), Category ◇ Product (lives alone).

---

**Ready-Made StarUML File:** Open **StarUML** → **File → Open...** and select `ECommerce_Application.mdj` in this folder. Double-click **Class Diagram** (under *Class Model*) or **Sequence Diagram** (under *Sequence Model → Product Selection & Order Placement*) in **Model Explorer** to switch tabs, then export each via **File → Export Diagram As → PNG**.