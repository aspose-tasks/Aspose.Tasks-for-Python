"""Set and read the project's critical slack limit property.

Source: Examples/CSharp/ExPrj.cs, GetSetCriticalSlackLimit.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.CRITICAL_SLACK_LIMIT] = 2
    print(f"Critical Slack Limit: {project[Prj.CRITICAL_SLACK_LIMIT]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
