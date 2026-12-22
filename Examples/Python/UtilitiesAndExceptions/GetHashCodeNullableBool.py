"""Read nullable Boolean hash codes.

Source: Examples/CSharp/ExNullableBool.cs, GetHashCodeNullableBool.
"""
from pathlib import Path
from aspose.tasks import NullableBool


def run(output_dir: Path):
    # ExStart
    bool1 = NullableBool(True)
    bool2 = NullableBool(True, False)
    print(f"Bool 1: {bool1} Hash Code 1: {hash(bool1)}")
    print(f"Bool 2: {bool2} Hash Code 2: {hash(bool2)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
