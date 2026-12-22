"""Read recurring task information.

Source: Examples/CSharp/ExRecurringTaskInfo.cs, WorkWithRecurringInfo.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "TestRecurringTask2016.mpp")
    for task in project.root_task.select_all_child_tasks():
        info = task.recurring_info
        if info is None:
            continue
        print(f"start date: {info.start_date}")
        print(f"duration: {info.duration}")
        print(f"end date: {info.end_date}")
        print(f"daily repetitions: {info.daily_repetitions}")
        print(f"daily use workdays: {info.daily_use_workdays}")
        print(f"monthly day: {info.monthly_day}")
        print(f"monthly ordinal day: {info.monthly_ordinal_day}")
        print(f"monthly ordinal number: {info.monthly_ordinal_number}")
        print(f"monthly ordinal repetitions: {info.monthly_ordinal_repetitions}")
        print(f"monthly repetitions: {info.monthly_repetitions}")
        print(f"monthly use ordinal day: {info.monthly_use_ordinal_day}")
        print(f"occurrences: {info.occurrences}")
        print(f"recurrence pattern: {info.recurrence_pattern}")
        print(f"Parent Task: {info.task[Tsk.NAME]}")
        print(f"use end date: {info.use_end_date}")
        print(f"weekly days: {info.weekly_days}")
        print(f"weekly repetitions: {info.weekly_repetitions}")
        print(f"yearly date: {info.yearly_date}")
        print(f"yearly ordinal day: {info.yearly_ordinal_day}")
        print(f"yearly ordinal month: {info.yearly_ordinal_month}")
        print(f"yearly ordinal number: {info.yearly_ordinal_number}")
        print(f"yearly use ordinal day: {info.yearly_use_ordinal_day}")
        print()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
