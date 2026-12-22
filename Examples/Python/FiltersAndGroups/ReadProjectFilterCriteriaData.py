"""Read nested task filter criteria.

Source: Examples/CSharp/ExProject.cs, ReadFilterCriteriaData.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadFilterCriteriaData
    project = Project(data_dir / "Project2003.mpp")
    criteria = list(project.task_filters)[1].criteria
    print(len(criteria.criteria_rows))
    print(criteria.operation)
    first, second = criteria.criteria_rows[0], criteria.criteria_rows[1]
    print(first.test)
    print(first.field)
    print(first.values[0])
    print(second.operation)
    print(len(second.criteria_rows))
    for row in second.criteria_rows:
        print(row.test)
        print(row.field)
        print(row.values[0])
    print(criteria)
    # ExEnd:ReadFilterCriteriaData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
