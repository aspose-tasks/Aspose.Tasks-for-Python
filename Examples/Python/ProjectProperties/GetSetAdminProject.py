"""Set and read the project's admin project property.

Source: Examples/CSharp/ExPrj.cs, GetSetAdminProject.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.ADMIN_PROJECT] = True
    print(f"Admin Project: {project[Prj.ADMIN_PROJECT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
