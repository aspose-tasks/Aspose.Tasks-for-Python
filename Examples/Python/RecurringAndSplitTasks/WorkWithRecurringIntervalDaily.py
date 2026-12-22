"""Configure daily progress-line recurrence.

Source: Examples/CSharp/ExRecurringInterval.cs, WorkWithRecurringIntervalDaily.
"""
from pathlib import Path
from aspose.tasks import Project, Prj
from aspose.tasks.visualization import RecurringInterval


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2007.mpp")
    project[Prj.STATUS_DATE] = project[Prj.START_DATE]
    view = list(project.views)[1]
    view.progress_lines.recurring_interval = RecurringInterval()
    view.progress_lines.recurring_interval.daily_day_number = 2
    view.progress_lines.recurring_interval.daily_workday = True
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
