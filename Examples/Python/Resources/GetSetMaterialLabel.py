"""Set and read the resource's material label property.

Source: Examples/CSharp/ExRsc.cs, GetSetMaterialLabel.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.MATERIAL_LABEL] = "kg"
    print(f"Material Label: {resource[Rsc.MATERIAL_LABEL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
