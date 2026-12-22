"""Set and read the resource's is team assignment pool property.

Source: Examples/CSharp/ExRsc.cs, GetSetIsTeamAssignmentPool.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc


def run(output_dir: Path):
    # ExStart
    project = Project()
    resource = project.resources.add("Resource")
    resource[Rsc.IS_TEAM_ASSIGNMENT_POOL] = True
    print(f"Is Team Assignment Pool: {resource[Rsc.IS_TEAM_ASSIGNMENT_POOL]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
