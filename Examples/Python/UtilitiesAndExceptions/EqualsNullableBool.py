"""Compare nullable Boolean values and truthiness.

Source: Examples/CSharp/ExNullableBool.cs, EqualsNullableBool.
"""
from pathlib import Path
from aspose.tasks import NullableBool


def run(output_dir: Path):
    # ExStart
    bool1 = NullableBool(True)
    bool2 = NullableBool(True, False)
    print(f"Nullable Bool 1: {bool1}")
    print(f"Nullable Bool 2: {bool2}")
    print(f"Nullable Bool 1 is {bool(bool1)}")
    print(f"Nullable Bool 2 is {bool(bool2)}")
    print(f"Are bools equal: {bool1 == bool2}")
    print(f"Nullable Bool 2 is {bool(bool2)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
