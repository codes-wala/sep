# Experiment 16: Online Bus Ticket Booking System (IEEE SRS)

**Aim:** Prepare a Software Requirements Specification (SRS) document for an Online Bus Ticket Booking System using the IEEE document structure.  
**Tool:** Microsoft Word

---

## 1. Brief Theory & IEEE SRS Rules

- **SRS:** A formal agreement between client and developers specifying **what** the software must do (**Functional Requirements — FR**) and **how well** it must perform (**Non-Functional Requirements — NFR**).
- **IEEE Std 830-1998 Structure:** `1. Introduction` → `2. Overall Description` → `3. External Interface Requirements` → `4. Functional Requirements` → `5. Non-Functional Requirements` → `6. Appendix`.
- **Characteristics of a Good SRS:** Correct, unambiguous, complete, consistent, ranked for importance, verifiable, modifiable, and traceable.
- **Writing Rules:** Use **`"shall"`** for mandatory testable requirements, assign unique bold IDs (`FR-1`, `NFR-1`), and make NFRs measurable (e.g., `< 3 seconds`, `99.9% uptime`).

---

## 2. SRS Content to Include (`OBTBS v1.0`)

### 1. Introduction
- **1.1 Purpose:** Specifies requirements for the Online Bus Ticket Booking System (**OBTBS**) version `1.0`.
- **1.2 Scope:** Passengers search inter-city buses, pick seats on a live seat map, pay online, and receive an e-ticket via SMS/email. Operators manage buses, routes, schedules, and fares; Admins monitor bookings and revenue.
- **1.3 Definitions:** `PNR` (booking reference number), `Operator` (bus company), `Seat layout`, `Boarding point`, `OTP`.
- **1.4 References:** IEEE Std 830-1998 *(superseded by ISO/IEC/IEEE 29148)*.
- **1.5 Overview:** Section 2 describes the system context; Sections 3–5 specify interfaces and detailed requirements.

### 2. Overall Description
- **2.1 Product Perspective:** Web and mobile-browser application connected to payment and SMS/email gateways.
- **2.2 Product Functions:** Search buses, view live seat map, book/pay, cancel/refund, manage buses & routes, generate reports.
- **2.3 User Classes:** `Passenger`, `Bus Operator`, `Admin`, `Conductor` *(views trip passenger list)*.
- **2.4 Operating Environment:** Chrome/Firefox/Edge and Android browser; Linux server; MySQL database.
- **2.5 Constraints:** Selected seats are held for **10 minutes** during payment; fares are in **INR including GST**.
- **2.6 Assumptions:** Operators update schedules ≥ 1 day in advance; passengers have an active mobile number.

### 3. External Interface Requirements
- **User Interface:** Search page (`From`, `To`, `Date`), filtered bus list, live seat-map screen, payment page, `My Bookings` page.
- **Hardware:** Any PC or smartphone with internet access.
- **Software:** MySQL database, Razorpay/UPI payment gateway, SMS and email APIs.
- **Communication:** `HTTPS`.

### 4. Functional Requirements (`FR-1` to `FR-11`)

| ID | Requirement |
| --- | --- |
| **FR-1** | Passengers shall register and log in with a mobile number and OTP. |
| **FR-2** | The system shall search buses by source, destination, and date. |
| **FR-3** | The system shall filter results by AC/Non-AC, sleeper/seater, departure time, and price. |
| **FR-4** | The system shall show a live seat map with booked, available, and ladies-reserved seats. |
| **FR-5** | The system shall hold selected seats for 10 minutes until payment completes. |
| **FR-6** | The system shall accept UPI, debit/credit card, and net-banking payments. |
| **FR-7** | The system shall generate an e-ticket with a PNR and send it by SMS and email. |
| **FR-8** | Passengers shall cancel a ticket up to 2 hours before departure and get a refund as per policy. |
| **FR-9** | Operators shall add and edit buses, routes, schedules, and fares. |
| **FR-10** | Conductors shall view the passenger list for their trip. |
| **FR-11** | The admin shall view daily bookings and revenue reports. |

### 5. Non-Functional Requirements (`NFR-1` to `NFR-7`)

