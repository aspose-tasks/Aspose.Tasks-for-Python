"""Parse estimated and elapsed durations.

Source: Examples/CSharp/ExDuration.cs, TestDurationParse.
"""
from pathlib import Path
from aspose.tasks import Duration, Project, culture


def run(output_dir: Path):
    # ExStart:TestDurationParse
    project = Project()
    with culture("en-US"):
        duration1 = Duration.parse(project, "1d?")
        print(f"The parsed time span: {duration1.time_span}")
        print(f"The parsed time unit: {duration1.time_unit}")
        print(f"Is estimated duration?: {duration1.is_estimated}")
        print(f"Is elapsed duration?: {duration1.is_elapsed}")
        print()

        duration2 = Duration.parse(project, "0.2 eweek")
        print(f"The parsed time span: {duration2.time_span}")
        print(f"The parsed time unit: {duration2.time_unit}")
        print(f"Is estimated duration?: {duration2.is_estimated}")
        print(f"Is elapsed duration?: {duration2.is_elapsed}")
    # ExEnd:ConvertTimeSpanFromString

    assert duration1.is_estimated
    assert not duration1.is_elapsed
    assert not duration2.is_estimated
    assert duration2.is_elapsed


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
