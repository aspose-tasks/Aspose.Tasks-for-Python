"""Compare duration hash codes.

Source: Examples/CSharp/ExDuration.cs, GetDurationHashCode.
"""
from pathlib import Path
from aspose.tasks import Project, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    duration1 = project.get_duration(1, TimeUnitType.DAY)
    duration2 = project.get_duration(1, TimeUnitType.DAY)
    duration3 = project.get_duration(1, TimeUnitType.HOUR)
    hash1, hash2, hash3 = hash(duration1), hash(duration2), hash(duration3)

    print(f"Duration 1 Hash Code: {hash1}")
    print(f"Duration 2 Hash Code: {hash2}")
    print(f"Are duration's hash codes of duration 1 and duration 2 equal: {hash1 == hash2}")
    print(f"Duration 1 Hash Code: {hash1}")
    print(f"Duration 3 Hash Code: {hash3}")
    print(f"Are duration's hash codes of duration 1 and 3 equal: {hash1 == hash3}")
    # ExEnd
    assert hash1 == hash2
    assert hash3 != hash1
    assert hash3 != hash2


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
