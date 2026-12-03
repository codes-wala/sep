# Experiment 14: Statement Coverage and Branch Coverage

**Aim:** Develop a test plan and perform statement coverage and branch coverage testing for a given program.

**Verified:** Tested with Python 3.12.10 and coverage.py 7.18.0. All four tests passed; the complete plan achieved 100% statement coverage and 100% branch coverage. Five deliberately incorrect versions were also checked, and the tests detected all five.

## Related theory

Statement coverage measures how much executable code runs during testing: **Statement coverage = (executed statements ÷ total executable statements) × 100**. It helps find code that no test has exercised. In this experiment, each executable statement occupies its own line, so coverage.py's executable-line measurement is suitable. Comments and blank lines are not counted. Executing every statement does not necessarily mean that every decision outcome has been tested.

Branch coverage checks the possible outcomes of decisions: **Branch coverage = (executed branch outcomes ÷ total branch outcomes) × 100**. Each `if` in this program has two outcomes: True enters its body, while False skips it, even without an `else`. Two `if` statements therefore create four branch outcomes. A test plan specifies the inputs and expected results needed to exercise them. Full coverage shows that the selected code was exercised; correct expected-result checks are still needed, and coverage alone does not prove a program is bug-free. See the [official coverage explanation](https://coverage.readthedocs.io/en/latest/branch.html).

## 1. Understand the program and test plan

The experiment title does not specify a particular program, so this example uses a **fee calculator**. The starting fee is **100**. Students receive a discount of **20**; coupon holders receive another discount of **10**. Both discounts apply when both conditions are True.

**Scope:** Test `calculate_fee` with Boolean inputs (`True` means yes; `False` means no). Input validation and a graphical interface are outside this example.

**Decisions:** D1 = `if is_student`; D2 = `if has_coupon`.

| Test | Student? | Coupon? | Expected fee | D1 / D2 outcomes |
| --- | --- | --- | --- | --- |
| TC1: Both discounts | True | True | 70 | True / True |
| TC2: Student only | True | False | 80 | True / False |
| TC3: Coupon only | False | True | 90 | False / True |
| TC4: No discounts | False | False | 100 | False / False |

**Execution plan:** Run TC1 to measure statement coverage; run TC1 again with branch measurement; then run all four tests to complete coverage. **Pass criteria:** all four expected fees match, no statements are missed, and all four branch outcomes are exercised.

## 2. Set up in VS Code

1. Create a folder named **SEP_Exp14** on your Desktop. Place the supplied **exp14.py** file inside it, keeping that filename.
2. Open VS Code → **File → Open Folder** → select **SEP_Exp14**. Trust this folder if prompted. Click **exp14.py** in the left panel to view the code.
3. Select **Terminal → New Terminal**. Type `python --version` and press **Enter**. It should display Python 3. If only `py --version` works, replace `python` with `py` in every command below.
4. With an internet connection, run this once to install the measurement tool:

   ```text
   python -m pip install coverage==7.18.0
   ```

Use the **VS Code terminal** for the remaining commands, not IDLE's `>>>` shell. Running the file with IDLE's F5 runs the tests but does not collect coverage.

## 3. Code in exp14.py

The supplied file already contains this complete code. If creating it manually, select **File → New Text File**, paste the code, then press **Ctrl+S** and save it as **exp14.py** inside **SEP_Exp14**. Preserve the indentation.

```python
# Experiment 14: Statement coverage and branch coverage
import unittest  # pragma: no cover


def calculate_fee(is_student, has_coupon):
    fee = 100
    if is_student:
        fee -= 20
    if has_coupon:
        fee -= 10
    return fee


# Exclude only the test machinery from the coverage report.
# Every statement and branch in calculate_fee remains measured.
class TestFee(unittest.TestCase):  # pragma: no cover
    def test_both_discounts(self):
        self.assertEqual(calculate_fee(True, True), 70)

    def test_student_only(self):
        self.assertEqual(calculate_fee(True, False), 80)

    def test_coupon_only(self):
        self.assertEqual(calculate_fee(False, True), 90)

    def test_no_discounts(self):
        self.assertEqual(calculate_fee(False, False), 100)


if __name__ == "__main__":  # pragma: no cover
    unittest.main(verbosity=2)
```

`assertEqual(actual, expected)` checks each calculated fee. The `# pragma: no cover` comments exclude the testing machinery from the report, so it measures the fee calculator. **No calculator logic is excluded.** Such comments do not stop code from running; see [coverage exclusion rules](https://coverage.readthedocs.io/en/latest/excluding.html).

## 4. Measure statement coverage using TC1

Run these commands **one at a time**, pressing Enter after each:

```text
python -m coverage run exp14.py TestFee.test_both_discounts
python -m coverage report -m
```

The first command runs only TC1. Expect `Ran 1 test` and `OK`, then this report row:

```text
Name       Stmts   Miss  Cover   Missing
exp14.py       7      0   100%
```

**Explanation:** TC1 enters both `if` bodies, executing every calculator statement. The tool counts the function definition plus its six body statements: **7/7 × 100 = 100% statement coverage**. However, neither decision has been False yet.

## 5. Measure branch coverage using the same TC1

```text
python -m coverage run --branch exp14.py TestFee.test_both_discounts
python -m coverage report -m
```

Expect `Ran 1 test`, `OK`, and:

```text
Name       Stmts   Miss Branch BrPart  Cover   Missing
exp14.py       7      0      4      2    82%   7->9, 9->11
```

**Explanation:** Only D1=True and D2=True ran. Both False outcomes are missing, so **branch coverage = 2/4 × 100 = 50%**, while statement coverage remains 100%.

**Why does the report say 82%?** With `--branch`, `Cover` combines statements and branch outcomes: **(7 + 2)/(7 + 4) × 100 ≈ 82%**. It is not the branch-only percentage. `Branch` is the total number of branch outcomes; `BrPart` counts outcomes missing from decisions that were reached. The arrows identify untested jumps between source lines. This combined calculation is described in the [coverage documentation](https://coverage.readthedocs.io/en/latest/branch.html).

## 6. Run the complete plan and verify full coverage

```text
python -m coverage run --branch exp14.py
python -m coverage report -m
```

Expect four test lines ending in `ok`, followed by:

```text
Ran 4 tests in 0.002s

OK
```

The time may differ. The report should show:

```text
Name       Stmts   Miss Branch BrPart  Cover   Missing
exp14.py       7      0      4      0   100%
```

Both True and False outcomes now run for each decision. **Statement coverage = 7/7 = 100%; branch coverage = 4/4 = 100%.** The empty `Missing` column confirms there are no uncovered statements or branches. Each `coverage run` command above starts a fresh measurement; do not add `--append`.

Take screenshots of the reports from Steps 4, 5 and 6 for your practical record. Reports also include separator lines and a `TOTAL` row, omitted here for brevity.

## 7. Quick fixes and result

- **“No module named coverage”**: repeat Step 2's installation command using the same `python` or `py` command you use to run coverage.
- **“Can't open file” / “No file to run”**: ensure the terminal is in **SEP_Exp14**. Type `dir` and check that `exp14.py` appears; otherwise reopen that folder and create a new terminal.
- **“No data to report”**: run the preceding `coverage run` command successfully before requesting the report.
- **`FAILED`, `SyntaxError` or unexpected counts**: compare your file with the complete code above, preserve its indentation and exclusion comments, save, and repeat the relevant step. Line numbers can change if you insert blank lines.

**Result to write after verification:** “Developed and executed a four-case test plan for a fee calculator. A single test achieved 100% statement coverage but only 50% branch coverage. The complete test plan passed all four tests and achieved 100% statement coverage and 100% branch coverage.”

**Viva takeaway:** 100% statement coverage does not guarantee 100% branch coverage, because a decision's False outcome may remain untested even when every statement has run.
