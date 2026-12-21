"""Entry for the make.fun bounty: AI stocks or Bitcoin, one year out.

The line names both AI stocks and Bitcoin, commits without
hedging — Bitcoin wins the next 12 months — and gives the why in
one pass: AI must defend peak margins after a capex feast, while
scarce Bitcoin only needs rescue liquidity to find it. The line
is 166 characters, inside the 180-character cap. The contrast —
defending a feast versus waiting to be found — is the memory hook.
"""

ENTRY = (
    "Bitcoin will beat AI stocks over the next 12 months: AI must "
    "defend peak margins after a capex feast, while scarce Bitcoin "
    "just waits for rescue liquidity to find it."
)


def main() -> None:
    """Write the entry line to the output files and echo it."""
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
