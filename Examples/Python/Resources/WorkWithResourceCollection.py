"""Add, find and delete project resources.

Source: Examples/CSharp/ExResourceCollection.cs, WorkWithResourceCollection.
"""
from pathlib import Path
from aspose.tasks import Prj, Project, ResourceType, Rsc


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithResourceCollection
    project = Project(data_dir / "SampleProject.mpp")
    resource = project.resources.add()
    resource[Rsc.TYPE] = ResourceType.WORK
    developer = project.resources.add("Developer")
    developer[Rsc.TYPE] = ResourceType.WORK
    manager = project.resources.add("Manager", developer[Rsc.ID])
    manager[Rsc.TYPE] = ResourceType.WORK
    project.resources.get_by_id(4)[Rsc.CODE] = "12345"
    project.resources.get_by_uid(4)[Rsc.CODE] = "54321"
    project.resources.get_by_id(1)
    print(f"Print the resources of {project.resources.parent_project[Prj.NAME]} project.")
    print(f"Count of resources: {len(project.resources)}")
    for resource in project.resources:
        print(f"Resource Name: {resource[Rsc.NAME]}")
    print()
    # Resource collections do not support clear().
    for resource in list(project.resources):
        resource.delete()
    # ExEnd:WorkWithResourceCollection


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
