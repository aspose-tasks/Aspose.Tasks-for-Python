"""Customize Gantt bar text using a converter.

Source: Examples/CSharp/SavingOptions/ExSaveOptions.cs, CustomizeTextWithTaskBars.
"""
from pathlib import Path
from aspose.tasks import Project, TaskLinkType, TimeUnitType, Tsk
from aspose.tasks.saving import PdfSaveOptions
from aspose.tasks.types import Color
from aspose.tasks.visualization import BarItemType, BarStyle, Timescale


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CustomizeTextWithTaskBars
    project = Project()
    task1 = project.root_task.children.add("Task 1")
    task2 = project.root_task.children.add("Task 2")
    task1[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    task2[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    project.task_links.add(task1, task2, TaskLinkType.FINISH_TO_START)
    task3 = project.root_task.children.add("Task 3")
    resource1 = project.resources.add("Resource 1")
    resource2 = project.resources.add("Resource 2")
    resource3 = project.resources.add("Resource 3")
    for task, resource in ((task1, resource1), (task2, resource2), (task3, resource3)):
        project.resource_assignments.add(task, resource)
    options = PdfSaveOptions()
    options.timescale = Timescale.THIRDS_OF_MONTHS
    style = BarStyle()
    style.item_type = BarItemType.CRITICAL_TASK
    style.left_bar_text_converter = lambda task: f"This task (ID = {task[Tsk.ID]}) is on critical path"
    style2 = BarStyle()
    style2.bar_color = Color.dark_orchid
    style2.item_type = BarItemType.TASK
    options.bar_styles = [style, style2]
    project.save(output_dir / "CustomizeTextWithTaskBars_out.pdf", options)
    # ExEnd:CustomizeTextWithTaskBars


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
