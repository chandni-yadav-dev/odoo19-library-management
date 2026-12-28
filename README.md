# 📚 Library Management System – Odoo 19

A custom Library Management System developed using **Odoo 19**, Python, XML and PostgreSQL. This module helps manage books, members, book issuing, returns, reservations and fine calculations through an integrated library management application.

## 🚀 Project Overview

The Library Management System is designed to simplify library operations by providing a centralized platform to manage books, members, borrowing activities, reservations and reports.

This project is developed as a custom Odoo 19 module as part of my journey towards becoming an Odoo Developer.

## 🛠️ Technologies Used

- **ERP Framework:** Odoo 19
- **Programming Language:** Python
- **Database:** PostgreSQL
- **Frontend / Views:** XML
- **Reporting:** QWeb PDF Reports
- **Version Control:** Git and GitHub
- **Development Environment:** Ubuntu Linux, VS Code

## ✨ Key Features

### 1. Book Management
- Create and manage library books.
- ISBN and barcode information.
- Book cover images.
- Track book quantity and available copies.
- Manage authors, publishers, categories, languages and shelves.

### 2. Member Management
- Manage student, faculty and staff members.
- Membership number and expiry date.
- Member contact information and photographs.

### 3. Issue and Return Management
- Manage book issuing and returning.
- Issue sequence generation.
- Workflow management:
  - Draft
  - Issued
  - Returned
  - Cancelled

### 4. Fine Management
- Automatic fine calculation.
- Overdue tracking.
- Fine records and receipts.

### 5. Reservation Management
- Book reservation.
- Waiting list management.
- Book availability checking.

### 6. Security Management
- User groups.
- Access rights.
- Record rules.
- Roles: Librarian, Manager and User.

### 7. Search and Navigation
- Search filters.
- Group By options.
- Search panels.
- Favorite filters.
- Smart buttons.

### 8. PDF Reports
- Book reports.
- Member reports.
- Issue reports.
- Issue receipts.
- Return receipts.
- Fine receipts.

### 9. Email Notifications

- **Issue Confirmation Email:** Automatically notifies library members when a book is successfully issued.
- **Due Date Reminder Email:** Sends reminders to members about upcoming book return deadlines.
- **Overdue Reminder Email:** Automatically notifies members when issued books become overdue.
- **Reservation Available Email:** Notifies members when a previously unavailable book becomes available.
- **Waiting Reservation Workflow:** Automatically processes waiting reservations when an issued book is returned.
- **Email Notifications:** Sends reservation availability notifications to members with registered email addresses.

These features improve reservation management, automate member communication, and help ensure timely book returns.

These email notifications improve communication and help members return books on time.

### 10. Automated Operations and Scheduled Actions

- Automatic overdue book checking.
- Automatic fine generation for overdue books.
- Daily due-date reminder emails.
- Daily overdue reminder emails.
- Three scheduled Cron Jobs for automated library operations.

These automated processes reduce manual work and improve the efficiency of library management.

### Barcode Management – Automatic Barcode Generation

- Implemented automatic barcode generation for library books.
- Generated unique barcode numbers for individual books.
- Integrated barcode generation into the Odoo 19 Library Management System.
- Improved book identification and inventory tracking.

### Barcode Printing & Scanning

- Implemented barcode PDF printing functionality.
- Successfully scanned printed barcodes using an Android phone.
- Read barcode numbers using a mobile phone.
- Added barcode number entry functionality in the Odoo Issue form.
- Implemented automatic book identification using the entered barcode.
- Tested the barcode scanning and book lookup workflow.

**Benefits:**
- Faster book identification.
- Reduced manual book searches.
- Improved accuracy in book issue operations.
- Foundation for barcode-based issue and return management.

### Library Management Dashboard

- Developed a centralized dashboard for the Library Management System.
- Added KPI cards to display important library statistics.
- Integrated charts for visual representation of library data.
- Provided an overview of books, members, book issues, returns and overdue records.
- Organized key library information in one place for easier monitoring and management.

The dashboard helps librarians and administrators monitor library activities and access important information quickly.

### Dashboard UI Enhancements

- Redesigned KPI cards with colours and icons for better visualization.
- Improved typography, spacing and overall dashboard layout.
- Enhanced chart sections for a cleaner presentation of library statistics.
- Added a refresh button to update dashboard data without manually reloading the page.
- Implemented a loading indicator while dashboard data is being refreshed.

These enhancements improve dashboard usability, visual appearance and user experience.

## 📂 Module Structure

```text
library_management/
│
├──data/
|   ├──barcode_sequence.xml
|   ├──email_template.xml
|   ├──ir_cron.xml
|
├── models/
│   ├── author.py
│   ├── book.py
│   ├── category.py
│   ├── fine.py
│   ├── issue.py
│   ├── language.py
│   ├── member.py
│   ├── publisher.py
│   ├── reservation.py
│   └── shelf.py
│
├── views/
│   ├── book_views.xml
│   ├── fine.xml
│   ├── issue.xml
│   ├── member.xml
│   └── reservation.xml
│
├── security/
│   ├── ir.model.access.csv
│   └── security.xml
│
├── report/
|   ├──book_barcode_report.xml
│   ├── book_report.xml
│   ├── fine_receipt.xml
│   ├── issue_receipt.xml
│   ├── issue_report.xml
│   ├── member_report.xml
│   └── return_receipt.xml
│
├── static/
│   └── description/
│   |      └── icon.png
|   └──src
|   |     └──js
|   |         └──dashboard.js
|   └──xml
|      └──dashboard.xml
|     
│
├── __init__.py
├── __manifest__.py
└── README.md
```

## ⚙️ Installation

### Prerequisites

- Odoo 19
- Python
- PostgreSQL

### Steps

1. Clone the repository:

```bash
git clone git@github.com:chandni-yadav-dev/odoo19-library-management.git
```

2. Copy the `library_management` folder into your Odoo custom addons directory.

3. Ensure your Odoo configuration includes the custom addons path.

4. Restart the Odoo server.

5. Open the Odoo application.

6. Activate Developer Mode.

7. Navigate to Apps and update the Apps List.

8. Search for **Library Management** and install the module.

## 🎯 Project Objectives

- Develop a custom business application using Odoo 19.
- Understand Odoo ORM and model relationships.
- Implement business workflows using Python.
- Manage access rights and record rules.
- Generate PDF reports using QWeb.
- Understand Git and GitHub version control.

## 🔮 Future Enhancements

- Library dashboard and analytics.
- Automated email notifications.
- Advanced reporting and statistics.
- Additional workflow improvements.

## 👩‍💻 Developer

**Chandni Yadav**

Aspiring Odoo Developer

GitHub: [chandni-yadav-dev](https://github.com/chandni-yadav-dev)

Project Repository: [Odoo 19 Library Management](https://github.com/chandni-yadav-dev/odoo19-library-management)


