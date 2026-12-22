"""Inspect gridline hashes.

Source: Examples/CSharp/ExGridline.cs, GetHashCodeGridline.
"""
from pathlib import Path
from aspose.tasks.visualization import Gridline


def run(output_dir: Path):
    # ExStart:GetHashCodeGridline
    first, second = Gridline(), Gridline()
    print(f"Gridline 1 Hash Code: {hash(first)}")
    print(f"Gridline 2 Hash Code: {hash(second)}")
    # ExEnd:GetHashCodeGridline


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
