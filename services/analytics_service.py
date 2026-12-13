"""Calculate weekly workload for StudyPath."""


def calculate_weekly_load(tasks):
    """Return pending hours by Monday date (YYYY-MM-DD)."""
    from datetime import timedelta

    # Group unfinished assignments by the Monday of their deadline week.
    weekly_hours = {}
    for task in tasks:
        if task["is_completed"]:
            continue
        due_date = task["due_date"]
        monday = due_date - timedelta(days=due_date.weekday())
        week = monday.isoformat()
        weekly_hours[week] = weekly_hours.get(week, 0) + task["hours"]
    return weekly_hours
