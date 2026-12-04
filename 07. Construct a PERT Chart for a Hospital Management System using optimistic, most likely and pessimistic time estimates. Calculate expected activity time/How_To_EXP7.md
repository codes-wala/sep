# Experiment 7: PERT Chart for a Hospital Management System

**Aim:** To construct a PERT Chart for a Hospital Management System using optimistic, most likely, and pessimistic time estimates, and to calculate the expected activity time.

**Tools Required:**
- Microsoft Excel
- Draw.io (diagrams.net)

---

## Related Theory

**PERT (Program Evaluation and Review Technique)** is a simple project planning tool used to estimate how long a project will take when task durations are uncertain—such as developing a Hospital Management System. Instead of guessing a single time for each task, PERT uses three estimates: the **Optimistic time ($t_o$)** if everything goes smoothly, the **Most Likely time ($t_m$)** under normal conditions, and the **Pessimistic time ($t_p$)** if delays happen. These three values are combined using a weighted formula to find one realistic **Expected Time ($t_e$)** for every activity.

After finding the expected time for each task, we draw a **PERT Chart** by placing each activity in a box and connecting them with arrows to show which task comes next. By adding up the expected times along each route from start to finish, we find the **Critical Path**—the longest path through the chart. The total time of the Critical Path tells us the minimum time needed to complete the entire Hospital Management System, and any delay on this path will delay the whole project.

---

## Formula Used

$$\text{Expected Time } (t_e) = \frac{t_o + 4t_m + t_p}{6}$$

Where:
- **$t_o$** = Optimistic time (shortest possible time)
- **$t_m$** = Most likely time (normal time)
- **$t_p$** = Pessimistic time (longest possible time)

---

## Activity Table (Time in Weeks)

| ID | Activity Name | Predecessor | $t_o$ | $t_m$ | $t_p$ | Expected Time ($t_e$) |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: |
| **A** | Requirement Gathering | — | 1 | 2 | 3 | **2** |
| **B** | System Design | A | 2 | 3 | 4 | **3** |
| **C** | Patient & Doctor Module | B | 3 | 5 | 7 | **5** |
| **D** | Billing & Pharmacy Module | B | 2 | 3 | 4 | **3** |
| **E** | System Testing | C, D | 1 | 2 | 3 | **2** |
| **F** | Deployment | E | 1 | 2 | 3 | **2** |

**Finding the Critical Path:**
- **Path 1:** `A → B → C → E → F` = `2 + 3 + 5 + 2 + 2` = **14 weeks** *(Longest = Critical Path)*
- **Path 2:** `A → B → D → E → F` = `2 + 3 + 3 + 2 + 2` = **12 weeks**

---

## Part 1: Steps in MS Excel

1. Open **Microsoft Excel** and click **Blank workbook**.
2. In **Row 3**, type these column headings from **A3** to **G3**:
   - `A3`: **ID**
   - `B3`: **Activity Name**
   - `C3`: **Predecessor**
   - `D3`: **to**
   - `E3`: **tm**
   - `F3`: **tp**
   - `G3`: **Expected Time (te)**
3. In **Rows 4 to 9**, type the 6 activities (`A` to `F`) and their `to`, `tm`, `tp` numbers from the Activity Table above.
4. Click cell **G4**, type the formula below, and press **Enter**:
   ```excel
   =(D4+4*E4+F4)/6
   ```
5. Click cell **G4** again, grab the small square at the bottom-right corner of the cell, and **drag it down to G9**. Excel will calculate `te` for all 6 activities automatically.
6. Now calculate the two paths below the table:
   - In `B11` type `Path 1: A -> B -> C -> E -> F (Critical Path)` and in `C11` type `=G4+G5+G6+G8+G9` *(shows **14**)*.
   - In `B12` type `Path 2: A -> B -> D -> E -> F` and in `C12` type `=G4+G5+G7+G8+G9` *(shows **12**)*.
   - In `B13` type `Total Project Duration (Weeks)` and in `C13` type `=MAX(C11,C12)` *(shows **14**)*.
7. Press **Ctrl + S** and save the file as `EXP7_PERT_Calculation.xlsx`.

---

## Part 2: Steps in Draw.io

1. Open [app.diagrams.net](https://app.diagrams.net) and click **Create New Diagram → Blank Diagram → Create**.
2. From the left **General** panel, drag a **Rectangle** onto the page.
3. Double-click the box and type the first activity:
   ```text
   A: Requirement Gathering
   te = 2 weeks
   ```
4. Copy and paste this box (`Ctrl + C`, then `Ctrl + V`) 5 times to make boxes for **B, C, D, E, and F**, and edit the text in each box:
   - **B:** `B: System Design` / `te = 3 weeks`
   - **C:** `C: Patient & Doctor Module` / `te = 5 weeks`
   - **D:** `D: Billing & Pharmacy Module` / `te = 3 weeks`
   - **E:** `E: System Testing` / `te = 2 weeks`
   - **F:** `F: Deployment` / `te = 2 weeks`
5. Arrange the boxes from **left to right**:
   - `A` → `B` → place `C` (top) and `D` (bottom) in the middle → `E` → `F`.
6. Connect the boxes with arrows by hovering over a box and dragging the arrow to the next box:
   - `A → B`
   - `B → C` and `B → D`
   - `C → E` and `D → E`
   - `E → F`
7. Highlight the **Critical Path (`A → B → C → E → F`)** in black and white:
   - Select boxes `A, B, C, E, F` and the arrows between them.
   - In the right **Style** panel, increase the **Line Width** to **3 pt** (keep everything black and white).
   - Keep box `D` and its arrows thin (**1 pt**).
8. Add a simple text title at the top: `PERT Chart - Hospital Management System (Critical Path: A-B-C-E-F = 14 Weeks)`.
9. Save the file as `EXP7_PERT_Chart.drawio` (**File → Save**) or export it as an image (**File → Export as → PNG**).

---

## Result & Conclusion

- **Critical Path:** `A → B → C → E → F`
- **Expected Project Duration:** **14 weeks**

**Conclusion:** Thus, we calculated the expected activity times for a Hospital Management System using MS Excel and constructed a clean PERT Chart in Draw.io to identify the critical path and total project duration.
