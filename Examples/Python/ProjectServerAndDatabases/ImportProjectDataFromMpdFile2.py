"""Load project data through MPD database settings.

Source: Examples/CSharp/ExMpdSettings.cs, ImportProjectDataFromMpdFile2.
"""
import os
from pathlib import Path
from aspose.tasks import Project, Prj, OperationNotSupportedError
from aspose.tasks.connectivity import MpdSettings


def run(output_dir: Path):
    # ExStart:ImportProjectDataFromMpdFile2
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # The original Microsoft Jet OLE DB provider must be installed.
    if os.environ.get("ASPOSE_TASKS_RUN_MPD_EXAMPLES") != "1":
        print("Manual example: enable MPD examples with the required OLE DB provider.")
        return
    settings = MpdSettings(f"Provider=Microsoft.Jet.OLEDB.4.0; Data Source={data_dir / 'MpdFileToRead.mpd'}", 1)
    try:
        project = Project(settings)
        print(project[Prj.NAME])
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd:ImportProjectDataFromMpdFile2


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
