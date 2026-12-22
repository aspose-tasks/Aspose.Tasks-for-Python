"""Inspect Gantt chart auto filters.

Source: Examples/CSharp/ExGanttChartView.cs, WorkWithAutoFilters.
"""
from pathlib import Path
from aspose.tasks import Prj, Project, ViewScreen


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "AutoFilterOnFinishColumn.mpp")
    project[Prj.STATUS_DATE] = project[Prj.START_DATE]
    view = next(view for view in project.views if view.screen == ViewScreen.GANTT)
    for item in view.auto_filters:
        criteria = item.criteria
        print(f"Criteria: {criteria}")
        print(f"Criteria field: {criteria.field.name}")
        print(f"Criteria test condition: {criteria.test.name}")
        print("Criteria values: " + ", ".join(str(value) for value in criteria.values if value is not None))
        print()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
