"""Read baseline timephased data.

Source: Examples/CSharp/ExTask.cs, TaskGetTimephasedDataTest2.
"""
from pathlib import Path
from datetime import timedelta

from aspose.tasks import Prj, Project, TimephasedDataType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:TaskGetSpecificTimephasedData
    project = Project(data_dir / "BaselineTD2010_3.mpp")
    task = project.root_task.children.get_by_id(1)
    for td in task.get_timephased_data(project[Prj.START_DATE], project[Prj.FINISH_DATE] + timedelta(days=2), TimephasedDataType.TASK_BASELINE_WORK):
        print(f"Start: {td.start}")
        print(f"Finish: {td.finish}")
        print(f"Type: {td.timephased_data_type}")
    # ExEnd:TaskGetSpecificTimephasedData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
