from datetime import datetime, timedelta

class Habit:
    def __init__(self, name, periodicity, creation_date, habit_id=None):
        self.id = habit_id
        self.name = name
        self.periodicity = periodicity
        if isinstance(creation_date, str):
            self.creation_date = datetime.fromisoformat(creation_date)
        elif isinstance(creation_date, datetime):
            self.creation_date = creation_date
        else:
            raise ValueError("creation_date must be ISO string or datetime")
        self.completions = []

    def load_completions(self, db_completions):
        # db_completions: list of ISO strings
        self.completions = sorted([datetime.fromisoformat(c) for c in db_completions])

    def check_streak(self):
        if not self.completions:
            return 0

        completions_set = {c.date() for c in self.completions}

        if self.periodicity == "daily":
            current_date = datetime.now().date()
            current_streak = 0
            while current_date in completions_set:
                current_streak += 1
                current_date -= timedelta(days=1)
            return current_streak

        elif self.periodicity == "weekly":
            weeks = set()
            for cdate in completions_set:
                week_start = cdate - timedelta(days=cdate.weekday())
                weeks.add(week_start)
            current_week_start = datetime.now().date() - timedelta(days=datetime.now().date().weekday())
            current_streak = 0
            while current_week_start in weeks:
                current_streak += 1
                current_week_start -= timedelta(weeks=1)
            return current_streak

        return 0
