"""Add a task to a project.

Source: Examples/CSharp/ExProject.cs, AddNewTask.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, TimeUnitType, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:AddNewTask
    project = Project()
    task = project.root_task.children.add("Task1")
    task[Tsk.START] = datetime(2012, 8, 23, 8)
    task[Tsk.DURATION] = project.get_duration(24, TimeUnitType.HOUR)
    task[Tsk.ACTUAL_START] = datetime(2012, 8, 23, 8)
    project.save(output_dir / "AddNewTask_out.xml", SaveFileFormat.XML)
    # ExEnd:AddNewTask


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
