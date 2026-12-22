"""Set and read the resource's accrue at property.

Source: Examples/CSharp/ExRsc.cs, GetSetAccrueAt.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc, CostAccrualType


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.ACCRUE_AT] = CostAccrualType.END
    print(f"Accrue At: {resource[Rsc.ACCRUE_AT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
