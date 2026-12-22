"""Set and read the project's inserted projects like summary property.

Source: Examples/CSharp/ExPrj.cs, GetSetInsertedProjectsLikeSummary.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.INSERTED_PROJECTS_LIKE_SUMMARY] = True
    print(f"Inserted Projects Like Summary: {project[Prj.INSERTED_PROJECTS_LIKE_SUMMARY]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
