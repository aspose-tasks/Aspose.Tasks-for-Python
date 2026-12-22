"""Set and read the resource's booking type property.

Source: Examples/CSharp/ExRsc.cs, GetSetBookingType.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc, BookingType


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.BOOKING_TYPE] = BookingType.COMMITTED
    print(f"Booking Type: {resource[Rsc.BOOKING_TYPE]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
