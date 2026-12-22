"""Read the project name and ID from an MPD file.

Source: Examples/CSharp/ExMpdSettings.cs, ImportProjectDataFromMpdFile.
"""
import os
from pathlib import Path
from aspose.tasks import Project, Prj, OperationNotSupportedError
from aspose.tasks.connectivity import MpdSettings


def run(output_dir: Path):
    # ExStart:ImportProjectDataFromMpdFile
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # The original Microsoft Jet OLE DB provider must be installed.
    if os.environ.get("ASPOSE_TASKS_RUN_MPD_EXAMPLES") != "1":
        print("Manual example: enable MPD examples with the required OLE DB provider.")
        return
    settings = MpdSettings(f"Provider=Microsoft.Jet.OLEDB.4.0; Data Source={data_dir / 'MpdFileToRead.mpd'}", 1)
    print(f"Project ID to load: {settings.project_id}")
    project = Project(settings)
    print(project[Prj.NAME])
    # ExEnd:ImportProjectDataFromMpdFile


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
