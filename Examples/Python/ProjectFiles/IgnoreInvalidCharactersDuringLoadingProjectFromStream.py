"""Recover malformed duration fields using a parse-error callback.

Source: Examples/CSharp/ExProject.cs, IgnoreInvalidCharactersDuringLoadingProjectFromStream.
"""
from pathlib import Path
import io
import re
from datetime import timedelta

from aspose.tasks import Project, Duration, Prj


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    def parse_error(sender, args):
        if args.field_type is not timedelta:
            raise args.exception
        print(f"Object field: {args.field_name}, Invalid value: {args.invalid_value}")
        duration = re.sub(r"\*\*(\d+)Hrs(\d+)Mins(\d+)Secs\*\*", r"PT\1H\2M\3S", args.invalid_value)
        value = Duration.parse_time_span(duration)
        print(f"New value: {value}")
        return value

    xml = (data_dir / "IgnoreInvalidCharacters.xml").read_text(encoding="utf-8-sig")
    xml = re.sub(r"PT(\d+)H(\d+)M(\d+)S", r"**\1Hrs\2Mins\3Secs**", xml)
    # ExStart:IgnoreInvalidCharactersDuringLoadingProjectFromStream
    with io.BytesIO(xml.encode("utf-8")) as stream:
        project = Project(stream, parse_error)
        print(project[Prj.NAME])
    destination = output_dir / "IgnoreInvalidCharacters_out.xml"
    destination.write_text(xml, encoding="utf-8")
    project = Project(destination, parse_error)
    print(project[Prj.NAME])
    # ExEnd:IgnoreInvalidCharactersDuringLoadingProjectFromStream


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
