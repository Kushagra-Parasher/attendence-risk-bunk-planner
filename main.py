"""
main.py
Interactive CLI entry point for the Attendance Risk and Bunk Planner.
Validates user inputs and connects user actions to planner.py functions.
"""

from planner import (
    SubjectRecord,
    load_attendance,
    save_attendance,
    generate_summary_report,
)


def get_valid_counts():
    """Prompts user for held and attended counts until valid integers are entered."""
    while True:
        try:
            held = int(input("Enter total classes held: ").strip())
            attended = int(input("Enter classes attended: ").strip())
            if held <= 0:
                print("[ERROR] Classes held must be greater than 0.")
            elif attended < 0:
                print("[ERROR] Attended classes cannot be negative.")
            elif attended > held:
                print("[ERROR] Attended classes cannot exceed classes held.")
            else:
                return held, attended
        except ValueError:
            print("[ERROR] Invalid input. Please enter whole numbers only.")


def main():
    csv_file = "attendance_data.csv"
    subjects = load_attendance(csv_file)

    while True:
        print("\n--- Attendance Risk & Bunk Planner (75% Rule) ---")
        print("1. Add or Update a Subject")
        print("2. View Ranked Risk Table & Summary Report")
        print("3. Delete a Subject")
        print("4. Save & Exit")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            name = input("Enter subject name: ").strip()
            if not name:
                print("[ERROR] Subject name cannot be empty.")
                continue
            held, attended = get_valid_counts()
            subjects[name] = SubjectRecord(name, held, attended)
            save_attendance(subjects, csv_file)
            s = subjects[name]
            print(
                f"[SAVED] {name}: {s.percentage()}% | Status: {s.status()} | "
                f"Can skip: {s.can_skip()} | Must attend: {s.must_attend()}"
            )

        elif choice == "2":
            generate_summary_report(subjects)

        elif choice == "3":
            name = input("Enter subject name to delete: ").strip()
            if name in subjects:
                del subjects[name]
                save_attendance(subjects, csv_file)
                print(f"[DELETED] Removed '{name}' from records.")
            else:
                print(f"[ERROR] Subject '{name}' not found.")

        elif choice == "4":
            save_attendance(subjects, csv_file)
            print("All records saved to CSV. Goodbye!")
            break

        else:
            print("[ERROR] Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
