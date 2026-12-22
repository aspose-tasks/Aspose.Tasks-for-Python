"""Export selected Gantt chart columns.

Source: Examples/CSharp/ExGanttChartColumn.cs, WorkWithGanttChartColumn.
"""
from pathlib import Path
from aspose.tasks import Project, Field, Tsk
from aspose.tasks.saving import CsvOptions
from aspose.tasks.visualization import GanttChartColumn, ProjectView


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithGanttChartColumn
    project = Project(data_dir / "Project2.mpp")
    task = project.root_task.children.get_by_id(1)
    columns = [
        GanttChartColumn(20, Field.TASK_UNIQUE_ID),
        GanttChartColumn("Name", 150, Field.TASK_NAME),
        GanttChartColumn("Start", 100, Field.TASK_START),
        GanttChartColumn("End", 100, Field.TASK_FINISH),
        GanttChartColumn("R-Initials", 100, Field.TASK_RESOURCE_INITIALS),
        GanttChartColumn("R-Names", 100, Field.TASK_RESOURCE_NAMES),
        GanttChartColumn("Work", 50, Field.TASK_WORK),
        GanttChartColumn("Cost", 80, lambda task: str(task[Tsk.COST])),
        GanttChartColumn("Actual Cost", 80, lambda task: str(task[Tsk.ACTUAL_COST]), Field.TASK_ACTUAL_COST),
    ]
    for column in columns:
        print(f"Column Name: {column.name}\nColumn Field: {column.field}\nColumn Text: {column.get_column_text(task)}\n")
    options = CsvOptions()
    options.view = ProjectView(columns)
    project.save(output_dir / "WorkWithGanttChartColumn_out.csv", options)
    # ExEnd:WorkWithGanttChartColumn


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
