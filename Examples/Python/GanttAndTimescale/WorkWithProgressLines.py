"""Configure Gantt chart progress lines.

Source: Examples/CSharp/ExProgressLines.cs, WorkWithProgressLines.
"""
from pathlib import Path
import sys
from aspose.tasks import Project, Prj, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks.visualization import ProgressLines, DateLabel, FontDescriptor, LinePattern, GanttBarEndShape, RecurringInterval, Interval
from aspose.tasks.types import Color

# Allow this example to run independently of run_examples.py.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from system_fonts import DEFAULT_SYSTEM_FONT


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart
        project = Project(data_dir / "Project2.mpp")
        project[Prj.STATUS_DATE] = project[Prj.START_DATE]
        view = list(project.views)[0]
        view.progress_lines = ProgressLines()
        lines = view.progress_lines
        lines.begin_at_date = project[Prj.STATUS_DATE]
        lines.begin_at_project_start = True
        lines.date_format = DateLabel.DAY_DDDD
        lines.display_at_current_date = True
        lines.display_at_recurring_intervals = True
        lines.display_selected = True
        lines.is_baseline_plan = False
        lines.font = FontDescriptor(DEFAULT_SYSTEM_FONT, 10)
        lines.line_color = Color.aquamarine
        lines.line_pattern = LinePattern.DASHED
        lines.other_line_color = Color.azure
        lines.other_line_pattern = LinePattern.DOTTED
        lines.other_progress_point_color = Color.red
        lines.other_progress_point_shape = GanttBarEndShape.CIRCLE
        lines.progress_point_color = Color.orange
        lines.progress_point_shape = GanttBarEndShape.DIAMOND
        lines.recurring_interval = RecurringInterval()
        lines.recurring_interval.interval = Interval.DAILY
        lines.recurring_interval.daily_day_number = 1
        lines.show_date = True
        for field in ("begin_at_date", "begin_at_project_start", "date_format", "display_at_current_date", "display_at_recurring_intervals", "display_selected", "font", "is_baseline_plan", "line_color", "line_pattern", "other_line_color", "other_line_pattern", "other_progress_point_color", "other_progress_point_shape", "progress_point_color", "progress_point_shape", "show_date"):
            print(f"{field}: {getattr(lines, field)}")
        print(f"Recurring interval: {lines.recurring_interval.interval}")
        print(f"Daily day number: {lines.recurring_interval.daily_day_number}")
        for date in lines.selected_dates:
            print(f"Date: {date}")
        project.save(output_dir / "WorkWithProgressLines_out.mpp", SaveFileFormat.MPP)
        # ExEnd
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
