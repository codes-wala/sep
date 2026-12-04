# Experiment 11: Equivalence Class Test Cases for a Student Admission Form

**Aim:** To prepare Equivalence Class Test Cases in MS Excel for a Student Admission Form with age and percentage validation.

**Tool Required:**
- Microsoft Excel

---

## Related Theory

**Equivalence Class Partitioning (ECP)** is a black-box software testing technique used to reduce the total number of test cases while still maintaining strong test coverage. Instead of testing every single possible input value (which is slow and impractical), all possible inputs are divided into logical groups called **equivalence classes**—where every value inside a group is expected to behave the same way. By picking just one representative value from each **valid class** and each **invalid class**, testers can quickly find input validation errors with minimal effort.

In a **Student Admission Form**, applicants must meet specific eligibility rules before their form is accepted—such as having a valid **Age** (17 to 25 years) and a valid **Percentage** (60% to 100%). Using Equivalence Class Partitioning, each field is split into three partitions: below the minimum limit (invalid), within the allowed range (valid), and above the maximum limit (invalid). Testing combinations of these partitions verifies that the admission form accepts eligible students and properly rejects invalid ages or percentages.

---

## Admission Form Validation Rules

- **Age:** Must be between **17 and 25** years (inclusive).
- **Percentage:** Must be between **60% and 100%** (inclusive).
- **Admission Decision:**
  - Both Age and Percentage valid → **Accepted**
  - Only Age invalid → **Rejected - Invalid Age**
  - Only Percentage invalid → **Rejected - Invalid Percentage**
  - Both Age and Percentage invalid → **Rejected - Both Invalid**

---

## Table 1: Equivalence Classes

| Class ID | Input Field | Class Type | Condition / Range | Sample Value |
| :-: | :--- | :-: | :--- | :-: |
| **EC1** | Age | Invalid | Age < 17 | 15 |
| **EC2** | Age | Valid | 17 ≤ Age ≤ 25 | 20 |
| **EC3** | Age | Invalid | Age > 25 | 30 |
| **EC4** | Percentage | Invalid | Percentage < 60 | 45 |
| **EC5** | Percentage | Valid | 60 ≤ Percentage ≤ 100 | 78 |
| **EC6** | Percentage | Invalid | Percentage > 100 | 110 |

---

## Table 2: Equivalence Class Test Cases

| Test Case ID | Classes Covered | Test Scenario | Age | Percentage | Expected Result | Actual Result | Status |
| :-: | :-: | :--- | :-: | :-: | :--- | :--- | :-: |
| **TC01** | EC2, EC5 | Valid Age and Valid Percentage | 20 | 78 | Accepted | Accepted | Pass |
| **TC02** | EC1, EC5 | Age below minimum (< 17), Valid Percentage | 15 | 78 | Rejected - Invalid Age | Rejected - Invalid Age | Pass |
| **TC03** | EC3, EC5 | Age above maximum (> 25), Valid Percentage | 30 | 78 | Rejected - Invalid Age | Rejected - Invalid Age | Pass |
| **TC04** | EC2, EC4 | Valid Age, Percentage below minimum (< 60) | 20 | 45 | Rejected - Invalid Percentage | Rejected - Invalid Percentage | Pass |
| **TC05** | EC2, EC6 | Valid Age, Percentage above maximum (> 100) | 20 | 110 | Rejected - Invalid Percentage | Rejected - Invalid Percentage | Pass |
| **TC06** | EC1, EC4 | Both Age and Percentage below minimum | 14 | 40 | Rejected - Both Invalid | Rejected - Both Invalid | Pass |
| **TC07** | EC3, EC6 | Both Age and Percentage above maximum | 28 | 105 | Rejected - Both Invalid | Rejected - Both Invalid | Pass |

---

## Step-by-Step Procedure in MS Excel

*(You can also open the provided `EXP11_Equivalence_Class_Testing.xlsx` file directly to check the finished sheet and live formulas.)*

### Step 1: Open Excel and Add the Title
1. Open **Microsoft Excel** and click **Blank workbook**.
2. In cell **A1**, type: `Equivalence Class Testing - Student Admission Form`
3. In cell **A2**, type: `Validation Rules: Valid Age = 17 to 25 years | Valid Percentage = 60% to 100%`

### Step 2: Create Table 1 (Equivalence Classes)
1. In cell **A4**, type: `Table 1: Equivalence Classes`
2. In **Row 5**, type the column headings from **A5** to **E5**:
   - `A5`: **Class ID**
   - `B5`: **Input Field**
   - `C5`: **Class Type**
   - `D5`: **Condition / Range**
   - `E5`: **Sample Value**
3. In **Rows 6 to 11**, enter the 6 equivalence classes (`EC1` to `EC6`) from **Table 1** above.

### Step 3: Create Table 2 (Test Cases)
1. In cell **A13**, type: `Table 2: Equivalence Class Test Cases`
2. In **Row 14**, type the column headings from **A14** to **H14**:
   - `A14`: **Test Case ID**
   - `B14`: **Classes Covered**
   - `C14`: **Test Scenario**
   - `D14`: **Age**
   - `E14`: **Percentage**
   - `F14`: **Expected Result**
   - `G14`: **Actual Result**
   - `H14`: **Status**
3. In **Rows 15 to 21**, type columns **A through F** (`TC01` to `TC07`) from **Table 2** above.

### Step 4: Add Automatic Validation Formulas (Actual Result & Status)
1. Click cell **G15** (Actual Result for `TC01`), type the formula below, and press **Enter**:
   ```excel
   =IF(AND(D15>=17,D15<=25,E15>=60,E15<=100),"Accepted",IF(AND(OR(D15<17,D15>25),OR(E15<60,E15>100)),"Rejected - Both Invalid",IF(OR(D15<17,D15>25),"Rejected - Invalid Age","Rejected - Invalid Percentage")))
   ```
2. Click cell **H15** (Status for `TC01`), type the formula below, and press **Enter**:
   ```excel
   =IF(F15=G15,"Pass","Fail")
   ```
3. Select **G15 and H15** together, grab the small square at the bottom-right corner (fill handle), and **drag down to Row 21**. All 7 test cases will evaluate automatically.

### Step 5: Add the Test Summary
1. In **B23**, type `Total Test Cases` → in **C23**, type `=COUNTA(A15:A21)` *(shows **7**)*.
2. In **B24**, type `Passed` → in **C24**, type `=COUNTIF(H15:H21,"Pass")` *(shows **7**)*.
3. In **B25**, type `Failed` → in **C25**, type `=COUNTIF(H15:H21,"Fail")` *(shows **0**)*.

### Step 6: Format and Save
1. Select each table and apply **All Borders** from the Home tab, and bold the header rows so it looks neat for printing.
2. Press **Ctrl + S** and save the file as `EXP11_Equivalence_Class_Testing.xlsx`.

---

## Result & Conclusion

- Identified **6 Equivalence Classes** (2 Valid: `EC2, EC5` and 4 Invalid: `EC1, EC3, EC4, EC6`) for Age and Percentage validation.
- Prepared and verified **7 Equivalence Class Test Cases** (`TC01`–`TC07`) in MS Excel with live validation formulas; **7 Passed, 0 Failed**.

**Conclusion:** Thus, we successfully prepared and executed Equivalence Class Test Cases for a Student Admission Form with age and percentage validation in MS Excel, verifying both valid and invalid input partitions cleanly and efficiently.
