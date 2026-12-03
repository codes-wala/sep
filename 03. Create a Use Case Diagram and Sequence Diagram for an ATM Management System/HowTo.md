# Experiment 3: ATM Management System (Use Case & Sequence Diagram)

**Aim:** Create a Use Case Diagram and a Sequence Diagram (for *Withdraw Cash*) for an ATM Management System.  
**Tools:** StarUML / Draw.io

---

## 1. Brief Theory & UML Rules

### Use Case Diagram *(shows **what** the system does)*
| Element | Notation | Meaning / Rule |
| --- | --- | --- |
| **Actor** | Stick figure | External user or system placed **outside** the boundary. |
| **Use Case** | Oval (Ellipse) | A system function placed **inside** the boundary (verb + noun). |
| **System Boundary** | Rectangle (**Subject**) | Defines system scope (`ATM System`). |
| **Association** | Solid line | Connects an actor to the use cases they participate in. |
| **`<<include>>`** | Dashed arrow (**Base ⋯▶ Included**) | **Mandatory** shared step; always runs when base runs. |
| **`<<extend>>`** | Dashed arrow (**Extension ⋯▶ Base**) | **Optional** step; runs only under a condition. |
| **Generalization** | Solid line, hollow triangle | Inheritance between actors or use cases. |

### Sequence Diagram *(shows **how** objects interact over time)*
| Element | Notation | Meaning / Rule |
| --- | --- | --- |
| **Lifeline** | Box + dashed vertical line | Object/actor participating in the scenario (e.g., `:ATM`). |
| **Activation Bar** | Thin vertical rectangle | Time period when a lifeline is actively executing. |
| **Synchronous Message** | Solid line, **filled** arrowhead | Request/method call from sender to receiver. |
| **Return / Reply Message** | Dashed line, **open** arrowhead | Response sent back from receiver to sender. |
| **Combined Fragment** | Labeled box (`alt` / `opt` / `loop`) | Control logic with `[guard]` conditions (`alt` = if/else, `opt` = optional, `loop` = repeat). |

---

## 2. Use Case Diagram Specification (`ATM System`)

Draw one **Subject** rectangle titled **`ATM System`**, place **3 Actors** outside it, and **9 Use Cases** inside it:

- **Actors:** `Customer` (left), `Bank Server` (right), `Technician` (right)
- **Use Cases (inside `ATM System`):** `Insert Card`, `Withdraw Cash`, `Deposit Cash`, `Balance Enquiry`, `Fund Transfer`, `Change PIN`, `Print Receipt`, `Authenticate PIN`, `Refill Cash`

### Connections to Draw
- **Associations (solid lines):**
  - `Customer` — `Insert Card`, `Withdraw Cash`, `Deposit Cash`, `Balance Enquiry`, `Fund Transfer`, `Change PIN` *(6 use cases)*
  - `Bank Server` — `Authenticate PIN`
  - `Technician` — `Refill Cash`
- **`<<include>>` (dashed arrow pointing TO `Authenticate PIN`):**
  - `Withdraw Cash`, `Deposit Cash`, `Balance Enquiry`, `Fund Transfer`, `Change PIN` ⋯▶ `Authenticate PIN` *(5 arrows)*
- **`<<extend>>` (dashed arrow pointing TO `Withdraw Cash`):**
  - `Print Receipt` ⋯▶ `Withdraw Cash` *(receipt is optional)*

---

## 3. Sequence Diagram Specification (`Withdraw Cash`)

Create **6 Lifelines** left-to-right in this exact order:  
`:Customer` → `:ATM` → `:CardReader` → `:BankServer` → `:Account` → `:CashDispenser`

Add messages **top-to-bottom**:

| # | From → To | Type | Message Label |
| --- | --- | --- | --- |
| 1 | `:Customer` → `:ATM` | Message (solid) | `insertCard()` |
| 2 | `:ATM` → `:CardReader` | Message (solid) | `readCard()` |
| 3 | `:CardReader` ⋯▶ `:ATM` | Reply (dashed) | `cardNo` |
| 4 | `:ATM` → `:Customer` | Message (solid) | `requestPIN()` |
| 5 | `:Customer` → `:ATM` | Message (solid) | `enterPIN()` |
| 6 | `:ATM` → `:BankServer` | Message (solid) | `verifyPIN()` |
| 7 | `:BankServer` ⋯▶ `:ATM` | Reply (dashed) | `PIN valid` |
| 8 | `:Customer` → `:ATM` | Message (solid) | `withdraw(amt)` |
| 9 | `:ATM` → `:BankServer` | Message (solid) | `withdraw(amt)` |
| 10 | `:BankServer` → `:Account` | Message (solid) | `checkBalance()` |
| **11–13** | **Combined Fragment `alt`** | *Wrap messages 11–13* | **2 Operands:** `[balance >= amount]` and `[else]` |
| 11 | `:Account` ⋯▶ `:BankServer` | Reply (dashed, in `[balance >= amount]`) | `debit OK` |
| 12 | `:BankServer` ⋯▶ `:ATM` | Reply (dashed, in `[balance >= amount]`) | `success` |
| 13 | `:BankServer` ⋯▶ `:ATM` | Reply (dashed, in `[else]`) | `no funds` |
| 14 | `:ATM` → `:CashDispenser` | Message (solid) | `dispense(amt)` |
| 15 | `:CashDispenser` ⋯▶ `:Customer` | Reply (dashed) | `cash` |
| 16 | `:ATM` → `:Customer` | Message (solid) | `ejectCard()` |

