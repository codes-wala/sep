# Experiment 1: Student Result Processing System (Flowchart & Pseudocode)

**Aim:** Create a flowchart and pseudocode for a Student Result Processing System with grade calculation.  
**Tools:** Draw.io (`app.diagrams.net`) / Flowgorithm

---

## 1. Brief Theory

- **Flowchart:** A visual diagram of an algorithm using standard symbols connected by arrows to show execution order.
- **Pseudocode:** A language-independent, structured-English description of an algorithm using keywords like `INPUT`, `SET`, `IF–ELSE`, `FOR`, `WHILE`, and `DISPLAY`.

### Standard Flowchart Symbols & Rules

| Symbol | Shape (Draw.io Name) | Purpose | Rule |
| --- | --- | --- | --- |
| **Terminal** | Oval (**Terminator**) | `Start` / `Stop` | Exactly one `Start` (1 outgoing arrow) and one `Stop` (1 incoming arrow). |
| **Input / Output** | Parallelogram (**Data**) | Read or display data | Use for all `Input` and `Display` steps—never use a rectangle. |
| **Process** | Rectangle (**Process**) | Calculations & assignments | Initialization, arithmetic, updating flags or counters. |
| **Decision** | Diamond (**Decision**) | Condition check | Always 2 outgoing arrows labeled **Yes** / **No** (or **True** / **False**). |
| **Flow Line** | Arrow | Direction of flow | Flow goes top-to-bottom / left-to-right; avoid crossing lines. |

---

## 2. Problem Rules & Grading Criteria

Read student `name`, `rollNo`, and marks in **5 subjects** (valid range: `0–100`).
- Validate each mark; if `< 0` or `> 100`, display an error and re-enter.
- If **any single subject < 40**, the student **Fails (`Grade = F`)** regardless of overall percentage.
- Otherwise compute `total`, `percentage = total / 5`, and assign grade:

| Percentage | Grade |
| --- | --- |
| `>= 90` | **O** |
| `80 – 89.99` | **A+** |
| `70 – 79.99` | **A** |
| `60 – 69.99` | **B** |
| `50 – 59.99` | **C** |
| `40 – 49.99` | **D** |
| `< 40` or any subject `< 40` | **F** |

*(Note: Cut-offs are standard sample values—adjust if your faculty specifies different slabs.)*

---

## 3. Pseudocode

```text
BEGIN
  INPUT name, rollNo
  SET total = 0, fail = FALSE
  FOR i = 1 TO 5
      INPUT marks
      WHILE marks < 0 OR marks > 100
          DISPLAY "Invalid marks, re-enter"
          INPUT marks
      END WHILE
      IF marks < 40 THEN SET fail = TRUE
      SET total = total + marks
  END FOR
  SET percentage = total / 5
  IF fail = TRUE THEN grade = "F"
  ELSE IF percentage >= 90 THEN grade = "O"
  ELSE IF percentage >= 80 THEN grade = "A+"
  ELSE IF percentage >= 70 THEN grade = "A"
  ELSE IF percentage >= 60 THEN grade = "B"
  ELSE IF percentage >= 50 THEN grade = "C"
  ELSE IF percentage >= 40 THEN grade = "D"
  ELSE grade = "F"
  END IF
  DISPLAY name, rollNo, total, percentage, grade
END
```

---

## 4. How to Draw in Draw.io (`app.diagrams.net`)

