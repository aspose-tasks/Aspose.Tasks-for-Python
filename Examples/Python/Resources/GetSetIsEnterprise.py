"""Set and read the resource's is enterprise property.

Source: Examples/CSharp/ExRsc.cs, GetSetIsEnterprise.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.IS_ENTERPRISE] = True
    print(f"Is Enterprise: {resource[Rsc.IS_ENTERPRISE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
