from database import Database
from analytics import analyze_habits
import sys

def choose_habit(habits):
    if not habits:
        print("No habits available.")
        return None
    for i, h in enumerate(habits, 1):
        name = h.get('name') if isinstance(h, dict) else h[1]
        periodicity = h.get('periodicity') if isinstance(h, dict) else (h[2] if len(h)>2 else 'daily')
        print(f"{i}. {name} ({periodicity})")
    try:
        idx = int(input("Enter habit number: ").strip()) - 1
        if 0 <= idx < len(habits):
            return habits[idx]
    except ValueError:
        pass
    print("Invalid selection.")
    return None

def main():
    db = Database()
    # initialize with sample if empty
    if not db.get_all_habits():
        db.add_habit("Read a book", "daily")
        db.add_habit("Go for a run", "daily")
        db.add_habit("Learn a new skill", "weekly")

    while True:
        print("\\nHabit Tracker Menu:")
        print("1. Create Habit")
        print("2. Complete Habit")
        print("3. Analyze Habits")
        print("4. Delete Habit")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            name = input("Enter habit name: ").strip()
            periodicity = input("Enter periodicity (daily/weekly): ").strip().lower()
            if periodicity not in ("daily","weekly"):
                print("Periodicity must be 'daily' or 'weekly'.")
                continue
            ok = db.add_habit(name, periodicity)
            print("Created." if ok else "Could not create (already exists).")
        elif choice == "2":
            habits = db.get_all_habits()
            selected = choose_habit(habits)
            if selected:
                habit_id = selected['id'] if isinstance(selected, dict) else selected[0]
                db.complete_habit(habit_id)
                print("Marked as completed.")
        elif choice == "3":
            analyze_habits(db)
        elif choice == "4":
            habits = db.get_all_habits()
            selected = choose_habit(habits)
            if selected:
                name = selected['name'] if isinstance(selected, dict) else selected[1]
                ok = db.delete_habit(name)
                print("Deleted." if ok else "Could not delete.")
        elif choice == "5":
            db.close()
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
