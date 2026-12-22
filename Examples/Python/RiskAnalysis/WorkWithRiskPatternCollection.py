"""Add, edit and remove risk patterns.

Source: Examples/CSharp/ExRiskPatternCollection.cs, WorkWithRiskPatternCollection.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.riskanalysis import (
    ConfidenceLevel,
    ProbabilityDistributionType,
    RiskAnalysisSettings,
    RiskPattern,
)


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    settings = RiskAnalysisSettings()
    settings.iterations_count = 200
    project = Project(data_dir / "Software Development Plan-1.mpp")
    task1 = project.root_task.children.get_by_id(17)
    task2 = project.root_task.children.get_by_id(18)

    patterns = settings.patterns
    pattern1 = RiskPattern(task1)
    pattern1.distribution = ProbabilityDistributionType.NORMAL
    pattern1.optimistic = 60
    pattern1.pessimistic = 140
    pattern1.confidence_level = ConfidenceLevel.CL75
    pattern2 = RiskPattern(task2)
    pattern2.distribution = ProbabilityDistributionType.NORMAL
    pattern2.optimistic = 70
    pattern2.pessimistic = 130
    pattern2.confidence_level = ConfidenceLevel.CL75
    patterns.append(pattern1)
    patterns.append(pattern2)

    def print_patterns():
        for pattern in patterns:
            print(f"Task: {pattern.task}")
            print(f"Distribution: {pattern.distribution}")
            print(f"Optimistic: {pattern.optimistic}")
            print(f"Pessimistic: {pattern.pessimistic}")
            print(f"Confidence Level: {pattern.confidence_level}")
            print()

    print(f"Patterns count: {len(patterns)}")
    print_patterns()
    patterns[task1].optimistic = 70
    patterns[task1].pessimistic = 140
    print("Print edited patterns:")
    print_patterns()

    print("Removing the first pattern...")
    patterns.remove(pattern1)
    print(f"Is collection contains the first pattern?: {pattern1 in patterns}")
    assert pattern1 not in patterns
    for pattern in list(patterns):
        patterns.remove(pattern)
    patterns.clear()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
