"""Set and read the project's are editable actual costs property.

Source: Examples/CSharp/ExPrj.cs, GetSetAreEditableActualCosts.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.ARE_EDITABLE_ACTUAL_COSTS] = True
    print(f"Are Editable Actual Costs: {project[Prj.ARE_EDITABLE_ACTUAL_COSTS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
