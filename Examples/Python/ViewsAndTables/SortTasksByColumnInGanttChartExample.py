"""Render Gantt charts sorted by task name and duration using comparers.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, SortTasksByColumnInGanttChartExample.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import Timescale


class TasksNameComparer:
    def compare(self, x, y):
        if x is None:
            return 0 if y is None else -1
        if y is None:
            return 1
        a, b = x[Tsk.NAME], y[Tsk.NAME]
        return (a > b) - (a < b)


class TasksDurationComparer:
    def compare(self, x, y):
        if x is None:
            return 0 if y is None else -1
        if y is None:
            return 1
        a, b = x[Tsk.DURATION].time_span, y[Tsk.DURATION].time_span
        return (a > b) - (a < b)


def run(output_dir: Path):
    # ExStart:SortTasksByColumnInGanttChartExample
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    project = Project(data_dir / "Project2.mpp")
    options = PdfSaveOptions()
    options.timescale = Timescale.MONTHS
    # Read the actual projected property first: setting an arbitrary Python
    # attribute would not configure the CLR save options.
    if not hasattr(type(options), "tasks_comparer"):
        raise AttributeError("SimpleSaveOptions.tasks_comparer is not projected: IComparer<Task> is required.")
    options.tasks_comparer = TasksNameComparer()
    project.save(output_dir / "SortedByNames_out.pdf", options)
    options.tasks_comparer = TasksDurationComparer()
    project.save(output_dir / "SortedByDurations_out.pdf", options)
    # ExEnd:SortTasksByColumnInGanttChartExample


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
