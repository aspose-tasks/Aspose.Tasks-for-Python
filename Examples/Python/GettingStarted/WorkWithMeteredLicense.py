"""Apply a metered license and inspect consumption.

Source: Examples/CSharp/ExMetered.cs, WorkWithMeteredLicense.
"""
import os
from pathlib import Path
from aspose.tasks import Metered, Prj, Project


def run(output_dir: Path):
    # ExStart:WorkWithMeteredLicense
    public_key = os.environ.get("ASPOSE_TASKS_METERED_PUBLIC_KEY")
    private_key = os.environ.get("ASPOSE_TASKS_METERED_PRIVATE_KEY")
    if not public_key or not private_key:
        print("Manual example: metered license keys are required.")
        return
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    metered = Metered()
    metered.set_metered_key(public_key, private_key)
    try:
        project = Project(data_dir / "Project2.mpp")
        print(f"Project Name: {project[Prj.NAME]}")
        print(f"Credits spent: {Metered.get_consumption_credit()}")
        print(f"Bytes consumed: {Metered.get_consumption_quantity()}")
    finally:
        metered.reset_metered_key()
    # ExEnd:WorkWithMeteredLicense


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