---

## 4. Step-by-Step Guide in StarUML

### Part A — Use Case Diagram
1. Open **StarUML** (click **Evaluate** if prompted for a license).
2. In **Model Explorer** (right): right-click **Model → Add Diagram → Use Case Diagram**.
3. From **Toolbox** (left): select **Subject**, drag a large rectangle on the canvas, and name it `ATM System`.
4. Select **Actor** and place `Customer` on the left, `Bank Server` and `Technician` on the right.
5. Select **Use Case**, click inside `ATM System` 9 times, and name all 9 use cases from Section 2.
6. Use **Association** to draw solid lines from each actor to its use cases.
7. Use **Include** and drag **from each of the 5 base use cases to `Authenticate PIN`**.
8. Use **Extend** and drag **from `Print Receipt` to `Withdraw Cash`**.

### Part B — Sequence Diagram
1. Right-click **Model → Add Diagram → Sequence Diagram**.
2. Select **Lifeline**, click 6 times horizontally, and rename them `:Customer`, `:ATM`, `:CardReader`, `:BankServer`, `:Account`, `:CashDispenser`.
3. Use **Message** for solid calls (`1, 2, 4, 5, 6, 8, 9, 10, 14, 16`) and **Reply Message** for dashed replies (`3, 7, 11, 12, 13, 15`), dragging between the vertical dashed lifelines in top-to-bottom order. *(StarUML auto-numbers messages if enabled; otherwise prefix `1:`–`16:` manually.)*
4. Select **Combined Fragment** and draw a box covering messages `11–13`. In **Properties** (bottom-right), set `interactionOperator` to `alt`. Right-click the box → **Add Operand** to split it, then set guards `[balance >= amount]` (messages 11–12) and `[else]` (message 13).
5. Save (`Ctrl + S` / `Cmd + S`), then export both diagrams via **File → Export Diagram As → PNG**.

*(Alternative — Draw.io: enable **+ More Shapes → UML**; use **Actor**, **Use Case**, and **Container** for the Use Case Diagram, and **Lifeline**, **Activation**, dashed/solid arrows, and a labeled **Frame** for `alt` in the Sequence Diagram.)*

---

## 5. Verification Checklist

- [ ] Use Case Diagram has **3 actors** outside `ATM System` and **9 use cases** inside.
- [ ] `<<include>>` arrows point **toward** `Authenticate PIN`; `<<extend>>` points **toward** `Withdraw Cash`.
- [ ] Sequence Diagram has all **6 lifelines**, **16 numbered messages** (with solid calls vs. dashed replies), and an `alt` fragment with `[balance >= amount]` and `[else]`.
- [ ] Both diagrams exported as `.png` (and `.mdj` saved).

---

## 6. Viva Questions & Answers

1. **What is the difference between `<<include>>` and `<<extend>>`?**  
   `<<include>>` is mandatory reused behavior (arrow points to the included use case); `<<extend>>` is optional conditional behavior (arrow points to the base use case).
2. **What is a lifeline in a sequence diagram?**  
   A vertical dashed line (below an object box) representing an object's existence and interactions over time.
3. **Why is `Bank Server` shown as an actor?**  
   Actors include external systems—not just humans—that interact with the ATM system to perform tasks like PIN verification.
4. **What is the difference between a Use Case diagram and a Sequence diagram?**  
   A Use Case diagram shows *what* functions a system offers and who uses them; a Sequence diagram shows *how* objects exchange messages over time to execute one scenario.
5. **How do synchronous call messages differ from reply messages?**  
   Synchronous calls use a **solid line with a filled arrowhead**; replies use a **dashed line with an open arrowhead**.
6. **What does an `alt` combined fragment represent?**  
   Conditional branching (`if / else`) inside a sequence diagram, where only the operand whose `[guard]` condition is true executes.
7. **What is the purpose of the System Boundary rectangle?**  
   It separates internal system functions (use cases inside) from external entities (actors outside).

---

**Ready-Made Draw.io File:** Open **[app.diagrams.net](https://app.diagrams.net)** → **Open Existing Diagram** (or **File → Open from → Device**) and select `ATM_Management_System.drawio` in this folder. It has two tabs at the bottom (**Use Case Diagram** and **Sequence Diagram**); export each via **File → Export as → PNG** (or **PDF → All pages**).  
**Ready-Made StarUML File:** Open **StarUML** → **File → Open...** and select `ATM_Management_System.mdj` in this folder. Double-click **Use Case Diagram** (under *Use Case Model*) or **Sequence Diagram (Withdraw Cash)** (under *Sequence Model → Withdraw Cash*) in **Model Explorer** to switch diagrams, then export via **File → Export Diagram As → PNG**.
