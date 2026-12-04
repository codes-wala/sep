# Experiment 8: Modular Flowchart and Pseudocode for an Employee Payroll System

**Aim:** To develop a modular flowchart and pseudocode for an Employee Payroll System that calculates gross salary and net salary using basic salary, allowances, and deductions.

**Tools Required:**
- Flowgorithm (for creating and running the modular flowchart)
- Draw.io / diagrams.net (for drawing the clean printable modular flowchart)

---

## Related Theory

**Modular programming** is a problem-solving technique where a large program is broken down into smaller, independent sub-tasks called **modules** (or functions). Instead of writing all instructions in one long block, each module handles one clear job—such as calculating allowances, calculating deductions, or printing a payslip. This makes the program much easier to understand, test, debug, and update when rules like tax rates change.

A **flowchart** represents these modules visually using standard shapes (Ovals for Start/End, Parallelograms for Input/Output, Rectangles for calculations, Diamonds for decisions, and Double-Sided Rectangles for module calls), while **pseudocode** writes the same logic in plain, structured English before coding. In an **Employee Payroll System**, the employee's **Basic Salary** is first added to **Allowances** (such as HRA and DA) to get the **Gross Salary**, and then **Deductions** (such as Provident Fund and Tax) are subtracted to obtain the final **Net Salary**.

---

## Payroll Rules & Formulas Used

1. **Allowances** *(in `CalculateAllowances` module)*:
   - $\text{HRA (House Rent Allowance)} = 20\% \text{ of Basic Salary}$
   - $\text{DA (Dearness Allowance)} = 10\% \text{ of Basic Salary}$
   - $\text{Total Allowances} = \text{HRA} + \text{DA}$

2. **Gross Salary**:
   - $\text{Gross Salary} = \text{Basic Salary} + \text{Total Allowances}$

3. **Deductions** *(in `CalculateDeductions` module)*:
   - $\text{PF (Provident Fund)} = 10\% \text{ of Gross Salary}$
   - $\text{Income Tax}$:
     - If $\text{Gross Salary} > 50000$, then $\text{Tax} = 10\% \text{ of Gross Salary}$
     - Otherwise, $\text{Tax} = 5\% \text{ of Gross Salary}$
   - $\text{Total Deductions} = \text{PF} + \text{Tax}$

4. **Net Salary**:
   - $\text{Net Salary} = \text{Gross Salary} - \text{Total Deductions}$

---

## Modular Pseudocode

```text
MODULE Main()
    DECLARE empName AS String
    DECLARE basicSalary, allowances, grossSalary, deductions, netSalary AS Real

    DISPLAY "Enter Employee Name:"
    INPUT empName
    DISPLAY "Enter Basic Salary:"
    INPUT basicSalary

    SET allowances = CalculateAllowances(basicSalary)
    SET grossSalary = basicSalary + allowances
    SET deductions = CalculateDeductions(grossSalary)
    SET netSalary = grossSalary - deductions

    CALL DisplayPayslip(empName, basicSalary, allowances, grossSalary, deductions, netSalary)
END MODULE


MODULE CalculateAllowances(basicSalary AS Real) RETURNS Real
    DECLARE hra, da, totalAllowances AS Real

    SET hra = basicSalary * 0.20
    SET da = basicSalary * 0.10
    SET totalAllowances = hra + da

    RETURN totalAllowances
END MODULE


MODULE CalculateDeductions(grossSalary AS Real) RETURNS Real
    DECLARE pf, tax, totalDeductions AS Real

    SET pf = grossSalary * 0.10
    IF grossSalary > 50000 THEN
        SET tax = grossSalary * 0.10
    ELSE
        SET tax = grossSalary * 0.05
    END IF
    SET totalDeductions = pf + tax

    RETURN totalDeductions
END MODULE


MODULE DisplayPayslip(empName, basicSalary, allowances, grossSalary, deductions, netSalary)
    DISPLAY "----- EMPLOYEE PAYSLIP -----"
    DISPLAY "Employee Name   : " + empName
    DISPLAY "Basic Salary    : " + basicSalary
    DISPLAY "Allowances      : " + allowances
    DISPLAY "Gross Salary    : " + grossSalary
    DISPLAY "Deductions      : " + deductions
    DISPLAY "Net Salary      : " + netSalary
    DISPLAY "----------------------------"
END MODULE
```

---

## Sample Input & Output

- **Input:**
  - Employee Name: `Rahul`
  - Basic Salary: `40000`
- **Calculations:**
  - `Allowances` = `8000 (HRA) + 4000 (DA)` = `12000`
  - `Gross Salary` = `40000 + 12000` = `52000`
  - `Deductions` = `5200 (PF) + 5200 (10% Tax, since 52000 > 50000)` = `10400`
  - `Net Salary` = `52000 - 10400` = `41600`
- **Output:**
  ```text
  ----- EMPLOYEE PAYSLIP -----
  Employee Name   : Rahul
  Basic Salary    : 40000
  Allowances      : 12000
  Gross Salary    : 52000
  Deductions      : 10400
  Net Salary      : 41600
  ----------------------------
  ```

---

## Part 1: Steps in Flowgorithm

*(You can also open the provided `EXP8_Employee_Payroll.fprg` file directly in Flowgorithm to view and run it.)*

### Step 1: Create the 3 Sub-Modules (Functions)
1. Open **Flowgorithm**.
2. Click **Program → Add Function** in the top menu to create the first module:
   - **Function Name:** `CalculateAllowances`
   - **Parameters:** Click **Add** → Name: `basicSalary`, Type: `Real`
   - **Return Type:** `Real`, **Return Variable:** `totalAllowances` → Click **OK**.
   - Inside `CalculateAllowances`, click the arrow and add:
     1. **Declare:** `hra, da, totalAllowances` (Type: `Real`)
     2. **Assign:** `hra = basicSalary * 0.20`
     3. **Assign:** `da = basicSalary * 0.10`
     4. **Assign:** `totalAllowances = hra + da`
