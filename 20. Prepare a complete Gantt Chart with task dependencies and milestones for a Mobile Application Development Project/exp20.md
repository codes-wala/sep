# Exp 20: Gantt Chart, Mobile App Development (MS Excel)

## Aim
Prepare a Gantt chart with task dependencies and milestones.

## Step 1: Type the data (sheet name: Exp20)
| Cell | Type |
|---|---|
| A1 | Mobile App Development - Gantt Chart |
| A3 | Start Date |
| B3 | 5-Jan-2026 |

Headers in **A5:F5**: `ID | Task | Duration | Predecessor | Start | End`

Tasks in **A6:D13**:

| ID | Task | Duration | Predecessor |
|---|---|---|---|
| 1 | Requirements | 3 | None |
| 2 | UI Design | 4 | 1 |
| 3 | Backend Development | 5 | 1 |
| 4 | Frontend Development | 6 | 2 |
| 5 | Testing | 4 | 3 and 4 |
| M1 | Testing Complete | 0 | 5 |
| 6 | Release to Play Store | 2 | M1 |
| M2 | App Released | 0 | 6 |

Write "3 and 4", not "3,4". Milestones have duration 0.

## Step 2: Formulas
| Cell | Formula |
|---|---|
| E6 | `=B3` |
| E7 | `=F6+1` |
| E8 | `=F6+1` |
| E9 | `=F7+1` |
| E10 | `=MAX(F8,F9)+1` |
| E11 | `=F10` |
| E12 | `=F11+1` |
| E13 | `=F12` |
| F6 (fill down to F13) | `=IF(C6=0,E6,E6+C6-1)` |

Format E6:F13 as dates: **Cmd + 1 → Date**. If you see numbers like 46027, the cells are not formatted as dates.

## Step 3: Gantt grid
1. G5: `=B3`
2. H5: `=G5+1`, then select G5:Y5 and press **Cmd + R**.
3. Select G5:Y5, press **Cmd + 1 → Custom** and enter `d-mmm`.
4. Select columns G to Y and set the width to about 5 (Home → Format → Column Width).

## Step 4: Colour the bars
Select **G6:Y13** with the active cell at G6. Go to Home → Conditional Formatting → New Rule → Use a formula.

| Rule | Formula | Fill |
|---|---|---|
| Task bar | `=AND($C6>0,G$5>=$E6,G$5<=$F6)` | Blue |
| Milestone | `=AND($C6=0,G$5=$E6)` | Orange |

## Step 5: Finish
- Bold the headers and add All Borders.
- Add a legend: blue = task, orange = milestone.
- Save with Cmd + S as Exp20.xlsx.

## Demo for the examiner
Change Frontend duration (C9) from 6 to 10. Testing, M1, Release and M2 shift automatically. Change it back afterwards.

## Expected output
| Task | Start | End |
|---|---|---|
| Requirements | 05-Jan | 07-Jan |
| UI Design | 08-Jan | 11-Jan |
| Backend Development | 08-Jan | 12-Jan |
| Frontend Development | 12-Jan | 17-Jan |
| Testing | 18-Jan | 21-Jan |
| M1 | 21-Jan | 21-Jan |
| Release | 22-Jan | 23-Jan |
| M2 | 23-Jan | 23-Jan |

## Procedure (for record)
1. Open a new workbook and rename the sheet to Exp20.
2. Enter the start date and the task list with durations and predecessors.
3. Write the Start formulas, using each predecessor's End date.
4. Write the End formula (Start + Duration - 1).
5. Create the date timeline across the columns.
6. Apply conditional formatting for task bars and milestones.
7. Add formatting and a legend, and save.

## Result
A Gantt chart with task dependencies and milestones was prepared in MS Excel.

---

## Viva Theory (basic)

**Gantt chart:** a bar chart that shows project tasks on a timeline. Each bar shows when a task starts, how long it lasts and when it ends. It was developed by Henry Gantt.

**Task and duration:** a task is a unit of work. Duration is the time it takes.

**Dependency:** a task that can start only after another finishes. Types:
- **Finish-to-Start (FS):** B starts after A finishes. This is the most common type, and the one used here.
- **Start-to-Start (SS):** B starts when A starts.
- **Finish-to-Finish (FF):** B finishes when A finishes.
- **Start-to-Finish (SF):** B finishes when A starts. It is rare.

**Predecessor:** the task that must finish first. A **successor** is the task that follows it.

**Milestone:** a zero-duration marker for an important checkpoint, such as "Testing Complete". It is shown as a diamond or a single colour.

**Parallel tasks:** tasks that run at the same time. Here, UI Design and Backend run together.

**Critical path:** the longest chain of dependent tasks. It decides the project end date, and a delay on it delays the whole project. Here it is 1 → 2 → 4 → 5 → M1 → 6 → M2.

**Slack (float):** how long a task can be delayed without delaying the project. Backend has slack, because it finishes on 12-Jan while Frontend finishes on 17-Jan.

**WBS (Work Breakdown Structure):** splitting the project into smaller tasks.

**Calendar days vs working days:** this sheet uses calendar days, so weekends are not skipped. `WORKDAY()` would skip weekends.

**Excel vs MS Project:** Excel needs manual formulas. MS Project does dependencies, critical path and resources automatically.

## Viva Q&A
1. **What does a Gantt chart show?** Tasks as bars on a timeline, with their overlaps and dependencies.
2. **How do the dates update automatically?** Each Start formula uses its predecessor's End cell, and End is Start plus Duration minus 1.
3. **Why MAX in the Testing start?** Testing has two predecessors, so it starts after the later one ends.
4. **What is a milestone and why is its duration 0?** It marks an event, not work, so it takes no time.
5. **Which tasks are parallel?** UI Design and Backend (both start after Requirements).
6. **Is the Predecessor column used in calculation?** No, it is only a label. The real dependencies are in the Start formulas.
7. **How are the bars drawn?** Conditional formatting colours a cell if its date lies between the task's Start and End.
8. **What is the critical path?** The longest chain, which sets the end date: 1 → 2 → 4 → 5 → M1 → 6 → M2.