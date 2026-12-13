from datetime import date

from services.analytics_service import calculate_weekly_load


def test_groups_hours_across_year_boundary():
    tasks = [
        {"due_date": date(2026, 12, 31), "hours": 3, "is_completed": False},
        {"due_date": date(2027, 1, 3), "hours": 2, "is_completed": False},
        {"due_date": date(2027, 1, 4), "hours": 4, "is_completed": False},
    ]
    assert calculate_weekly_load(tasks) == {"2026-12-28": 5, "2027-01-04": 4}


def test_excludes_completed_assignments():
    tasks = [{"due_date": date(2026, 12, 31), "hours": 3, "is_completed": True}]
    assert calculate_weekly_load(tasks) == {}


def test_empty_list():
    assert calculate_weekly_load([]) == {}
