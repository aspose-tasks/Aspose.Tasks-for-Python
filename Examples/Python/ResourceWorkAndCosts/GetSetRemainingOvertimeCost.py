"""Set and read the resource's remaining overtime cost property.

Source: Examples/CSharp/ExRsc.cs, GetSetRemainingOvertimeCost.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.REMAINING_OVERTIME_COST] = Decimal("3")
    print(f"Remaining Overtime Cost: {resource[Rsc.REMAINING_OVERTIME_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
