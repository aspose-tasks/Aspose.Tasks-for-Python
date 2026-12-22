"""Set and read the resource's is budget property.

Source: Examples/CSharp/ExRsc.cs, GetSetIsBudget.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.IS_BUDGET] = True
    print(f"Is Budget: {resource[Rsc.IS_BUDGET]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
