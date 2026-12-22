"""Set and read the project's auto add new resources and tasks property.

Source: Examples/CSharp/ExPrj.cs, GetSetAutoAddNewResourcesAndTasks.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.AUTO_ADD_NEW_RESOURCES_AND_TASKS] = True
    print(f"Auto Add New Resources And Tasks: {project[Prj.AUTO_ADD_NEW_RESOURCES_AND_TASKS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
