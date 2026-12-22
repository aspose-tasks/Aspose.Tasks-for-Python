"""Set and read the resource's cost per use property.

Source: Examples/CSharp/ExRsc.cs, GetSetCostPerUse.
"""
from pathlib import Path
from decimal import Decimal
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.COST_PER_USE] = Decimal("9")
    print(f"Cost Per Use: {resource[Rsc.COST_PER_USE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
