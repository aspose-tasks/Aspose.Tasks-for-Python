"""Set and read the resource's code property.

Source: Examples/CSharp/ExRsc.cs, GetSetCode.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.CODE] = "555292"
    print(f"Code: {resource[Rsc.CODE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
