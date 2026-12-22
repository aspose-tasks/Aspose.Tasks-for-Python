"""Inspect graphical indicator conditions.

Source: Examples/CSharp/ExGraphicalIndicators.cs, PrintGraphicalIndicatorsInfo.
"""
from pathlib import Path
from aspose.tasks import Project


def run(output_dir: Path):
    # ExStart:PrintGraphicalIndicatorsInfo
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "graphical_indicators.mpp")
    for definition in project.extended_attributes:
        indicator = definition.graphical_indicator
        if indicator is None:
            continue
        print(f"GI for field '{definition.field_name}':")
        for criterion in indicator.criteria:
            print(f"Row type: {criterion.row_type}")
            print(f"Image index: {criterion.image_index}")
            values = [str(criterion.test)]
            if criterion.value1 is not None:
                values.append(str(criterion.value1.raw_value))
            if criterion.value2 is not None:
                values.append(str(criterion.value2.raw_value))
            print(" ".join(values))
    # ExEnd:PrintGraphicalIndicatorsInfo


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
