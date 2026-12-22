"""Configure activity ID renumbering during Primavera XER export.

Source: Examples/CSharp/SavingOptions/ExPrimaveraSaveOptions.cs, WorkWithPrimaveraSaveOptions.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PrimaveraSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkWithPrimaveraSaveOptions
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "EstimatedMilestoneTasks.mpp")
    options = PrimaveraSaveOptions()
    options.activity_id_prefix = "TEST"
    options.activity_id_suffix = 10000
    options.activity_id_increment = 5
    options.renumber_activity_ids = True
    project.save(output_dir / "WorkWithPrimaveraSaveOptions_out.xer", options)
    # ExEnd:WorkWithPrimaveraSaveOptions


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
