# Experiment 15: Scrum Board for a Library Management Application

**Aim:** Create a Scrum board with **To Do, In Progress and Done** columns and allocate tasks for a Library Management Application using **Jira**.

**Requirements:** A browser, internet connection and **only your own Jira account**. This guide is for a **solo practical exam** using a **team-managed Scrum software space**. No coding or other participants' accounts are required.

**Interface note:** New Jira screens may say **Space**, **Work item** and **Title**; older screens may say **Project**, **Issue** and **Summary**. They refer to the corresponding items in these instructions. Steps were checked against Atlassian's documentation; they have not been executed in your account.

## Related theory

Scrum is an Agile framework in which a team works toward a goal during a fixed period called a sprint. The product backlog contains work that may be needed, and selected work is planned for a sprint. A Scrum board helps the team see the progress of that work. **To Do** means work has not started, **In Progress** means someone is working on it, and **Done** means the agreed completion criteria have been met.

Jira represents work as cards called work items. Each card can contain a title, description, assignee and status. The assignee identifies the person responsible for the task, while its status determines its board column. For a Library Management Application, tasks can cover book records, membership, issuing books, returns and fines. Assigning these tasks and updating their statuses makes responsibilities and progress visible. In a Scrum setup, tasks must belong to a started sprint to appear on its active board. [Jira board basics](https://support.atlassian.com/jira-software-cloud/docs/get-started-with-team-managed-projects/)

## 1. Sign in to Jira

1. If your college provides Jira access, open its Jira website and sign in using the supplied account.
2. Otherwise, open [Jira's free signup page](https://www.atlassian.com/software/jira/free), choose the free signup option and create an Atlassian account using your email or an available sign-in provider.
3. Complete any email verification. Follow the setup prompts to create your Jira site; if asked for a site name, choose an available name such as `sep-library-yourname`.
4. Open **Jira** after setup. Choose the **Free** option if asked to select a plan. Skip optional integrations or sample work if offered.

## 2. Create the Scrum space/project

1. In Jira's navigation, find **Spaces → Create space**. On older screens, use **Projects → Create project**.
2. In the template library, choose **Software development → Scrum**, then **Use template**. Select **Team-managed** when asked. The order of these choices may vary.
3. Enter **Library Management Application** as the name. If a key field is available, use **LIB**; otherwise keep Jira's generated key.
4. Keep the default work types and the three default statuses. Click **Create**.
5. Open the new space's **Board**. The Scrum template supplies the board; you do not need to create a second one.

These creation choices follow [Atlassian's space setup instructions](https://support.atlassian.com/jira-software-cloud/docs/create-a-new-project/).

## 3. Check the columns and enable sprints

1. Confirm that the board has **To Do → In Progress → Done**, in that order. Capitalization such as `TO DO` is fine.
2. If a heading needs changing, click it to edit. If that is unavailable, open the board's **••• → Configure board**, then **Columns and statuses**. Use the column's edit control to rename it. Keep each status mapped to its matching column and **Done** at the far right. A fresh default Scrum board should need no changes. [Column settings](https://support.atlassian.com/jira-software-cloud/docs/manage-columns-with-multiple-statuses-in-a-team-managed-project/)
3. If **Backlog** or sprint controls are missing, open **••• beside the space name → Space settings → Features**; enable **Backlog**, then **Sprints**. Older screens use **Project settings**.

An empty board is normal at this point: you will populate it by starting a sprint in Step 6. [Sprint setup](https://support.atlassian.com/jira-software-cloud/docs/enable-sprints/)

## 4. Allocate tasks using your single account

1. Use your signed-in Jira account as the **Assignee for all six tasks**. While creating or editing each task in Step 5, click **Assign to me**, or search for and select your own account name.
2. No invitations or additional accounts are needed. This demonstrates task allocation to the person performing the practical.
3. **Optional imaginary participants:** You may write a clearly marked planning note in each task's **Description**: tasks 1 and 4 — **“Simulated participant: Asha (requirements and membership)”**; tasks 2 and 3 — **“Simulated participant: Ravi (database and catalog)”**; tasks 5 and 6 — **“Simulated participant: Neha (issue and return)”**. Keep the actual Assignee set to yourself.

**Important:** Imaginary names are only text describing a simulated team; they are not Jira user assignments. Jira's Assignee field requires an eligible real account. If asked, explain: **“I am demonstrating this individually, so all tasks are assigned to my account. Any named team members in the descriptions are simulated.”** If your examiner specifically requires distinct Jira assignees, the lab must provide additional eligible accounts. [Jira account and space access](https://support.atlassian.com/jira-software-cloud/docs/add-people-to-team-managed-projects/)

## 5. Create and assign six tasks

Use the following table. The final column is the **simulated board position for Step 7**; create all tasks initially in **To Do**.

| No. | Title / Summary | Description and completion criterion | Jira assignee | Demo position |
| --- | --- | --- | --- | --- |
| 1 | Gather library requirements | List member, librarian, book-search, issue, return and fine requirements. Complete when the requirement list is reviewed. | You | Done |
| 2 | Design library database | Define Books, Members and Loans tables with keys and relationships. Complete when the schema is reviewed. | You | Done |
| 3 | Add book catalog and search | Allow a librarian to add books and users to search by title or author. Complete when saved books appear in search results. | You | In Progress |
| 4 | Add member registration and login | Create member accounts and validate login details. Complete when valid login succeeds and invalid login is rejected. | You | In Progress |
| 5 | Implement book issue | Record the member, book, issue date and due date; reduce available copies. Complete when an unavailable book cannot be issued. | You | To Do |
| 6 | Implement return and fine calculation | Record a return, restore availability and calculate late fees at 5 units per day. Complete when on-time returns cost 0 and a two-day delay costs 10. | You | To Do |

For **each row**, do the following:

1. Click Jira's **Create (+)** button. Select **Library Management Application** as the space/project and **Task** as the work/issue type.
2. Copy the table's title into **Title/Summary** and its description into **Description**. Add: **“Practical demonstration: board statuses simulate development progress.”**
3. In **Assignee**, click **Assign to me** or select your own account name. If the field is hidden, expand the create dialog to its full form; alternatively create the card, open it and edit **Assignee** in its details. Add the optional simulated-participant note from Step 4 to the description only if you want to illustrate a team allocation plan.
4. Keep the status **To Do** if shown. Click **Create**. If you edit a field afterward, click its **Save/checkmark** when shown.
5. Repeat until all **six tasks** exist. Open **Backlog** and confirm the titles and assignees. Jira generates identifiers such as `LIB-1`; your actual identifiers may differ.

The current create form and its expanded view are described in [Atlassian's work-item instructions](https://support.atlassian.com/jira-software-cloud/docs/create-a-work-item-and-a-subtask/).

## 6. Add the tasks to a sprint and start it

1. Open **Backlog**. Use the empty sprint already displayed, or click **Create sprint** if none exists.
2. Drag each of the six task rows from the **Backlog** list into the sprint section above it. Confirm that all six are inside that section.
3. Click **Start sprint**. Set the name to **Library Sprint 1**, duration to **1 week**, and start date/time to the time you are performing the experiment. Confirm the end date is one week later.
4. Enter the goal: **“Develop core library records, membership and book circulation features.”** Click **Start**.
5. Open **Board** (some screens say **Active sprints**) and select the active sprint if prompted. All six cards should initially appear in **To Do**.

Only items in the started sprint appear on this Scrum board. [Official sprint instructions](https://support.atlassian.com/jira-software-cloud/docs/enable-sprints/)

## 7. Demonstrate task progress

This practical demonstrates a workflow; the following movements **simulate** development progress. In a real project, mark work Done only after its completion criteria are satisfied.

1. Drag **Gather library requirements** from **To Do → In Progress → Done**.
2. Move **Design library database** through the same sequence to **Done**.
3. Move **Add book catalog and search** and **Add member registration and login** from **To Do** to **In Progress**.
4. Leave **Implement book issue** and **Implement return and fine calculation** in **To Do**.
5. If dragging does not work, open the card, click its current **status** dropdown, choose the next status and confirm any dialog. Close the card to check its position.

Your final demonstration board should look like this:

| To Do — 2 cards | In Progress — 2 cards | Done — 2 cards |
| --- | --- | --- |
| Implement book issue | Add book catalog and search | Gather library requirements |
| Implement return and fine calculation | Add member registration and login | Design library database |

All six cards should show **your account or avatar** as the assignee. Open a card to verify your full account name. Optional imaginary participants appear only in descriptions.

## 8. Verify and save evidence

1. Confirm the board belongs to **Library Management Application** and the sprint is active.
2. Check all **three columns**, **six tasks** and their descriptions. Confirm every task is assigned to **your account** and there are **two cards per column**.
3. Refresh the page and verify that assignments and positions remain saved. Clear any person/search filters if cards are missing.
4. Take a screenshot of the complete board, then one of an open task showing its title, description, assignee and status. On Windows, press **Win + Shift + S**, select the area, open the capture notification and save the image.
5. Copy the board's address from the browser for your record. Leave the sprint active until your demonstration is over; completing it removes its completed work from the active board. [Board behavior](https://support.atlassian.com/jira-software-cloud/docs/get-started-with-team-managed-projects/)

## Quick fixes

| Problem | What to do |
| --- | --- |
| Board is empty | Confirm all tasks are inside the sprint, click Start sprint, and clear board filters. |
| No Create sprint option | Check that this is a software Scrum space; enable Backlog and Sprints in Features. |
| Imaginary name missing from Assignee | Expected: a made-up name is not a Jira account. Assign the task to yourself and put the simulated name in its description. |
| Cannot assign a task to yourself | Confirm you are signed in with the correct Jira account. If your account is unavailable or assignment is blocked, ask the lab administrator to check assignment permissions and account access. |
| Cannot create a space, edit columns or start a sprint | Your college account may lack permission. Ask its Jira administrator/instructor to grant the required access. |
| Settings differ greatly | Check the space's ••• menu for its type. This guide uses team-managed Scrum; use that type for this practical. |

**Result to write after verification:** “Created a Jira Scrum board for a Library Management Application with To Do, In Progress and Done columns. Created six tasks, assigned them to my Jira account for this individual practical, added them to an active sprint and demonstrated their movement through the workflow using simulated progress.”

**Viva takeaway:** The backlog stores planned work, the sprint selects work for a fixed period, the assignee shows responsibility, and the board columns show progress.
