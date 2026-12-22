"""Read task work timephased data.

Source: Examples/CSharp/ExTask.cs, TaskGetTimephasedDataTest.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Prj, Project, Tsk


def run(output_dir: Path):
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.START] = datetime(2020, 4, 1, 8)
    task[Tsk.DURATION] = project.get_duration(1)
    task[Tsk.FINISH] = datetime(2020, 4, 1, 17)
    # ExStart:TaskGetTimephasedData
    task = project.root_task.children.get_by_id(1)
    for td in task.get_timephased_data(project[Prj.START_DATE], project[Prj.FINISH_DATE]):
        print(f"Start: {td.start}")
        print(f"Finish: {td.finish}")
        print(f"Type: {td.timephased_data_type}")
    # ExEnd:TaskGetTimephasedData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
