"""Customize project display options.

Source: Examples/CSharp/ExProjectDisplayOptions.cs, WorkWithProjectDisplayOptions.
"""
from pathlib import Path
from aspose.tasks import DayLabelDisplay, HourLabelDisplay, MinuteLabelDisplay, MonthLabelDisplay, OperationNotSupportedError, Project, WeekLabelDisplay, YearLabelDisplay
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:ProjectDisplayOptionsUsage
        project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
        options = project.display_options
        options.show_task_schedule_warnings = False
        options.add_space_before_label = True
        options.minute_label = MinuteLabelDisplay.MIN
        options.hour_label = HourLabelDisplay.HR
        options.day_label = DayLabelDisplay.DY
        options.week_label = WeekLabelDisplay.WEEK
        options.month_label = MonthLabelDisplay.MON
        options.year_label = YearLabelDisplay.YEAR
        options.show_project_summary_task = True
        options.show_task_schedule_suggestions = True
        options.underline_hyperlinks = True
        project.save(output_dir / "WorkWithProjectDisplayOptions.mpp", SaveFileFormat.MPP)
        # ExEnd:ProjectDisplayOptionsUsage
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
