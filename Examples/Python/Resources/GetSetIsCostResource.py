"""Set and read the resource's is cost resource property.

Source: Examples/CSharp/ExRsc.cs, GetSetIsCostResource.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.IS_COST_RESOURCE] = True
    print(f"Is Cost Resource: {resource[Rsc.IS_COST_RESOURCE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
