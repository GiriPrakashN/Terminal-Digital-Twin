from pathlib import Path


content = Path(
    "app/sample_data/MDNTSN614AINCCUINCCUBW_E22.EDI"
).read_text(
    encoding="utf-8",
    errors="ignore",
)

print(content[:5000])