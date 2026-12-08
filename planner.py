"""
planner.py
Core logic for the Attendance Risk and Bunk Planner (75% Rule).
Handles data modeling, CSV storage, risk ranking, and summary reporting.
"""

import csv
import math


class SubjectRecord:
    """Stores attendance counts and calculates 75% compliance metrics for a subject."""

    def __init__(self, name, held, attended):
        self.name = name
        self.held = held
        self.attended = attended

    def percentage(self):
        """Returns current attendance percentage rounded to 2 decimal places."""
        if self.held == 0:
            return 0.0
        return round((self.attended / self.held) * 100, 2)

    def can_skip(self):
        """Maximum future classes a student can miss while staying at >= 75%."""
        if self.held == 0:
            return 0
        return max(0, math.floor((self.attended / 0.75) - self.held))

    def must_attend(self):
        """Minimum consecutive classes needed to recover to >= 75% attendance."""
        if self.held == 0:
            return 0
        return max(0, (3 * self.held) - (4 * self.attended))

    def status(self):
        """Classifies risk level into Safe, Warning, or Danger."""
        pct = self.percentage()
        if pct >= 80:
            return "Safe"
        elif pct >= 75:
            return "Warning"
        return "Danger"


def load_attendance(filename="attendance_data.csv"):
    """Loads subject records from CSV into a dictionary {subject_name: SubjectRecord}."""
    subjects = {}
    try:
        with open(filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    name = row["subject"].strip()
                    held = int(row["held"])
                    attended = int(row["attended"])
                    if name and held > 0 and 0 <= attended <= held:
                        subjects[name] = SubjectRecord(name, held, attended)
                except (ValueError, KeyError):
                    continue
    except FileNotFoundError:
        pass
    return subjects


def save_attendance(subjects, filename="attendance_data.csv"):
    """Saves all SubjectRecord objects from the dictionary to a CSV file."""
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["subject", "held", "attended"])
        for subj in subjects.values():
            writer.writerow([subj.name, subj.held, subj.attended])


def rank_subjects(subjects):
    """Returns a list of subjects sorted from highest risk (lowest %) to safest."""
    return sorted(subjects.values(), key=lambda s: s.percentage())


def generate_summary_report(subjects, report_file="attendance_report.txt"):
    """Prints a formatted risk summary table and exports it to a TXT report."""
    if not subjects:
        print("[INFO] No subject records found. Add a subject first (Option 1).")
        return

    ranked = rank_subjects(subjects)
    total_held = sum(s.held for s in ranked)
    total_attended = sum(s.attended for s in ranked)
    overall_pct = round((total_attended / total_held) * 100, 2) if total_held > 0 else 0.0

    lines = []
    lines.append("=" * 76)
    lines.append("                 ATTENDANCE RISK & BUNK PLANNER REPORT")
    lines.append("=" * 76)
    lines.append(f"Total Subjects Tracked : {len(ranked)}")
    lines.append(f"Overall Attendance     : {total_attended}/{total_held} ({overall_pct}%)")
    lines.append("-" * 76)
    lines.append(f"{'RANK':<6}{'SUBJECT':<25}{'ATTENDED':<12}{'PCT %':<9}{'STATUS':<10}{'ACTION GUIDE'}")
    lines.append("-" * 76)

    for idx, s in enumerate(ranked, start=1):
        action = f"Must attend {s.must_attend()}" if s.status() == "Danger" else f"Can skip {s.can_skip()}"
        ratio = f"{s.attended}/{s.held}"
        lines.append(f"{idx:<6}{s.name:<25}{ratio:<12}{s.percentage():<9}{s.status():<10}{action}")

    lines.append("=" * 76)
    report_text = "\n".join(lines)
    print("\n" + report_text + "\n")

    with open(report_file, mode="w", encoding="utf-8") as out:
        out.write(report_text + "\n")
    print(f"[INFO] Summary report saved to '{report_file}'.")
