# Experiment 4: Library Management System (Class Diagram)

**Aim:** Design a UML Class Diagram for a Library Management System showing **inheritance**, **association**, **aggregation**, and **dependency**.  
**Tools:** StarUML *(or Draw.io)*

---

## 1. Brief Theory & UML Rules

- **Class Diagram:** A static UML diagram showing system classes, their data (**attributes**), behavior (**operations/methods**), and relationships.
- **Class Box (3 Compartments):** Top = **Class Name** *(italic if abstract)*, Middle = **Attributes**, Bottom = **Operations**.
- **Visibility Symbols:** `+` public, `-` private, `#` protected.
- **Multiplicity:** `1` (exactly one), `0..1` (zero or one), `0..*` (zero or more), `1..*` (one or more), `0..5` (zero to five).

| Relationship | Notation | Meaning | Example in This System |
| --- | --- | --- | --- |
| **Inheritance** *(Generalization)* | Solid line, **hollow triangle** at parent | *"is-a"* | `Member` / `Librarian` → `Person` |
| **Association** | Solid line with multiplicities | Permanent/structural link | `Member` (`1`) — (`0..5`) `Loan` |
| **Aggregation** | Solid line, **hollow diamond** at whole | Weak *"has-a"* (part can exist alone) | `Library` ◇ (`1`) — (`0..*`) `Book` |
| **Composition** | Solid line, **filled diamond** at whole | Strong *"has-a"* (part dies with whole) | *Contrast:* `House` ◆ `Room` |
| **Dependency** | **Dashed open arrow** | *"uses"* temporarily | `Librarian` ⋯▶ `FineCalculator` |

---

## 2. Class Specifications (7 Classes)

| Class | Attributes | Operations |
| --- | --- | --- |
| **Person** *(abstract)* | `- personId: int`, `- name: String`, `- phone: String` | `+ getDetails(): String` |
| **Member** | `- memberId: int`, `- maxBooks: int` | `+ borrowBook()`, `+ returnBook()`, `+ searchBook()` |
| **Librarian** | `- employeeId: int` | `+ addBook()`, `+ removeBook()`, `+ issueBook()`, `+ generateReport()` |
| **Library** | `- name: String`, `- address: String` | `+ addBook()`, `+ findBook(title)` |
| **Book** | `- isbn: String`, `- title: String`, `- author: String`, `- available: boolean` | `+ getStatus()`, `+ setStatus()` |
| **Loan** | `- issueDate: Date`, `- dueDate: Date`, `- returnDate: Date` | `+ isOverdue(): boolean` |
| **FineCalculator** | `- ratePerDay: float` | `+ calculateFine(loan: Loan): float` |

### Relationships to Connect
- **Inheritance:** `Member` ─▷ `Person`, and `Librarian` ─▷ `Person` *(hollow triangle on `Person`)*.
- **Association:** `Member` (`1`) — (`0..5`) `Loan`; and `Loan` (`0..*`) — (`1`) `Book`.
- **Aggregation:** `Library` ◇ (`1`) — (`0..*`) `Book` *(hollow diamond on `Library`, since a book exists independently of a library)*.
- **Dependency:** `Librarian` ⋯▶ `FineCalculator` *(dashed arrow pointing to `FineCalculator`, optionally labeled `<<use>>`)*.

---

## 3. Step-by-Step Guide in StarUML

1. Open **StarUML** (click **Evaluate** if prompted for a license).
2. In **Model Explorer** (right): right-click **Model → Add Diagram → Class Diagram**.
3. From **Toolbox** (left): click **Class**, click the canvas 7 times, and name the classes: `Person`, `Member`, `Librarian`, `Library`, `Book`, `Loan`, `FineCalculator`.
4. Add members to each class from Section 2:
   - Select a class → click **`+` Attribute** (or right-click → **Add → Attribute**) and type e.g. `-personId: int` (`-` sets private visibility).
   - Click **`+` Operation** (or right-click → **Add → Operation**) and type e.g. `+getDetails(): String` (`+` sets public visibility).
