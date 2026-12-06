from pathlib import Path

root = Path(__file__).resolve().parents[1]
theme = root / "theme.css"
marker = "/* Mounty Survey: bundled from snippets/mounty-survey.css. */"
base = theme.read_text().partition(marker)[0].rstrip()
survey = (root / "snippets/mounty-survey.css").read_text()
survey = survey.replace(
    ".markdown-reading-view",
    ":is(body.mounty-survey .markdown-reading-view, .markdown-preview-view.mounty-survey)",
).replace(
    ".markdown-source-view.mod-cm6",
    ".markdown-source-view.mod-cm6:is(.mounty-survey, body.mounty-survey *)",
)
theme.write_text(f"{base}\n\n{marker}\n{survey}")
