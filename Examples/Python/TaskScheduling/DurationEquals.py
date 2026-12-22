"""Compare durations.

Source: Examples/CSharp/ExDuration.cs, DurationEquals.
"""
from pathlib import Path
from aspose.tasks import Project, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    duration1 = project.get_duration(1, TimeUnitType.DAY)
    duration2 = project.get_duration(1, TimeUnitType.DAY)
    duration3 = project.get_duration(1, TimeUnitType.HOUR)

    print(f"Duration 1: {duration1.time_span}")
    print(f"Duration 2: {duration2.time_span}")
    print(f"Duration 3: {duration3.time_span}")
    print(f"Are durations 1 and 2 equal: {duration1 == duration2}")
    print(f"Are durations 1 and 3 equal: {duration1 == duration3}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
