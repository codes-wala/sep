# Experiment 9: Use Case Diagram for an Online Railway Reservation System

**Aim:** To create a UML Use Case Diagram for an Online Railway Reservation System with at least 4 actors and 6 use cases using StarUML and Draw.io.

**Tools Required:**
- StarUML
- Draw.io (diagrams.net)

---

## Related Theory

A **Use Case Diagram** is a behavioral diagram in UML (Unified Modeling Language) that shows what a software system does from the user's point of view. It captures the main functional requirements of a system using four simple building blocks: **Actors** (stick figures representing users or external systems), **Use Cases** (ovals representing tasks the system performs), a **System Boundary** (a rectangle enclosing all use cases), and **Relationships** (lines showing which actor interacts with which use case).

In an **Online Railway Reservation System**, different people and external services interact with the website or app to complete specific tasks—such as a Passenger searching and booking trains, a Payment Gateway processing online fares, a Ticket Checker verifying passenger tickets, and a Railway Admin updating train schedules. Relationships such as **Association** (solid line between an actor and a use case) and **`«include»`** (dashed arrow showing that one use case always requires another, like *Book Ticket* including *Make Payment*) make the system's workflow easy to understand before coding begins.

---

## System Components

### Actors (4 Actors)

| Actor | Role in the System |
| :--- | :--- |
| **Passenger** | Searches trains, books tickets, cancels tickets, and checks PNR status. |
| **Railway Admin** | Adds, updates, and manages trains, routes, and schedules. |
| **Payment Gateway** | Processes online ticket payments securely. |
| **Ticket Checker (TTE)** | Checks PNR status and verifies passenger tickets during travel. |

### Use Cases (7 Use Cases)

| No. | Use Case | Connected Actor(s) | Notes |
| :-: | :--- | :--- | :--- |
| 1 | **Search Trains** | Passenger | Find trains by route and date |
| 2 | **Book Ticket** | Passenger | Reserve seats; `«include»` **Make Payment** |
| 3 | **Make Payment** | Payment Gateway | Included automatically by **Book Ticket** |
| 4 | **Cancel Ticket** | Passenger | Cancel an existing booking |
| 5 | **Check PNR Status** | Passenger, Ticket Checker (TTE) | View live booking confirmation status |
| 6 | **Verify Ticket** | Ticket Checker (TTE) | Validate passenger ticket on the train |
| 7 | **Manage Trains & Schedules** | Railway Admin | Add or update train timings and seats |

---

## Part 1: Steps in StarUML

*(You can also open the provided `EXP9_Railway_UseCase.mdj` file directly in StarUML.)*

1. Open **StarUML**.
2. In the top menu, click **Model → Add Diagram → Use Case Diagram**.
3. **Draw the System Boundary:**
   - From the left **Toolbox**, click **Use Case Subject**, click on the canvas, and drag to draw a tall rectangle.
   - Double-click its top title and name it `Online Railway Reservation System`.
4. **Add the 4 Actors (outside the box):**
   - Click **Actor** in the Toolbox and place 2 actors on the **left** side of the box:
     - `Passenger` (top-left)
     - `Railway Admin` (bottom-left)
   - Place 2 actors on the **right** side of the box:
     - `Payment Gateway` (top-right)
     - `Ticket Checker (TTE)` (bottom-right)
5. **Add the 7 Use Cases (inside the box):**
   - Click **Use Case** in the Toolbox and place 7 ovals inside the rectangle:
     - `Search Trains`, `Book Ticket`, `Make Payment`, `Cancel Ticket`, `Check PNR Status`, `Verify Ticket`, `Manage Trains & Schedules`.
6. **Connect Actors and Use Cases (Associations):**
   - Click **Association** in the Toolbox, then drag from an actor to a use case:
     - `Passenger` → `Search Trains`, `Book Ticket`, `Cancel Ticket`, `Check PNR Status`
     - `Railway Admin` → `Manage Trains & Schedules`
     - `Payment Gateway` → `Make Payment`
     - `Ticket Checker (TTE)` → `Check PNR Status`, `Verify Ticket`
7. **Add the `«include»` Relationship:**
   - Click **Include** in the Toolbox and drag from `Book Ticket` to `Make Payment`.
8. **Keep it Black & White:**
   - Press **Ctrl + A** to select all shapes, then in the bottom-right **Style Editor**, set **Fill Color** to White (`#FFFFFF`) and **Line / Font Color** to Black (`#000000`).
9. Save the project (**File → Save As**) as `EXP9_Railway_UseCase.mdj` (and export PNG via **File → Export Diagram As → PNG**).

---

## Part 2: Steps in Draw.io

*(You can also open `EXP9_Railway_UseCase.drawio` in Draw.io to view the finished black-and-white diagram.)*

1. Open [app.diagrams.net](https://app.diagrams.net) and click **Create New Diagram → Blank Diagram → Create**.
2. In the left sidebar, scroll down and open the **UML** shape library. Keep all shapes **black and white** (white fill, black border, black text).
3. **Draw the System Boundary:**
   - Drag a **Rectangle** onto the center of the canvas (around `520 × 520 px`) with white fill and a black border.
   - Add a bold text label at the top inside the rectangle: `Online Railway Reservation System`.
4. **Place the 4 Actors (outside the rectangle):**
   - Drag 4 **Actor** stick-figure shapes from the UML panel:
     - Left side: `Passenger` (top-left) and `Railway Admin` (bottom-left)
     - Right side: `Payment Gateway` (top-right) and `Ticket Checker (TTE)` (bottom-right)
5. **Place the 7 Use Cases (inside the rectangle):**
   - Drag 7 **Use Case** ovals inside the rectangle and label them:
     - `Search Trains`, `Book Ticket`, `Make Payment`, `Cancel Ticket`, `Check PNR Status`, `Verify Ticket`, `Manage Trains & Schedules`.
6. **Draw the Connections:**
   - Use plain **solid black lines** (no arrowheads) to connect each actor to its use cases as listed in the Use Cases table above.
   - Use a **dashed black line with an open arrowhead** from `Book Ticket` pointing to `Make Payment`, and double-click the line to add the label `«include»`.
7. Add a plain black title at the top: `Use Case Diagram - Online Railway Reservation System`.
8. Save as `EXP9_Railway_UseCase.drawio` (**File → Save**) or export as PNG (**File → Export as → PNG**).

---

## Result & Conclusion

- Successfully designed a Use Case Diagram for an Online Railway Reservation System featuring **4 actors** (`Passenger`, `Railway Admin`, `Payment Gateway`, `Ticket Checker (TTE)`) and **7 use cases** enclosed inside the system boundary.
- Clearly represented all actor-to-use-case associations and the `«include»` dependency between **Book Ticket** and **Make Payment**.

**Conclusion:** Thus, we created a clean, black-and-white UML Use Case Diagram for an Online Railway Reservation System using StarUML and Draw.io, clearly modeling all user interactions and core system functionalities.
