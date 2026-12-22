"""Work with project view collections.

Source: Examples/CSharp/ExViewCollection.cs, WorkWithViewCollection.
"""
from pathlib import Path
from aspose.tasks import GanttChartView, Prj, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    for index, view in enumerate(list(project.views)):
        view.page_info.header.centered_text = f"Header {index}"
    project.views.append(GanttChartView())
    print(f"Iterate over views of {project.views.parent_project[Prj.NAME]} project.")
    print(f"Project view count: {len(project.views)}\n")
    for view in project.views:
        print(f"Name: {view.name}")
    project.views.clear()
    for view in list(project.views):
        if view in project.views:
            project.views.remove(view)
    for view in list(project.views):
        if view in project.views:
            project.views.remove(view)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
