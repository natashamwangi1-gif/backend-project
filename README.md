# FixMyBlock CLI

A Python Object-Oriented Programming (OOP) Command-Line Interface (CLI) application that allows local communities to register residents, submit neighborhood infrastructure/maintenance reports, track resolution statuses, and upvote priority issues—with full JSON data persistence.



## Features
- **Community Management:** Create neighborhoods/estates and view linked members and reports (One-to-Many).
- **Member Registration:** Register Residents, Admins, and Contractors with role and email validation.
- **Issue Reporting:** Create, view, update status (`Pending`, `In Progress`, `Resolved`), and delete neighborhood reports.
- **Community Upvoting:** Members can upvote multiple reports, and reports track multiple supporters (Many-to-Many).
- **JSON Persistence:** Automatically saves and reloads all Python objects and their relationships in `data/db.json`.



