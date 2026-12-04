# Experiment 2: Product Backlog & Sprint Backlog (Online Food Ordering App)

**Aim:** Prepare a Scrum Product Backlog and Sprint Backlog containing at least 8 user stories for an Online Food Ordering Application.  
**Tools:** Jira Software / Trello

---

## 1. Brief Theory & Rules

- **Scrum:** An Agile framework where work is delivered in short, fixed-length iterations called **sprints** (typically 1–4 weeks).
- **Product Backlog:** A single prioritized list of all desired product features, owned by the **Product Owner** (highest-priority items at the top).
- **Sprint Backlog:** The subset of stories committed for the current sprint, broken into tasks with **hour estimates**, owned by the **Development Team**.
- **User Story Format:** `As a <role>, I want <feature> so that <benefit>.`
- **INVEST Rule:** Every good story should be **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, and **T**estable.
- **Story Points & Acceptance Criteria:** Story points estimate relative effort/complexity using the Fibonacci sequence (`1, 2, 3, 5, 8, 13`), while **Acceptance Criteria** define the exact conditions required for a story to be marked **Done**.

---

## 2. Product Backlog (10 User Stories)

*(Prioritized top-to-bottom: High → Medium → Low; total = 47 story points)*

| ID | User Story | Priority | Points | Acceptance Criteria |
| --- | --- | --- | --- | --- |
| **US-01** | As a customer, I want to register and log in so that my orders are saved | High | 3 | OTP/email verification; wrong password shows an error |
| **US-02** | As a customer, I want to browse restaurants near me so that I can choose where to order | High | 5 | Filtered by location; shows rating and delivery time |
| **US-03** | As a customer, I want to search dishes by name or cuisine so that I find food quickly | High | 3 | Partial matches return results |
| **US-04** | As a customer, I want to add items to a cart so that I can order several dishes | High | 5 | Quantity can be changed; total updates live |
| **US-05** | As a customer, I want to pay by UPI/card or choose COD so that checkout is easy | High | 8 | Success creates an order; failure keeps the cart |
| **US-06** | As a customer, I want to track my order live so that I know when it arrives | Medium | 8 | `Placed → Preparing → Out for delivery → Delivered` |
| **US-07** | As a restaurant owner, I want to manage my menu so that customers see correct items | Medium | 5 | Add/edit/delete; mark out of stock |
| **US-08** | As a delivery partner, I want to accept and update deliveries so that orders reach customers | Medium | 5 | Accept/reject; update status |
| **US-09** | As a customer, I want to rate and review orders so that others can decide | Low | 2 | 1–5 stars plus text; one review per order |
| **US-10** | As an admin, I want to view sales reports so that I can monitor the business | Low | 3 | Daily/weekly totals; export CSV |

---

## 3. Sprint 1 Backlog (2 Weeks · 16 Story Points · 60 Hours)

**Sprint Goal:** *"A customer can sign up, find food and add it to the cart"*  
**Committed Stories:** `US-01` (3) + `US-02` (5) + `US-03` (3) + `US-04` (5) = **16 points**

| Story | Task | Owner | Estimate (hrs) |
| --- | --- | --- | --- |
| **US-01** | Design login/register screens | Member 1 | 6 |
| **US-01** | Build auth API with OTP | Member 2 | 10 |
| **US-02** | Restaurant table and location query | Member 3 | 8 |
| **US-02** | Restaurant list screen | Member 1 | 6 |
| **US-03** | Search API with partial match | Member 2 | 6 |
| **US-04** | Cart logic (add/remove/quantity) | Member 4 | 8 |
| **US-04** | Cart screen with live total | Member 4 | 6 |
| **All** | Unit testing and bug fixing | All | 10 |

---

## 4. How to Perform in Jira Software

