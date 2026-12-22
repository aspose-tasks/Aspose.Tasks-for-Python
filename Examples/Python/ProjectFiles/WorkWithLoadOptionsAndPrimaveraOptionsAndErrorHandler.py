"""Configure Primavera options and a duration parsing callback.

Source: Examples/CSharp/ExLoadOptions.cs, WorkWithLoadOptionsAndPrimaveraOptionsAndErrorHandler.
"""
from pathlib import Path
import re
from datetime import timedelta
from aspose.tasks import Duration, LoadOptions, PrimaveraReadOptions, Project


def run(output_dir: Path):
    # ExStart:WorkWithLoadOptionsAndPrimaveraOptionsAndErrorHandler
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    def parse_error(sender, args):
        if args.field_type is not timedelta:
            raise args.exception
        print(f"Object field: {args.field_name}, Object field type: {args.field_type}, Invalid value: {args.invalid_value}")
        duration = re.sub(r"\*\*(\d+)Hrs(\d+)Mins(\d+)Secs\*\*", r"PT\1H\2M\3S", args.invalid_value)
        value = Duration.parse_time_span(duration)
        print(f"New value: {value}")
        return value

    options = LoadOptions()
    primavera_options = PrimaveraReadOptions()
    primavera_options.project_uid = 3882
    options.primavera_read_options = primavera_options
    options.error_handler = parse_error
    project = Project(data_dir / "PrimaveraProject.xml", options)
    # ExEnd:WorkWithLoadOptionsAndPrimaveraOptionsAndErrorHandler


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
