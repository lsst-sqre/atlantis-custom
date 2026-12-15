"""Update image tags on FROM lines in the Dockerfile to their latest releases.

Only release versions (``1.2.3`` or ``v1.2.3``) are updated, and only to
another release with the same ``v`` prefix, so pre-releases are ignored, and
a tag with a variant suffix, such as ``v1.2.3-debian``, is only updated to a
release with the same suffix.
Tags are listed with `crane <https://github.com/google/go-containerregistry>`__,
which mise installs.
"""

import re
import subprocess
import sys
from pathlib import Path

DOCKERFILE = Path(__file__).parent.parent / "Dockerfile"

FROM_RE = re.compile(
    r"^(?P<prefix>FROM\s+(?:--platform=\S+\s+)?(?P<image>[^\s:@$]+):)"
    r"(?P<v>v?)(?P<version>\d+\.\d+\.\d+)(?P<variant>-[A-Za-z0-9.]+)?"
    r"(?P<suffix>(?:\s.*)?)$"
)


def parse(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def latest_version(image: str, v: str, variant: str) -> str | None:
    result = subprocess.run(
        ["crane", "ls", image], capture_output=True, text=True, check=True
    )
    tag_re = re.compile(rf"^{v}(\d+\.\d+\.\d+){re.escape(variant)}$")
    versions = [
        m.group(1)
        for tag in result.stdout.split()
        if (m := tag_re.match(tag))
    ]
    return max(versions, key=parse) if versions else None


def main() -> int:
    lines = DOCKERFILE.read_text().splitlines(keepends=True)
    changed = False
    for i, line in enumerate(lines):
        if not (m := FROM_RE.match(line.rstrip("\n"))):
            continue
        image, v, current = m["image"], m["v"], m["version"]
        variant = m["variant"] or ""
        latest = latest_version(image, v, variant)
        if latest is None or parse(latest) <= parse(current):
            continue
        print(f"{image}: {v}{current}{variant} -> {v}{latest}{variant}")
        lines[i] = f"{m['prefix']}{v}{latest}{variant}{m['suffix']}\n"
        changed = True
    if changed:
        DOCKERFILE.write_text("".join(lines))
    else:
        print("All Dockerfile images are up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
