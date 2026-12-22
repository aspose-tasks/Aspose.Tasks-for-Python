"""Set and read the project's custom date format property.

Source: Examples/CSharp/ExPrj.cs, GetSetCustomDateFormat.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.CUSTOM_DATE_FORMAT] = "dd MMMM yyyy H:mm"
    print(f"Custom Date Format: {project[Prj.CUSTOM_DATE_FORMAT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
