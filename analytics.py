from habit import Habit
from database import Database
from datetime import datetime

def get_all_tracked_habits(db: Database):
    db_habits = db.get_all_habits()
    habits = []
    for h in db_habits:
        habit_obj = Habit(h["name"], h["periodicity"], h["creation_date"], h["id"])
        habit_obj.load_completions(db.get_completions(h["id"]))
        habits.append(habit_obj)
    return habits

def get_habits_by_periodicity(habits: list, periodicity: str):
    return [h for h in habits if h.periodicity == periodicity]

def get_longest_streak_all_habits(habits: list):
    if not habits:
        return 0, None
    streaks = [(h.check_streak(), h.name) for h in habits]
    return max(streaks, key=lambda item: item[0])

def analyze_habits(db: Database):
    # simple analyze submenu: show longest streak and counts
    while True:
        print("\nAnalyze Habits Menu:")
        print("1. Show longest streak across habits")
        print("2. Show counts (daily / weekly)")
        print("3. Back to main menu")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            tracked = get_all_tracked_habits(db)
            if not tracked:
                print("No tracked habits.")
                continue
            longest, name = get_longest_streak_all_habits(tracked)
            print(f"Longest streak: {longest} (habit: {name})")
        elif choice == "2":
            tracked = get_all_tracked_habits(db)
            d = sum(1 for h in tracked if h.periodicity == "daily")
            w = sum(1 for h in tracked if h.periodicity == "weekly")
            print(f"Daily: {d}, Weekly: {w}, Total: {len(tracked)}")
        elif choice == "3":
            break
        else:
            print("Invalid choice.")
