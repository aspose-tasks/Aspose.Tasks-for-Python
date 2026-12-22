"""Read task outline codes.

Source: Examples/CSharp/ExOutlineCode.cs, WorkWithOutlineCode.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "OutlineValues2010.mpp")
    for task in project.root_task.select_all_child_tasks():
        if not task.outline_codes:
            continue
        print(f"Print outline codes of the task: {task[Tsk.NAME]}")
        for value in task.outline_codes:
            print(f"  Field Id: {value.field_id}")
            print(f"  Value Guid: {value.value_guid}")
            print(f"  Value Id: {value.value_id}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
