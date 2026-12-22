"""Set and read the resource's cost center property.

Source: Examples/CSharp/ExRsc.cs, GetSetCostCenter.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.COST_CENTER] = "Center"
    print(f"Cost Center: {resource[Rsc.COST_CENTER]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