3. Click **Program → Add Function** again for the second module:
   - **Function Name:** `CalculateDeductions`
   - **Parameters:** Click **Add** → Name: `grossSalary`, Type: `Real`
   - **Return Type:** `Real`, **Return Variable:** `totalDeductions` → Click **OK**.
   - Inside `CalculateDeductions`, add:
     1. **Declare:** `pf, tax, totalDeductions` (Type: `Real`)
     2. **Assign:** `pf = grossSalary * 0.10`
     3. **If:** `grossSalary > 50000`
        - **True branch → Assign:** `tax = grossSalary * 0.10`
        - **False branch → Assign:** `tax = grossSalary * 0.05`
     4. **Assign:** `totalDeductions = pf + tax`
4. Click **Program → Add Function** again for the third module:
   - **Function Name:** `DisplayPayslip`
   - **Parameters:** Add `empName` (`String`), and `basicSalary`, `allowances`, `grossSalary`, `deductions`, `netSalary` (all `Real`)
   - **Return Type:** `None` → Click **OK**.
   - Inside `DisplayPayslip`, add **Output** blocks for each line of the payslip (example: `"Net Salary: " & netSalary`).

### Step 2: Build the `Main` Function
1. Use the top-left function dropdown to switch back to **Main**.
2. Click the arrow between **Main** and **End** and add these shapes in order:
   1. **Declare:** `empName` (`String`)
   2. **Declare:** `basicSalary, allowances, grossSalary, deductions, netSalary` (`Real`)
   3. **Output:** `"Enter Employee Name:"`
   4. **Input:** `empName`
   5. **Output:** `"Enter Basic Salary:"`
   6. **Input:** `basicSalary`
   7. **Assign:** `allowances = CalculateAllowances(basicSalary)`
   8. **Assign:** `grossSalary = basicSalary + allowances`
   9. **Assign:** `deductions = CalculateDeductions(grossSalary)`
   10. **Assign:** `netSalary = grossSalary - deductions`
   11. **Call:** `DisplayPayslip(empName, basicSalary, allowances, grossSalary, deductions, netSalary)`

### Step 3: Run, Set Black & White Display, and Save
1. Click the green **Run** (▶) button in the toolbar.
2. Type `Rahul` and `40000` when asked, and verify that Net Salary shows **41600**.
3. **For a Black & White diagram (no colors):** In Flowgorithm, colors are controlled by the app theme (not saved inside `.fprg`). Click **Edit → Choose Chart Colors** (or the **Color Scheme** dropdown in the toolbar) and select **Black & White / Monochrome** before taking screenshots or exporting an image.
4. Save the file (**File → Save As**) as `EXP8_Employee_Payroll.fprg`.

---

## Part 2: Steps in Draw.io

*(You can also open `EXP8_Employee_Payroll_Flowchart.drawio` in Draw.io to view the finished black-and-white diagram.)*

1. Open [app.diagrams.net](https://app.diagrams.net) and click **Create New Diagram → Blank Diagram → Create**.
2. Open the **Flowchart** shape library in the left panel. Keep all shapes **black and white** (white fill, black border, black text).
3. Draw the **Main Flowchart** on the left side from top to bottom:
   - **Start** (Oval)
   - **Input `empName`, `basicSalary`** (Parallelogram)
   - **`allowances = CalculateAllowances(basicSalary)`** (Predefined Process — rectangle with double vertical side lines)
   - **`grossSalary = basicSalary + allowances`** (Rectangle)
   - **`deductions = CalculateDeductions(grossSalary)`** (Predefined Process)
   - **`netSalary = grossSalary - deductions`** (Rectangle)
   - **`DisplayPayslip(...)`** (Predefined Process)
   - **End** (Oval)
4. Draw the 3 **Sub-Module Flowcharts** neatly to the right of Main:
   - **Module 1: `CalculateAllowances(basicSalary)`** → `hra = basicSalary * 0.20`, `da = basicSalary * 0.10`, `totalAllowances = hra + da` → `Return totalAllowances`.
   - **Module 2: `CalculateDeductions(grossSalary)`** → `pf = grossSalary * 0.10` → Decision Diamond `grossSalary > 50000?` (Yes: `tax = grossSalary * 0.10`; No: `tax = grossSalary * 0.05`) → `totalDeductions = pf + tax` → `Return totalDeductions`.
   - **Module 3: `DisplayPayslip(...)`** → Output Payslip Details (Parallelogram) → `Return`.
5. Connect all boxes top-to-bottom using black arrows (`1.5 pt`), and label the Yes/No arrows leaving the decision diamond.
6. Add a plain black text title at the top: `Modular Flowchart - Employee Payroll System`.
7. Save as `EXP8_Employee_Payroll_Flowchart.drawio` (**File → Save**) or export as PNG (**File → Export as → PNG**).

---

## Result & Conclusion

- Successfully designed and tested a modular Employee Payroll System with 1 Main module and 3 independent sub-modules (`CalculateAllowances`, `CalculateDeductions`, and `DisplayPayslip`).
- For a sample Basic Salary of `40000`, the system accurately computes Allowances (`12000`), Gross Salary (`52000`), Deductions (`10400`), and Net Salary (`41600`).

**Conclusion:** Thus, we developed a clean modular flowchart and pseudocode for an Employee Payroll System using Flowgorithm and Draw.io, demonstrating how modular design simplifies salary, allowance, and deduction calculations.
