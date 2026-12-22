"""Create a task and save the project.

Source: Examples/CSharp/ExTask.cs, CreateNewTask.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, TimeUnitType, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:CreateNewTask
    project = Project()
    task = project.root_task.children.add("Task1")
    task[Tsk.START] = datetime(2012, 8, 23, 8)
    task[Tsk.DURATION] = project.get_duration(24, TimeUnitType.HOUR)
    task[Tsk.ACTUAL_START] = datetime(2012, 8, 23, 8)
    project.save(output_dir / "CreateNewTask_out.xml", SaveFileFormat.XML)
    # ExEnd:CreateNewTask


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
