"""Find a view by name or screen type.

Source: Examples/CSharp/ExViewCollection.cs, ViewCollectionGetByViewScreen.
"""
from pathlib import Path
from aspose.tasks import Project, ViewScreen


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project1.mpp")
    gantt_chart_view = project.views.get_by_name("&Gantt Chart")
    gantt_chart_view2 = project.views.get_by_view_screen(ViewScreen.GANTT)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