### Setup
1. Open **[app.diagrams.net](https://app.diagrams.net)** → choose **Device** → **Create New Diagram** → **Blank Diagram** → name it `Student_Result` → **Create**.
2. In the left sidebar, click **+ More Shapes** (bottom) → check **Flowchart** → click **Apply**.

### Diagram Layout (Top to Bottom)
1. **Terminator:** `Start`
2. **Data (Parallelogram):** `Input name, roll no`
3. **Process (Rectangle):** `total = 0, i = 1, fail = false`
4. **Decision (Diamond):** `i <= 5 ?`
   - **No** → jump straight down to step 8 (`percentage = total / 5`).
   - **Yes** → **Data:** `Input marks`
5. **Decision:** `0 <= marks <= 100 ?`
   - **No** → **Data:** `Display Invalid` → loop arrow back to `Input marks`.
   - **Yes** → **Decision:** `marks < 40 ?`
6. Inside `marks < 40 ?`:
   - **Yes** → **Process:** `fail = true` → join into step 7.
   - **No** → go directly to step 7.
7. **Process:** `total = total + marks` and `i = i + 1` → loop arrow back up to `i <= 5 ?`.
8. **Process:** `percentage = total / 5`
9. **Grade Decision Chain** (place diamonds vertically: **Yes** goes right to a **Process** box, **No** goes down to the next diamond):
   - `fail = true ?` → Yes: `Grade = F`
   - `% >= 90 ?` → Yes: `Grade = O`
   - `% >= 80 ?` → Yes: `Grade = A+`
   - `% >= 70 ?` → Yes: `Grade = A`
   - `% >= 60 ?` → Yes: `Grade = B`
   - `% >= 50 ?` → Yes: `Grade = C`
   - `% >= 40 ?` → Yes: `Grade = D`
   - Final **No** (from `% >= 40 ?`) → **Process:** `Grade = F`
10. Merge all `Grade = ...` paths → **Data:** `Display name, roll no, total, %, grade` → **Terminator:** `Stop`.

### Drawing Controls & Export
- **Type inside shapes:** Double-click any shape and type.
- **Connect shapes:** Hover over a shape, grab a small **blue arrow** on its edge, and drag to the next shape.
- **Label branches:** Double-click any connector arrow and type `Yes` or `No`.
- **Clean loop arrows:** Drag the **blue midpoint handles** on an arrow to bend it around boxes without overlapping text.
- **Export:** **File → Export as → PNG** (or PDF) → **Export → Download**.

---

## 5. Alternative: Flowgorithm (If Used in Lab)

1. Click arrows between `Main`/`End` to add **Declare** blocks: `name`, `grade` (`String`), `total`, `i`, `marks`, `rollNo` (`Integer` or `String` for `rollNo`), `percentage` (`Real`), `fail` (`Boolean`).
2. Add **Input** (`name`, `rollNo`), **Assign** (`total = 0`, `fail = false`), and a **For** loop (`i = 1` to `5`).
3. Inside the loop: **Input** `marks` → **While** (`marks < 0 or marks > 100`: Output `"Invalid"`, Input `marks`) → **If** (`marks < 40`: Assign `fail = true`) → **Assign** (`total = total + marks`).
4. After loop: **Assign** (`percentage = total / 5`) → nested **If** chain (place each next `If` in the `False` branch) for `fail` and percentage slabs → **Output** `"Total: " & total & " Percentage: " & percentage & " Grade: " & grade` → press **F5** to run.

---

## 6. Test Cases for Verification

| Case | Sample Marks (5 Subjects) | Total | % | Grade | Purpose |
| --- | --- | --- | --- | --- | --- |
| **Pass** | `85, 78, 92, 66, 74` | `395` | `79.0` | `A` | Normal total, %, and slab grading |
| **Subject Fail** | `95, 90, 35, 88, 92` | `400` | `80.0` | `F` | Verifies `< 40` in one subject overrides `80%` |
| **Invalid Input** | `120` (then valid mark) | — | — | — | Shows `"Invalid marks, re-enter"` and re-prompts |

---

## 7. Viva Questions & Answers

1. **Why is a parallelogram used for input/output?**  
   It is the standard flowchart symbol (ANSI/ISO) for all data entry (`Input`) and result display (`Output`).
2. **What is the difference between an algorithm and pseudocode?**  
   An algorithm is a numbered step-by-step solution in plain English, whereas pseudocode uses code-like keywords and indentation (`FOR`, `IF–ELSE`, `WHILE`) without strict language syntax.
3. **Why must marks be validated (`0` to `100`)?**  
   Invalid numbers like `120` or `-10` would corrupt the total, percentage, and final grade.
4. **Why do we check `fail = TRUE` before checking percentage grades?**  
   Even if the overall average is high (e.g., 80%), failing a single subject (`< 40`) must force grade `F`.
5. **What is the rule for a Decision (diamond) symbol?**  
   It represents a condition and must have two labeled outgoing branches (`Yes`/`True` and `No`/`False`).
6. **Why use a loop (`FOR` / `i <= 5`) instead of 5 separate input blocks?**  
   A loop eliminates repetitive blocks, simplifies validation, and scales easily if the number of subjects changes.
7. **What shape marks the beginning and end of a flowchart?**  
   The **Terminator** (oval/rounded rectangle) labeled `Start` and `Stop`.

---

**Ready-Made Draw.io File:** Open **[app.diagrams.net](https://app.diagrams.net)** → **Open Existing Diagram** (or **File → Open from → Device**) and select `Student_Result.drawio` in this folder to view or edit the complete flowchart. Export it via **File → Export as → PNG** for your journal printout.  
**Ready-Made StarUML File:** Open **StarUML** → **File → Open...** and select `Student_Result.mdj` in this folder to view or edit the flowchart, then export via **File → Export Diagram As → PNG**.