5. Make `Person` abstract: select `Person` → in **Properties** (bottom-right), tick **`isAbstract`** (name turns italic).
6. **Inheritance:** Select **Generalization** → drag from `Member` to `Person`, then from `Librarian` to `Person`.
7. **Association & Multiplicities:** Select **Association** → drag `Member` to `Loan`. Click the line → in **Properties**, set `end1.multiplicity = 1` and `end2.multiplicity = 0..5`. Repeat for `Loan` (`0..*`) to `Book` (`1`).
8. **Aggregation:** Draw an **Association** from `Library` to `Book`. Click the line → in **Properties**, set the `Library` end's **`aggregation`** to **`shared`** *(a hollow diamond appears at `Library`)*, with multiplicities `1` (`Library`) and `0..*` (`Book`).
9. **Dependency:** Select **Dependency** → drag from `Librarian` to `FineCalculator` (dashed arrow points to `FineCalculator`).
10. Arrange boxes cleanly without crossing lines, save (`Ctrl + S` / `Cmd + S`), and export via **File → Export Diagram As → PNG**.

*(Alternative — Draw.io: enable **+ More Shapes → UML**, use **Class** blocks and **Generalization**, **Association**, **Aggregation**, and **Dependency** connectors from the UML palette.)*

---

## 4. Files Already in This Folder

- `SEP_Experiment_04.docx` / `SEP_Experiment_04.pdf` / `library-management-class-diagram.png`: An alternate simplified 5-class submission (`Person`, `Student`, `Librarian`, `Library`, `Book`). Use this `HowTo.md` for the full 7-class lab-journal version (`Member`, `Loan`, `FineCalculator`, and abstract `Person`).

---

## 5. Verification Checklist

- [ ] All **7 classes** have correct visibility (`-` attributes, `+` operations) and `Person` is marked `isAbstract`.
- [ ] **Inheritance** hollow triangles point to `Person` from `Member` and `Librarian`.
- [ ] **Associations** show `Member (1) — (0..5) Loan` and `Loan (0..*) — (1) Book`.
- [ ] **Aggregation** hollow diamond sits on `Library` (`1` to `0..*` `Book`), and **Dependency** dashed arrow points from `Librarian` to `FineCalculator`.

---

## 6. Viva Questions & Answers

1. **What is the difference between aggregation and composition?**  
   Both are *"has-a"* whole-part relationships, but in **aggregation** (hollow diamond) the part can exist independently of the whole (`Book` without `Library`), whereas in **composition** (filled diamond) the part is destroyed with the whole.
2. **What does the multiplicity `0..5` between `Member` and `Loan` mean?**  
   A single `Member` can hold anywhere from zero up to a maximum of five active `Loan`s at a time.
3. **Why is `Person` declared abstract?**  
   Because we never instantiate a generic `Person` directly—only concrete subclasses `Member` and `Librarian` exist as objects.
4. **What do `+`, `-`, and `#` mean in a UML class diagram?**  
   They denote member visibility: `+` is **public**, `-` is **private**, and `#` is **protected**.
5. **What is the difference between association and dependency?**  
   **Association** (solid line) is a structural, ongoing relationship between objects (`Member`–`Loan`), whereas **dependency** (dashed arrow) is a temporary *"uses"* relationship (`Librarian` uses `FineCalculator` only when computing a fine).
6. **Which way does the Generalization (inheritance) arrow point?**  
   From the subclass (`Member` / `Librarian`) to the parent superclass (`Person`), with the **hollow triangle** at the parent end.
7. **What are the three compartments of a UML class box?**  
   Top: **Class Name**; Middle: **Attributes**; Bottom: **Operations (Methods)**.

---

**Ready-Made StarUML File:** Open **StarUML** → **File → Open...** and select `Library_Management_System.mdj` in this folder to view or edit the complete 7-class diagram (double-click **Library Management Class Diagram** under **Model** if needed). Export via **File → Export Diagram As → PNG**.
