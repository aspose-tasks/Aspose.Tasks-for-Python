"""Inspect filter expressions and nested rows.

Source: Examples/CSharp/ExFilterCriteria.cs, ReadFilterCriteriaData.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadFilterCriteriaData
    project = Project(data_dir / "Project2003.mpp")
    criteria = list(project.task_filters)[1].criteria
    print(f"Count of criteria rows: {len(criteria.criteria_rows)}")
    for row in criteria.criteria_rows:
        print(f"Field: {row.field.name}")
        print(f"Operation: {row.operation.name}")
        print(f"Test: {row.test.name}")
        values = [value for value in row.values if value is not None]
        if values:
            print(f"Value{'s' if len(values) != 1 else ''}: {', '.join(map(str, values))}")
    print(criteria.operation.name)
    first, second = criteria.criteria_rows[0], criteria.criteria_rows[1]
    print("Criteria filter 1:")
    print(first)
    print(second.operation.name)
    print(len(second.criteria_rows))
    print("Criteria filter 2:")
    print(second)
    for label, row in zip(("21", "22"), second.criteria_rows):
        print(f"Criteria filter {label}:")
        print(row)
    # ExEnd:ReadFilterCriteriaData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
