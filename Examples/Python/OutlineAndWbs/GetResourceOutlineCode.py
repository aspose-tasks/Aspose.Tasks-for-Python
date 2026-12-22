"""Resolve resource outline code values.

Source: Examples/CSharp/ExResource.cs, GetResourceOutlineCode.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:GetResourceOutlineCode
    project = Project(data_dir / "OutlineCodes2003.mpp")
    resource = project.resources.get_by_id(2)
    assert len(resource.outline_code) == 2
    for code in resource.outline_code:
        value = next(
            (item.value for definition in project.outline_codes
             if definition.field_id == code.field_id
             for item in definition.values if item.value_id == code.value_id),
            None,
        )
        assert value is not None
        print(value)
    # ExEnd:GetResourceOutlineCode


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
