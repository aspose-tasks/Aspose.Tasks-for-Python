"""Set resource notes and read their text and RTF.

Source: Examples/CSharp/ExRsc.cs, GetSetNotes.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.NOTES_TEXT] = "Resource Notes"
    print(f"Notes text: {resource[Rsc.NOTES_TEXT]}")
    print(f"Notes RTF: {resource[Rsc.NOTES_RTF]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
