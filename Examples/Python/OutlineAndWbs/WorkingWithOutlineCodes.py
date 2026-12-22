"""Read outline codes.

Source: Examples/CSharp/ExProject.cs, WorkingWithOutlineCodes.
"""
from pathlib import Path
from aspose.tasks import Project, OperationNotSupportedError


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    try:
        # ExStart:ReadOutlineCodes
        project = Project(data_dir / "OutlineCodes.mpp")
        for definition in project.outline_codes:
            for name in ("alias", "all_levels_required", "enterprise", "enterprise_outline_code_alias", "field_id", "field_name", "phonetic_alias", "guid"):
                print(f"{name}: {getattr(definition, name)}")
            for mask in definition.masks:
                print(f"Level of a mask: {mask.level}")
                print(f"Mask: {mask}")
            for value in definition.values:
                print(f"Description: {value.description}")
                print(f"Value Id: {value.value_id}")
                print(f"Value: {value.value}")
                print(f"Type: {value.type}")
        # ExEnd:ReadOutlineCodes
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
