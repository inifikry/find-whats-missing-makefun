import os

ENTRY = """Find What's Missing, No Helper Column (Excel 365)
Paste in E2 only; it spills down, never drag it:
=UNIQUE(FILTER(A2:A1000,(A2:A1000<>"")*ISNA(MATCH(A2:A1000,$C$2:$C$1000,0)),"All matched"))

A Expected | C Paid | E result
INV-101 | INV-102 | INV-101
INV-102 | INV-104 | INV-103
INV-103 | |
INV-104 | |

When: reconcile invoices/orders/IDs in A against payments/received in C. Replaces a lookup helper dragged down 999 rows, filtering #N/A, then deleting it, every week; edit either list, it updates instantly.
How: MATCH(...,0) is an exact lookup in C; ISNA means not found; FILTER keeps those rows; UNIQUE dedupes; blanks ignored; none missing shows "All matched".

Errors:
- #SPILL!: clear E3 downwards.
- All missing: text "101" vs number 101, or trailing spaces; unify types and trim.
- Past row 1000 ignored: extend both ranges together.
- #NAME?/#CALC!: needs Microsoft 365 FILTER+UNIQUE.
- Case is ignored (INV-1 = inv-1); duplicate rows in C are harmless.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
