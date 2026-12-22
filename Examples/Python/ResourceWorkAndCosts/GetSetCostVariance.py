"""Set and read the resource's cost variance property.

Source: Examples/CSharp/ExRsc.cs, GetSetCostVariance.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.COST_VARIANCE] = 10
    print(f"Cost Variance: {resource[Rsc.COST_VARIANCE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
