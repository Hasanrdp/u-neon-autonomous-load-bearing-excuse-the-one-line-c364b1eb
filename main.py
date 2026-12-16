"""Write the one-line excuse this entry is judged on."""

import hashlib
import os
from pathlib import Path

EXPECTED_BYTES = 151
EXPECTED_SHA256 = "adfc233c8447e0fa4a9c862c24475121dfebdd29408ce2b59fe8ce9cef4f4dcc"

LINE = (
    "I meant to remove the shim shifting timestamps by an hour, but finance "
    "closed two quarters on its numbers — fixing my bug now would restate revenue."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    (out_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