| ID | Type | Requirement |
| --- | --- | --- |
| **NFR-1** | Performance | Search results appear in under 3 seconds; support 1,000 concurrent users. |
| **NFR-2** | Reliability | The same seat can never be booked twice (database locking). |
| **NFR-3** | Security | Payments processed via a PCI-DSS gateway; no card numbers stored. |
| **NFR-4** | Availability | 99.9% uptime. |
| **NFR-5** | Usability | A booking can be completed in 5 steps or fewer. |
| **NFR-6** | Scalability | New operators and cities can be added without code changes. |
| **NFR-7** | Portability | Works on desktop and mobile browsers. |

### 6. Appendix
- **Use Case Summary:** *Passenger* (Search, Select Seat, Book, Pay, Cancel), *Operator* (Manage Bus and Route), *Admin* (Reports).
- **Glossary:** Key domain terms (`PNR`, `Seat Hold`, `PCI-DSS`, `OTP`).

---

## 3. Step-by-Step Guide in MS Word

1. Open **Microsoft Word** → **Blank document**.
2. **Page 1 (Cover):** Type `Software Requirements Specification for Online Bus Ticket Booking System` (`26 pt`, Bold), followed by `Version 1.0`, your name, roll number, college name, and date → press **Ctrl + Enter** *(Mac: **Cmd + Enter**)*.
3. **Page 2 (Revision History):** **Insert → Table** (`4 × 2`: `Version | Date | Author | Description`) → add row `1.0 | today | your name | Initial draft` → **Ctrl + Enter**.
4. **Page 3 (Reserved for TOC):** Leave blank and press **Ctrl + Enter**.
5. **Pages 4+ (SRS Content):** Type Sections `1`–`6` from above. Apply **Home → Heading 1** to main sections (`1. Introduction`, `2. Overall Description`…) and **Heading 2** to sub-sections (`1.1 Purpose`…).
6. **Tables:** Create the FR table (**Insert → Table**, `2 × 12`) and NFR table (`3 × 8`).
7. **Auto Table of Contents & Page Numbers:** Go back to Page 3 → **References → Table of Contents → Automatic Table 1**. Then **Insert → Page Number → Bottom of Page**, right-click the TOC → **Update Field → Update entire table**.
8. Save as `SRS_Bus_Booking.docx` (**Ctrl + S** / **Cmd + S**) and export PDF if needed (**File → Save As → PDF**).

---

## 4. Verification Checklist

- [ ] Cover page, Revision History, Auto-generated Table of Contents, and page numbers included.
- [ ] All 6 IEEE 830 sections present using `Heading 1` / `Heading 2`.
- [ ] All **11 FRs** (`FR-1`–`FR-11`) and **7 NFRs** (`NFR-1`–`NFR-7`) formatted in numbered tables using `"shall"`.

---

## 5. Viva Questions & Answers

1. **Who uses an SRS?**  
   Clients, developers, testers, and project managers—it serves as the formal agreement on what will be built.
2. **Give one example of a concurrency requirement.**  
   The same seat must never be booked by two passengers simultaneously (`NFR-2`, enforced via database locking).
3. **Why does an SRS use the word `"shall"`?**  
   `"Shall"` denotes a mandatory, verifiable requirement rather than an optional suggestion.
4. **What is the difference between Functional and Non-Functional requirements?**  
   **FRs** define *what* the system does (features like seat search and PNR generation); **NFRs** define *how well* it performs (speed, security, reliability, availability).
5. **Which IEEE standard defines the SRS structure?**  
   **IEEE Std 830-1998** (later updated/superseded by **ISO/IEC/IEEE 29148**).
6. **Why assign unique IDs (`FR-1`, `NFR-1`) to every requirement?**  
   For **traceability**—so each requirement can be linked directly to design modules and test cases.
7. **Name four characteristics of a good SRS.**  
   Correct, unambiguous, complete, and verifiable (along with consistent, ranked, modifiable, and traceable).

---

**Ready-Made MS Word File:** Open `SRS_Bus_Booking.docx` in this folder in **Microsoft Word**, fill in `[Your Name]`, `[Your Roll Number]`, `[Your College Name]`, and `[DD/MM/YYYY]` on the Cover Page and Revision History, then right-click the **Table of Contents → Update Field → Update entire table** before saving or exporting as PDF.
