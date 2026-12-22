"""Compare working time intervals.

Source: Examples/CSharp/ExWorkingTime.cs, WorkingTimeEquals.
"""
from pathlib import Path
from aspose.tasks import WorkingTime


def run(output_dir: Path):
    # ExStart
    working_time1 = WorkingTime(9, 12)
    working_time2 = WorkingTime(13, 17)
    for label, working_time in ((1, working_time1), (2, working_time2)):
        print(f"Working Time {label} (From): {working_time.from_address}")
        print(f"Working Time {label} (To): {working_time.to}")
    print(f"Are working times equal: {working_time1 == working_time2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
