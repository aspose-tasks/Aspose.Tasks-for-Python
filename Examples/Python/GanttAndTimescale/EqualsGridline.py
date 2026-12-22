"""Compare gridlines by type.

Source: Examples/CSharp/ExGridline.cs, EqualsGridline.
"""
from pathlib import Path
from aspose.tasks.visualization import Gridline, GridlineType


def run(output_dir: Path):
    # ExStart:EqualsGridline
    first, second = Gridline(), Gridline()
    print(f"Gridline 1 Type: {first.gridline_type}")
    print(f"Gridline 2 Type: {second.gridline_type}")
    print(f"Are gridlines equal: {first == second}")
    first.gridline_type = GridlineType.BAR_ROWS
    print(f"Gridline 1 Type: {first.gridline_type}")
    print(f"Are gridlines equal: {first == second}")
    # ExEnd:EqualsGridline


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
