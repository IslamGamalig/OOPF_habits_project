import unittest
from datetime import datetime, timedelta
import os
from database import Database
from habit import Habit
from analytics import *

class TestHabitTracker(unittest.TestCase):
    def setUp(self):
        # use a temporary test DB
        self.db = Database("test_habit_tracker.db")
        # ensure clean state
        self.db.cursor.execute("DELETE FROM completions")
        self.db.cursor.execute("DELETE FROM habits")
        self.db.conn.commit()

        self.db.add_habit("Test Daily Habit", "daily")
        self.db.add_habit("Test Weekly Habit", "weekly")
    def tearDown(self):
        self.db.close()
        try:
            os.remove("test_habit_tracker.db")
        except FileNotFoundError:
            pass

    def test_add_habit(self):
        self.assertTrue(self.db.add_habit("New Habit", "daily"))
        self.assertFalse(self.db.add_habit("New Habit", "daily"))

    def test_get_all_habits(self):
        habits = self.db.get_all_habits()
        self.assertEqual(len(habits), 2)
        self.assertEqual(habits[0]["name"], "Test Daily Habit")

    def test_complete_habit_and_streak(self):
        habit_data = self.db.get_habit_by_name("Test Daily Habit")
        test_dates = [(datetime.now() - timedelta(days=i)).isoformat() for i in range(2, -1, -1)]
        for date_str in test_dates:
            self.db.cursor.execute("INSERT INTO completions (habit_id, completion_date) VALUES (?, ?)", (habit_data["id"], date_str))
        self.db.conn.commit()
        habit = Habit(habit_data["name"], habit_data["periodicity"], habit_data["creation_date"], habit_data["id"])
        habit.load_completions(self.db.get_completions(habit.id))
        self.assertEqual(habit.check_streak(), 3)

    def test_analytics_functions(self):
        habits = get_all_tracked_habits(self.db)
        self.assertEqual(len(habits), 2)
        daily_habits = get_habits_by_periodicity(habits, "daily")
        self.assertEqual(len(daily_habits), 1)
        habit_data_daily = self.db.get_habit_by_name("Test Daily Habit")
        self.db.complete_habit(habit_data_daily["id"])
        habit_data_weekly = self.db.get_habit_by_name("Test Weekly Habit")
        self.db.complete_habit(habit_data_weekly["id"])
        habits_with_completions = get_all_tracked_habits(self.db)
        longest_streak, habit_name = get_longest_streak_all_habits(habits_with_completions)
        self.assertEqual(longest_streak, 1)

    def test_delete_habit(self):
        self.db.add_habit("Delete Me", "daily")
        self.assertTrue(self.db.delete_habit("Delete Me"))
        self.assertIsNone(self.db.get_habit_by_name("Delete Me"))
        self.assertFalse(self.db.delete_habit("Non-Existent"))

    def test_weekly_streak(self):
        habit_data = self.db.get_habit_by_name("Test Weekly Habit")
        today = datetime.now().date()
        weeks = [(today - timedelta(weeks=i)).isoformat() for i in range(2)]
        for date_str in weeks:
            self.db.cursor.execute("INSERT INTO completions (habit_id, completion_date) VALUES (?, ?)", (habit_data["id"], date_str))
        self.db.conn.commit()
        habit = Habit(habit_data["name"], habit_data["periodicity"], habit_data["creation_date"], habit_data["id"])
        habit.load_completions(self.db.get_completions(habit.id))
        self.assertGreaterEqual(habit.check_streak(), 1)

if __name__ == '__main__':
    unittest.main()
