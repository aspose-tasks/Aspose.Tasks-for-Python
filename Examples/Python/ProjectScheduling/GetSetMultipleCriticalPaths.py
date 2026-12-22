"""Set and read the project's multiple critical paths property.

Source: Examples/CSharp/ExPrj.cs, GetSetMultipleCriticalPaths.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.MULTIPLE_CRITICAL_PATHS] = True
    print(f"Multiple Critical Paths: {project[Prj.MULTIPLE_CRITICAL_PATHS]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
