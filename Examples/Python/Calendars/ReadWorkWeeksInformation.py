"""Read work week information.

Source: Examples/CSharp/ExCalendar.cs, ReadWorkWeeksInformation.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithWorkWeekCollection
    project = Project(data_dir / "WorkWithWorkWeekCollection.mpp")
    calendar = project.calendars.get_by_uid(1)
    for work_week in calendar.work_weeks:
        print(f"Name: {work_week.name}")
        print(f"From Date: {work_week.from_date}")
        print(f"To Date: {work_week.to_date}")
        for day in work_week.week_days:
            for working_time in day.working_times:
                print(working_time.from_address)
                print(working_time.to)
    # ExEnd:WorkWithWorkWeekCollection


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
