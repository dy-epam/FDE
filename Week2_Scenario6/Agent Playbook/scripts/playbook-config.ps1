$TemplateToOutputMap = @(
    @{ Template = "01-cognitive-load-map.template.md"; Output = "01-cognitive-load-map.md" },
    @{ Template = "02-delegation-suitability-matrix.template.md"; Output = "02-delegation-suitability-matrix.md" },
    @{ Template = "03-volume-value-analysis.template.md"; Output = "03-volume-value-analysis.md" },
    @{ Template = "04-agent-purpose-document.template.md"; Output = "04-agent-purpose-document.md" },
    @{ Template = "05-system-data-inventory.template.md"; Output = "05-system-data-inventory.md" },
    @{ Template = "06-discovery-questions.template.md"; Output = "06-discovery-questions.md" },
    @{ Template = "CLAUDE.md.template.md"; Output = "CLAUDE.md" }
)

$RequiredRelativePaths = @(
    "01-cognitive-load-map.md",
    "02-delegation-suitability-matrix.md",
    "03-volume-value-analysis.md",
    "04-agent-purpose-document.md",
    "05-system-data-inventory.md",
    "06-discovery-questions.md",
    "CLAUDE.md",
    "run-meta",
    "run-meta/orchestration-state.json",
    "run-meta/orchestration-events.jsonl"
)
