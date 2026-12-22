"""Configure monthly progress-line recurrence.

Source: Examples/CSharp/ExRecurringInterval.cs, WorkWithRecurringInterval.
"""
from pathlib import Path
from aspose.tasks import Project, Prj
from aspose.tasks.visualization import RecurringInterval
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    project = Project(data_dir / "Project2007.mpp")
    project[Prj.STATUS_DATE] = project[Prj.START_DATE]
    view = list(project.views)[1]
    interval = view.progress_lines.recurring_interval
    print(f"Interval: {interval.interval}")
    print(f"Weekly Week Number: {interval.weekly_week_number}")
    for day in interval.weekly_days:
        print(f"Week day: {day}")
    new_interval = RecurringInterval()
    new_interval.monthly_day = True
    new_interval.monthly_day_day_number = 1
    new_interval.monthly_day_month_number = 1
    new_interval.monthly_first_last = True
    new_interval.monthly_first_last_day = RecurringInterval.DayType.DAY
    new_interval.monthly_first_last_month_number = 1
    view.progress_lines.recurring_interval = new_interval
    project.save(output_dir / "WorkWithRecurringInterval_out.pdf", SaveFileFormat.PDF)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
