"""Set and read the resource's phonetics property.

Source: Examples/CSharp/ExRsc.cs, GetSetPhonetics.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.PHONETICS] = "Phonetics"
    print(f"Phonetics: {resource[Rsc.PHONETICS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
