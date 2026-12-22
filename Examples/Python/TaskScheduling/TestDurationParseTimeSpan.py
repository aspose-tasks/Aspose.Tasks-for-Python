"""Parse an ISO time span.

Source: Examples/CSharp/ExDuration.cs, TestDurationParseTimeSpan.
"""
from pathlib import Path
from aspose.tasks import Duration


def run(output_dir: Path):
    # ExStart:ConvertTimeSpanFromString
    time_span = Duration.parse_time_span("PT1H10M30S")
    print(f"The parsed time span: {time_span}")
    # ExEnd:ConvertTimeSpanFromString


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