### Setup
1. Open **[atlassian.com/software/jira](https://www.atlassian.com/software/jira)** → **Get it free** → sign in with your email/Google account → select **Jira**.
2. Choose **Scrum** template → **Use template** → select **Team-managed** → name the project `Online Food Ordering` → **Create project**.

### Build the Product Backlog
1. In the left sidebar, click **Backlog**.
2. At the bottom of the Backlog panel, click **+ Create**, enter each of the 10 stories (`US-01` to `US-10`) as **Story** issues, and press **Enter**.
3. Click each story to open its side panel:
   - Paste its **Acceptance Criteria** into **Description**.
   - Set **Priority** (`High` / `Medium` / `Low`) and **Story point estimate** (`3, 5, 8...`).
   - *(Tip: If Priority or Story point estimate is missing in a new Team-managed project, add them under **Project settings → Issue types → Story**.)*
4. Drag stories vertically so **High** priority items sit at the top. Take a **screenshot** (`Win + Shift + S` on Windows / `Cmd + Shift + 4` on Mac) → **Product Backlog output**.

### Build & Start Sprint 1
1. Above the backlog list, click **Create sprint** to create **Sprint 1**.
2. Drag **US-01, US-02, US-03, and US-04** into the **Sprint 1** box.
3. Open each story → click **Add child issue** (or **Create subtask**) → add its tasks from Section 3 → set **Assignee** and **Original estimate** (e.g., `6h`). *(Add "Unit testing and bug fixing" as a standalone **Task** inside Sprint 1 so it applies across all stories.)*
4. Click **Start sprint** → set **Duration** to `2 weeks` → enter the **Sprint goal** → click **Start**.
5. Return to **Backlog** and take a **screenshot** of the **Sprint 1** section → **Sprint Backlog output**.

---

## 5. Alternative: Trello (If Used in Lab)

1. Go to **[trello.com](https://trello.com)** → **Create board** named `Online Food Ordering`.
2. Create three lists: `Product Backlog`, `Sprint 1 Backlog`, and `Done`.
3. Add all 10 stories as cards in `Product Backlog`, attach colored labels (**Red** = High, **Yellow** = Medium, **Green** = Low), and add **Description** (acceptance criteria) + **Checklist** (tasks with hour estimates).
4. Drag `US-01` through `US-04` into `Sprint 1 Backlog` and capture screenshots of both lists.

---

## 6. Verification Checklist

- [ ] **10 user stories** created (meets the `≥ 8` requirement) in `As a <role>, I want <feature> so that <benefit>` format.
- [ ] Every story has **Priority**, **Story Points**, and **Acceptance Criteria**, ordered High → Low.
- [ ] **Sprint 1** contains 4 stories (`16` points), **8 tasks** (`60` hours total), owners, and a clear 2-week Sprint Goal.
- [ ] Screenshots saved for both **Product Backlog** and **Sprint 1 Backlog**.

---

## 7. Viva Questions & Answers

1. **Who owns the Product Backlog, and who owns the Sprint Backlog?**  
   The **Product Owner** owns and prioritizes the Product Backlog; the **Development Team** owns the Sprint Backlog.
2. **What is a Sprint Goal?**  
   A concise one-line objective describing what the sprint aims to deliver (e.g., *"A customer can sign up, find food and add it to the cart"*).
3. **Why use story points instead of hours for user stories?**  
   Story points measure relative effort, complexity, and uncertainty—which teams estimate more consistently than exact hours—while hours are reserved for individual sprint tasks.
4. **What is the difference between a Product Backlog and a Sprint Backlog?**  
   The Product Backlog holds all prioritized requirements for the entire product; the Sprint Backlog contains only the subset selected for the current sprint broken into tasks.
5. **What does INVEST stand for in user stories?**  
   **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, and **T**estable.
6. **What is the standard user story format, and why include acceptance criteria?**  
   Format: `As a <role>, I want <feature> so that <benefit>.` Acceptance criteria define testable conditions that verify when the story is truly complete.
7. **Why use the Fibonacci scale (`1, 2, 3, 5, 8, 13`) for story points?**  
   Larger gaps between higher numbers reflect greater uncertainty in estimating big tasks, preventing false precision.

---

**Visual Step-by-Step Guide:** See `EXP2_Jira_Backlog_Guide.pdf` in this folder for highlighted Jira Cloud screen mockups and numbered click-by-click steps for all 8 stages.
