"""Set and read the resource's actual overtime cost property.

Source: Examples/CSharp/ExRsc.cs, GetSetActualOvertimeCost.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.ACTUAL_OVERTIME_COST] = Decimal("10")
    print(f"Actual Overtime Cost: {resource[Rsc.ACTUAL_OVERTIME_COST]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
