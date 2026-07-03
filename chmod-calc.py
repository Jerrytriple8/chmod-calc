#!/usr/bin/env python3
"""chmod-calc: Convert between octal and symbolic file permissions."""

import sys

SYMBOL_MAP = [
    ("---", 0), ("--x", 1), ("-w-", 2), ("-wx", 3),
    ("r--", 4), ("r-x", 5), ("rw-", 6), ("rwx", 7),
]
OCT_TO_SYM = {oct_val: sym for sym, oct_val in SYMBOL_MAP}
SYM_TO_OCT = {sym: oct_val for sym, oct_val in SYMBOL_MAP}

PRESETS = [
    (600, "Private files (SSH keys, etc.)"),
    (644, "Regular files"),
    (755, "Executables, directories"),
    (700, "Private directories"),
    (711, "Directories with execute-only access"),
    (640, "Group-readable files"),
    (660, "Group read-write files"),
    (750, "Group-accessible directories"),
    (777, "World-writable (dangerous!)"),
    (775, "Shared directories"),
    (400, "Read-only (owner)"),
    (444, "Read-only (everyone)"),
]


def octal_to_symbolic(octal: int) -> str:
    """Convert 3-digit octal to symbolic string."""
    if not (0 <= octal <= 777):
        raise ValueError(f"Octal must be 000-777, got {octal}")
    digits = [int(d) for d in f"{octal:03d}"]
    return "".join(OCT_TO_SYM[d] for d in digits)


def symbolic_to_octal(sym: str) -> int:
    """Convert symbolic string to octal."""
    if len(sym) != 9:
        raise ValueError(f"Symbolic must be 9 chars (rwxrwxrwx), got '{sym}' ({len(sym)} chars)")
    groups = [sym[i:i+3] for i in range(0, 9, 3)]
    result = 0
    for i, group in enumerate(groups):
        if group not in SYM_TO_OCT:
            raise ValueError(f"Invalid permission group: '{group}'")
        result += SYM_TO_OCT[group] * (10 ** (2 - i))
    return result


def is_octal(s: str) -> bool:
    """Check if string looks like octal permission."""
    return s.isdigit() and len(s) == 3 and all(c in "01234567" for c in s)


def is_symbolic(s: str) -> bool:
    """Check if string looks like symbolic permission."""
    if len(s) != 9:
        return False
    valid = set("rwx-")
    return all(c in valid for c in s)


def explain(octal: int, symbolic: str):
    """Print detailed breakdown of permission."""
    print(f"\n{octal} -> {symbolic}\n")
    labels = ["Owner", "Group", "Other"]
    digits = [int(d) for d in f"{octal:03d}"]
    groups = [symbolic[i:i+3] for i in range(0, 9, 3)]
    for label, digit, group in zip(labels, digits, groups):
        bits = []
        if digit & 4: bits.append("4")
        if digit & 2: bits.append("2")
        if digit & 1: bits.append("1")
        sum_str = "+".join(bits) if bits else "0"
        print(f"  {label}:  {group}  ({digit} = {sum_str})")
    print()


def show_presets():
    """Display common permission presets."""
    print(f"\n{'Octal':<8} {'Symbolic':<14} {'Use case'}")
    print("-" * 48)
    for oct_val, desc in PRESETS:
        sym = octal_to_symbolic(oct_val)
        print(f"  {oct_val:<6} {sym:<12}  {desc}")
    print()


def process_input(value: str, explain_mode: bool = False):
    """Process a single permission value."""
    if is_octal(value):
        octal = int(value)
        symbolic = octal_to_symbolic(octal)
        if explain_mode:
            explain(octal, symbolic)
        else:
            print(f"{octal} -> {symbolic}")
    elif is_symbolic(value):
        octal = symbolic_to_octal(value)
        if explain_mode:
            explain(octal, value)
        else:
            print(f"{value} -> {octal}")
    else:
        print(f"Error: '{value}' is not a valid octal (000-777) or symbolic (rwxrwxrwx) permission", file=sys.stderr)
        return 1
    return 0


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print("chmod-calc: Convert between chmod octal and symbolic permissions.\n")
        print("Usage:")
        print("  chmod-calc <octal|symbolic>       Convert a permission")
        print("  chmod-calc <value> --explain       Show detailed breakdown")
        print("  chmod-calc <v1> <v2> ...           Batch convert")
        print("  chmod-calc --presets               Show common presets\n")
        print("Examples:")
        print("  chmod-calc 755                    -> rwxr-xr-x")
        print("  chmod-calc rwxr-xr-x             -> 755")
        print("  chmod-calc 755 --explain          -> detailed breakdown")
        return 0

    if args[0] == "--presets":
        show_presets()
        return 0

    explain_mode = "--explain" in args
    values = [a for a in args if a != "--explain"]

    if not values:
        print("Error: No permission values provided", file=sys.stderr)
        return 1

    exit_code = 0
    for value in values:
        rc = process_input(value, explain_mode)
        if rc:
            exit_code = rc

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
