"""Export a project to CSV.

Source: Examples/CSharp/ExSaveFileFormat.cs, SaveProjectAsCsv.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:SaveProjectAsCSV
    project = Project(data_dir / "CreateProject1.mpp")
    project.save(output_dir / "SaveProjectAsCSV_out.csv", SaveFileFormat.CSV)
    # ExEnd:SaveProjectAsCSV


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
