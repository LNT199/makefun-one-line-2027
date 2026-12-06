"""One-line prediction for Bitcoin in 2027.

This program writes a single-sentence prediction about Bitcoin in 2027
to entry.txt in the output directory, so a judging harness can read it.
"""

import os

ENTRY = (
    "Bitcoin ships a quantum-proof upgrade in 2027, reclaims $60,000, "
    "and crashes back below $44,000 — cracked by one short-seller's "
    "forged PDF, zero qubits required."
)

def main():
    """Write the prediction to entry.txt and print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
