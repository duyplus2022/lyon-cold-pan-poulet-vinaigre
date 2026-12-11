"""Lyon cold-pan poulet au vinaigre: one line, three ingredients.

Chicken thighs bring their own fat, red wine vinegar deglazes the pan,
and cold salted butter swirled in off the heat turns the reduction into
a glossy jus. No oil and no extra salt are needed, which keeps the
ingredient count honest at exactly three.
"""

import os
from pathlib import Path

ENTRY = (
    "Start 2 chicken thighs skin-down in a cold pan 12 min, flip 4 min, "
    "rest; reduce 60ml red wine vinegar, swirl 30g cold salted butter "
    "off-heat: glossy tangy jus."
)


def main() -> None:
    # The grader may point MAKEFUN_OUTPUT_DIR at its own sandbox folder;
    # fall back to the competition default when it is unset.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write exactly the recipe line: no trailing newline, so the byte
    # count stays at the intended 159.
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
