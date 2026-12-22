"""Read an MPX file through a text reader with an explicit encoding.

Source: Examples/CSharp/ExProject.cs, WorkingWithEncodings.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:WorkingWithEncodings
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    with (data_dir / "EUC-KR-encoding.mpx").open("r", encoding="iso-8859-1", newline="") as reader:
        project = Project(reader)
        print(list(project.root_task.children)[0][Tsk.NAME])
        project.save(output_dir / "WorkingWithEncodings_out.mpx", SaveFileFormat.MPX)
    # ExEnd:WorkingWithEncodings


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
