"""Set the timescale start date for the Gantt chart.

Source: Examples/CSharp/ExPrj.cs, SetGanttChartViewStartDate.
"""
from pathlib import Path
from datetime import datetime
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Project2.mpp")
    project[Prj.TIMESCALE_START] = datetime(2012, 4, 30)
    print(f"Timescale Start: {project[Prj.TIMESCALE_START]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
