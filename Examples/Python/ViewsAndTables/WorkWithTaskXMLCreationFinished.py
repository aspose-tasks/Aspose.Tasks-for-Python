"""Preserve the empty upstream example method.

Source: Examples/CSharp/ExResourceViewColumn.cs, WorkWithTaskXMLCreationFinished.
"""
from pathlib import Path



def run(output_dir: Path):
    # The original source method is empty.
    pass


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
