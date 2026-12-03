# Exp 19: ECP & BVA Test Cases, Railway Ticket Booking (MS Excel)

## Aim
Design Equivalence Class and Boundary Value test cases for passenger age and ticket quantity validation.

## Rules assumed
- Age: whole number 1 to 120
- Quantity: whole number 1 to 6

## Sheet layout (sheet name: Exp19)
| Cells | Content |
|---|---|
| A1 | Title |
| A4:B7 | Min Age 1, Max Age 120, Min Quantity 1, Max Quantity 6 |
| A10:F16 | Equivalence class table |
| A19:H34 | Test cases: TC ID, Technique, Age, Quantity, Expected, Actual, Status, Covers |
| A36:B38 | Total, Passed, Failed |

## Equivalence classes (rows 11 to 16)
| EC | Input | Type | Value | Condition | Expected Outcome |
|---|---|---|---|---|---|
| EC1 | Age | Valid | 35 | Age from 1 to 120 | Accepted |
| EC2 | Age | Invalid | -5 | Age less than 1 | Rejected: invalid age |
| EC3 | Age | Invalid | 150 | Age greater than 120 | Rejected: invalid age |
| EC4 | Quantity | Valid | 3 | Quantity from 1 to 6 | Accepted |
| EC5 | Quantity | Invalid | -2 | Quantity less than 1 | Rejected: invalid quantity |
| EC6 | Quantity | Invalid | 10 | Quantity greater than 6 | Rejected: invalid quantity |

Write conditions in words. Typing "1-120" can turn into a date.

## Test cases (rows 20 to 34)
Type TC ID, Technique, Age, Quantity and Expected Result.

| TC | Tech | Age | Qty | Expected Result |
|---|---|---|---|---|
| TC01 | ECP | 35 | 3 | Accepted |
| TC02 | ECP | -5 | 3 | Rejected: invalid age |
| TC03 | ECP | 150 | 3 | Rejected: invalid age |
| TC04 | ECP | 35 | -2 | Rejected: invalid quantity |
| TC05 | ECP | 35 | 10 | Rejected: invalid quantity |
| TC06 | BVA | 0 | 3 | Rejected: invalid age |
| TC07 | BVA | 1 | 3 | Accepted |
| TC08 | BVA | 120 | 3 | Accepted |
| TC09 | BVA | 121 | 3 | Rejected: invalid age |
| TC10 | BVA | 35 | 0 | Rejected: invalid quantity |
| TC11 | BVA | 35 | 1 | Accepted |
| TC12 | BVA | 35 | 6 | Accepted |
| TC13 | BVA | 35 | 7 | Rejected: invalid quantity |
| TC14 | BVA | 1 | 1 | Accepted |
| TC15 | BVA | 120 | 6 | Accepted |

## Formulas
| Cell | Formula |
|---|---|
| F20 (fill down to F34), simulated system | `=IF(AND(C20>=$B$4,C20<=$B$5),IF(AND(D20>=$B$6,D20<=$B$7),"Accepted","Rejected: invalid quantity"),"Rejected: invalid age")` |
| G20 (fill down to G34) | `=IF(F20="","",IF(E20=F20,"Pass","Fail"))` |
| B36 | `=COUNTA(A20:A34)` |
| B37 | `=COUNTIF(G20:G34,"Pass")` |
| B38 | `=COUNTIF(G20:G34,"Fail")` |

Fill down: select the range and press **Cmd + D**.

## Procedure
1. Open Excel and rename the sheet to Exp19.
2. Enter the limits in B4:B7.
3. Build the equivalence class table.
4. Enter the 15 test cases with their Expected Results.
5. Add the Actual Result formula (F) and fill it down.
6. Add the Status formula (G) and fill it down.
7. Format: bold headers, fill colour, All Borders, AutoFit column width.
8. Conditional formatting on G20:G34: Home → Conditional Formatting → Highlight Cells Rules → Equal To. Use Pass with a green fill and Fail with a red fill.
9. Add the totals and save with Cmd + S as Exp19.xlsx.

## Demo for the examiner
Change Max Age (B5) from 120 to 100. TC08 and TC15 turn to **Fail**, because age 120 is now rejected. Change it back afterwards.

## Output
Total 15, Passed 15, Failed 0.

## Result
Equivalence class and boundary value test cases were designed and executed in MS Excel for the Railway Ticket Booking System.

---

## Viva Theory (basic)

**Software testing:** checking software to find defects and confirm that it meets requirements.

**Test case:** a set of inputs, conditions and an expected result used to check one behaviour.

**Black-box testing:** testing without looking at the code. You only give input and check output. ECP and BVA are black-box techniques.

**Equivalence Class Partitioning (ECP):**
- Divide the input values into groups (classes) where all values should behave the same way.
- Test one representative value per class.
- Valid class: inputs the system should accept. Invalid class: inputs it should reject.
- Benefit: fewer test cases with good coverage.

**Boundary Value Analysis (BVA):**
- Defects often occur at the edges of a range.
- Test at the boundaries: min-1, min, max, max+1. Optionally also min+1 and max-1.
- For age 1 to 120: 0, 1, 120, 121. For quantity 1 to 6: 0, 1, 6, 7.

**Why use both:** ECP covers the whole input space, and BVA catches edge errors that ECP misses.

**Expected vs Actual result:** expected is what the system should do, and actual is what it did. If they match the test is Pass, otherwise Fail.

**Limitations:** it does not test combinations of inputs thoroughly, and it relies on the requirements being correct.

## Viva Q&A
1. **ECP vs BVA?** ECP tests one value per class. BVA tests the edges of the classes.
2. **Why test 0 and 121?** They are just outside the valid range and catch off-by-one errors (`<` written instead of `<=`).
3. **Why one value per class?** The system treats every value in a class the same way.
4. **How many equivalence classes for age?** Three: below 1 (invalid), 1 to 120 (valid) and above 120 (invalid). Non-numeric input can be a fourth.
5. **What is a boundary value?** A value at the minimum or maximum of a range, or just beside it.
6. **What does your Status formula do?** It compares Expected and Actual and shows Pass if they are equal, otherwise Fail.
7. **Is this white-box or black-box?** Black-box, because it uses no knowledge of the code.