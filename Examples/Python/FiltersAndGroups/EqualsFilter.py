"""Compare filters by UID.

Source: Examples/CSharp/ExFilter.cs, EqualsFilter.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "ReadFilterDefinitionData.mpp")
    filters = list(project.task_filters)
    filter1, filter2 = filters[0], filters[1]
    print(f"Filter 1 UID: {filter1.uid}")
    print(f"Filter 2 UID: {filter2.uid}")
    print(f"Are filters equal: {filter1 == filter2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
