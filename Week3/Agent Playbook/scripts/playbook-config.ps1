# Playbook Configuration — Gate 3 MedFlex
# Dot-source this from bootstrap and validation scripts.

$TemplateToOutputMap = @(
    @{ Template = "01-problem-framing.template.md"; Output = "01-problem-framing.md" }
    @{ Template = "02-intake-scope.template.md"; Output = "02-intake-scope.md" }
    @{ Template = "03-architecture.template.md"; Output = "03-architecture.md" }
    @{ Template = "04a-capability-spec.template.md"; Output = "04a-capability-spec-intake-parser.md" }
    @{ Template = "04b-capability-spec.template.md"; Output = "04b-capability-spec-matching-agent.md" }
    @{ Template = "05-build-loop-response.template.md"; Output = "05-build-loop-response.md" }
    @{ Template = "06-client-feedback.template.md"; Output = "06-client-feedback.md" }
    @{ Template = "07-validation-plan.template.md"; Output = "07-validation-plan.md" }
    @{ Template = "08-reflection.template.md"; Output = "08-reflection.md" }
    @{ Template = "09-self-spec-reflection.template.md"; Output = "09-self-spec-reflection.md" }
)

$RequiredRelativePaths = @(
    "01-problem-framing.md"
    "02-intake-scope.md"
    "03-architecture.md"
    "04a-capability-spec-intake-parser.md"
    "04b-capability-spec-matching-agent.md"
    "05-build-loop-response.md"
    "06-client-feedback.md"
    "07-validation-plan.md"
    "08-reflection.md"
    "09-self-spec-reflection.md"
    "glossary.md"
    "run-meta"
    "run-meta/orchestration-state.json"
    "run-meta/orchestration-events.jsonl"
)

$ScenarioId = "W3-MedFlex"
$ScenarioName = "MedFlex Healthcare Staffing"
