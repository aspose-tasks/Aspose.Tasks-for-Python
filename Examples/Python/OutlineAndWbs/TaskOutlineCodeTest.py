"""Resolve task outline values.

Source: Examples/CSharp/ExTask.cs, TaskOutlineCodeTest.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:TaskOutlineCode
    project = Project(data_dir / "OutlineCodes2003.mpp")
    mapping = {code.field_id: code.values for code in project.outline_codes}
    task = project.root_task.children.get_by_id(2)
    for code in task.outline_codes:
        value = next((value.value for value in mapping[code.field_id] if value.value_id == code.value_id), None)
        print(f"Outline value: {value}")
    # ExEnd:TaskOutlineCode


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
