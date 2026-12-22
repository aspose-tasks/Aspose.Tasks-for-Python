"""Read and set the baseline save time.

Source: Examples/CSharp/ExProject.cs, WorkWithBaselineSaveTime.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import Project, BaselineType


def run(output_dir: Path):
    # ExStart:WorkWithBaselineSaveTime
    project = Project()
    print(f"Baseline save time before: {project.get_baseline_save_time(BaselineType.BASELINE)}")
    project.set_baseline_save_time(BaselineType.BASELINE, datetime.today().replace(hour=0, minute=0, second=0, microsecond=0))
    print(f"Baseline save time after: {project.get_baseline_save_time(BaselineType.BASELINE)}")
    # ExEnd:WorkWithBaselineSaveTime


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
