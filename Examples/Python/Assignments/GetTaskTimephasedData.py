"""Read a task's timephased data collection.

Source: Examples/CSharp/ExTask.cs, GetTaskTimephasedData.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "BaselineTD2010_3.mpp")
    task = project.root_task.children.get_by_id(1)
    for td in task.timephased_data:
        print(f"Start: {td.start}")
        print(f"Finish: {td.finish}")
        print(f"Type: {td.timephased_data_type}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
