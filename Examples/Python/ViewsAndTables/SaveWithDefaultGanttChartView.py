"""Set the default Gantt chart view and save view data.

Source: Examples/CSharp/ExProject.cs, SaveWithDefaultGanttChartView.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import MPPSaveOptions
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "Project5.mpp")
        view = None
        for candidate in project.views:
            if candidate.name == "&Gantt Chart":
                view = candidate
        project.default_view = view
        options = MPPSaveOptions()
        options.write_view_data = True
        project.save(output_dir / "SaveGantChartView_out.mpp", options)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
