# Attendance Risk and Bunk Planner (75% Rule)

**Course:** Computational Thinking and Programming (`2026CSAE100`)  
**Student:** Kushagra Parasher (`S26CSEU3573`) — Batch 119, Section 60  
**Institution:** School of Computer Science Engineering and Technology, Bennett University  

## Overview
A lightweight, menu-driven Python CLI tool that helps university students track subject-wise attendance, stay compliant with the mandatory **75% attendance rule**, calculate safe bunk allowances or recovery targets, and rank subjects from highest risk to safest.

## Key Features
- **CSV Persistence (`attendance_data.csv`):** Automatically loads and saves subject records across sessions.
- **Exact 75% Rule Math:**
  - `can_skip = floor(attended / 0.75 - held)` — maximum classes you can miss and remain at ≥ 75%.
  - `must_attend = max(0, 3 * held - 4 * attended)` — consecutive classes required to recover to 75%.
- **Rule-Based Risk Tiers:** Classifies subjects into **Safe** (≥ 80%), **Warning** (75%–79.99%), and **Danger** (< 75%).
- **Automated Risk Ranking & Report (`attendance_report.txt`):** Ranks subjects from lowest attendance to highest and exports a formatted summary report.
- **Input Validation:** Rejects non-numeric inputs, negative values, zero held classes, and `attended > held`.

## Project Structure
```text
├── main.py                  # Menu-driven CLI and input validation
├── planner.py               # SubjectRecord class, CSV I/O, ranking, and report generator
├── attendance_data.csv      # Sample semester attendance dataset
├── attendance_report.txt    # Generated ranked risk summary report
└── README.md                # Project documentation
```

## How to Run
1. Ensure **Python 3.8+** is installed.
2. Open a terminal in the project folder and run:
   ```bash
   python main.py
   ```
3. Choose **Option 1** to add/update subjects, **Option 2** to view the ranked report, **Option 3** to delete a subject, or **Option 4** to save and exit.
