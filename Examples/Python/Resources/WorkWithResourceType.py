"""Create work, material and cost resources.

Source: Examples/CSharp/ExResourceType.cs, WorkWithResourceType.
"""
from pathlib import Path
from decimal import Decimal

from aspose.tasks import Project, ResourceType, Rsc


def run(output_dir: Path):
    # ExStart:WorkWithResourceType
    project = Project()
    work = project.resources.add("Work resource")
    work[Rsc.TYPE] = ResourceType.WORK
    material = project.resources.add("Material resource")
    material[Rsc.TYPE] = ResourceType.MATERIAL
    material[Rsc.MATERIAL_LABEL] = "kg"
    cost = project.resources.add("Cost resource")
    cost[Rsc.TYPE] = ResourceType.COST
    cost[Rsc.COST] = Decimal("59.99")
    # ExEnd:WorkWithResourceType


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
