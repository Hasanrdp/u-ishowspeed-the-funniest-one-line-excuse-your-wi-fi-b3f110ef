"""Write the router's one-line excuse to /output/entry.txt."""

import hashlib
import os

LINE = (
    "You unplug me and call it tech support, connect 40 devices, "
    "let the neighbour's microwave shout over me, "
    "then wonder why I play dead."
)
EXPECTED_BYTES = 133
EXPECTED_SHA256 = "25a73ee6f62bb93ad65573a72344f38edb73cbf6630b8f7443e9cd7f492caf62"


def main() -> None:
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 200, "gate: 1 to 200 characters"
    assert LINE.splitlines() == [LINE], "gate: exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
