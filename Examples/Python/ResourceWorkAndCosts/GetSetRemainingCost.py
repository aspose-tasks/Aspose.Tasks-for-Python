"""Set and read the resource's remaining cost property.

Source: Examples/CSharp/ExRsc.cs, GetSetRemainingCost.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.REMAINING_COST] = Decimal("2")
    print(f"Remaining Cost: {resource[Rsc.REMAINING_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
