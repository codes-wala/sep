# Experiment 12: Boundary Value Test Cases for Marks Validation (0 to 100)

**Aim:** To prepare Boundary Value Analysis (BVA) Test Cases in MS Excel for a program accepting marks between 0 and 100.

**Tool Required:**
- Microsoft Excel

---

## Related Theory

**Boundary Value Analysis (BVA)** is a black-box software testing technique that focuses on testing input values right at the **edges (boundaries)** of a valid input range rather than only in the middle. Experience in software testing shows that most programming bugs happen at boundary conditions—for example, when a developer accidentally writes `<` instead of `<=`, causing the minimum or maximum allowed number to be rejected.

For a single input variable ($n = 1$) accepting marks between **0 and 100** (inclusive), **Robust Boundary Value Analysis** generates **$6n + 1 = 7$ test cases**: just below minimum ($\text{Min} - 1 = -1$), minimum ($\text{Min} = 0$), just above minimum ($\text{Min} + 1 = 1$), a normal middle value ($\text{Nominal} = 50$), just below maximum ($\text{Max} - 1 = 99$), maximum ($\text{Max} = 100$), and just above maximum ($\text{Max} + 1 = 101$). Testing these 7 targeted values verifies that the program accepts all valid boundary marks and accurately rejects out-of-range marks.

---

## Validation Rule

- **Valid Marks Range:** `0` to `100` (inclusive)
  - If `0 <= Marks <= 100` → **Valid Marks**
  - If `Marks < 0` or `Marks > 100` → **Invalid Marks**

---

## Table 1: Boundary Values Identified

| Boundary Type | Formula | Test Value | Expected Validity |
| :--- | :--- | :-: | :-: |
| **Just Below Minimum** | Min - 1 | -1 | Invalid |
| **Minimum** | Min | 0 | Valid |
| **Just Above Minimum** | Min + 1 | 1 | Valid |
| **Nominal (Middle)** | (Min + Max) / 2 | 50 | Valid |
| **Just Below Maximum** | Max - 1 | 99 | Valid |
| **Maximum** | Max | 100 | Valid |
| **Just Above Maximum** | Max + 1 | 101 | Invalid |

---

## Table 2: Boundary Value Test Cases

| Test Case ID | Boundary Type | Test Scenario | Input Marks | Expected Result | Actual Result | Status |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: |
| **TC01** | Min - 1 | Marks just below lower boundary | -1 | Invalid Marks | Invalid Marks | Pass |
| **TC02** | Min | Marks at exact lower boundary | 0 | Valid Marks | Valid Marks | Pass |
| **TC03** | Min + 1 | Marks just above lower boundary | 1 | Valid Marks | Valid Marks | Pass |
| **TC04** | Nominal | Marks at middle of valid range | 50 | Valid Marks | Valid Marks | Pass |
| **TC05** | Max - 1 | Marks just below upper boundary | 99 | Valid Marks | Valid Marks | Pass |
| **TC06** | Max | Marks at exact upper boundary | 100 | Valid Marks | Valid Marks | Pass |
| **TC07** | Max + 1 | Marks just above upper boundary | 101 | Invalid Marks | Invalid Marks | Pass |

---

## Step-by-Step Procedure in MS Excel

*(You can also open the provided `EXP12_Boundary_Value_Testing.xlsx` file directly to check the finished sheet and live formulas.)*

### Step 1: Open Excel and Add the Title
1. Open **Microsoft Excel** and click **Blank workbook**.
2. In cell **A1**, type: `Boundary Value Analysis (BVA) - Marks Validation (0 to 100)`
3. In cell **A2**, type: `Validation Rule: Valid Marks = 0 to 100 (inclusive) | Robust BVA: 6n + 1 = 7 Test Cases`

### Step 2: Create Table 1 (Boundary Values Identified)
1. In cell **A4**, type: `Table 1: Boundary Values Identified`
2. In **Row 5**, type the headings from **A5** to **D5**:
   - `A5`: **Boundary Type**
   - `B5`: **Formula**
   - `C5`: **Test Value**
   - `D5`: **Expected Validity**
3. In **Rows 6 to 12**, enter the 7 boundary values (`-1, 0, 1, 50, 99, 100, 101`) from **Table 1** above.

### Step 3: Create Table 2 (Boundary Value Test Cases)
1. In cell **A14**, type: `Table 2: Boundary Value Test Cases`
2. In **Row 15**, type the headings from **A15** to **G15**:
   - `A15`: **Test Case ID**
   - `B15`: **Boundary Type**
   - `C15`: **Test Scenario**
   - `D15`: **Input Marks**
   - `E15`: **Expected Result**
   - `F15`: **Actual Result**
   - `G15`: **Status**
3. In **Rows 16 to 22**, enter columns **A through E** (`TC01` to `TC07`) from **Table 2** above.

### Step 4: Add Automatic Validation Formulas (Actual Result & Status)
1. Click cell **F16** (Actual Result for `TC01`), type the formula below, and press **Enter**:
   ```excel
   =IF(AND(D16>=0,D16<=100),"Valid Marks","Invalid Marks")
   ```
2. Click cell **G16** (Status for `TC01`), type the formula below, and press **Enter**:
   ```excel
   =IF(E16=F16,"Pass","Fail")
   ```
3. Select **F16 and G16** together, grab the small square at the bottom-right corner (fill handle), and **drag down to Row 22**. All 7 test cases will evaluate automatically.

### Step 5: Add the Test Summary
1. In **B24**, type `Total Test Cases` → in **C24**, type `=COUNTA(A16:A22)` *(shows **7**)*.
2. In **B25**, type `Passed` → in **C25**, type `=COUNTIF(G16:G22,"Pass")` *(shows **7**)*.
3. In **B26**, type `Failed` → in **C26**, type `=COUNTIF(G16:G22,"Fail")` *(shows **0**)*.

### Step 6: Format and Save
1. Select each table, apply **All Borders** from the Home tab, and bold the header rows.
2. Press **Ctrl + S** and save the file as `EXP12_Boundary_Value_Testing.xlsx`.

---

## Result & Conclusion

- Identified **7 Robust Boundary Values** (`-1, 0, 1, 50, 99, 100, 101`) for marks ranging from `0` to `100`.
- Prepared and verified **7 Boundary Value Test Cases** (`TC01`–`TC07`) in MS Excel with live validation formulas; **7 Passed, 0 Failed**.

**Conclusion:** Thus, we successfully prepared and executed Boundary Value Test Cases in MS Excel for a program accepting marks between 0 and 100, confirming that both valid boundary inputs and invalid out-of-range inputs are handled accurately.
