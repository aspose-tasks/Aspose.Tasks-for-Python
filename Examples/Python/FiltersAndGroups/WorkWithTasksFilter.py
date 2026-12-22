"""Exclude selected tasks from rendered output.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, WorkWithTasksFilter.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Tsk
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.visualization import PageSize, PresentationFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithTasksFilter
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "CreateProject2.mpp")
    class CustomTasksFilter:
        def check(self, task):
            return task[Tsk.NAME] not in ("Task5", "Task3")

    options = PdfSaveOptions()
    options.presentation_format = PresentationFormat.GANTT_CHART
    options.page_size = PageSize.A3
    options.start_date = datetime(2010, 7, 1)
    options.end_date = datetime(2010, 9, 1)
    options.tasks_filter = CustomTasksFilter()
    print(f"The save format: {options.save_format}")
    project.save(output_dir / "WorkWithTasksFilter_out.png", options)
    # ExEnd:WorkWithTasksFilter


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
