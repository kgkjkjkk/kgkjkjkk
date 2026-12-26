"""RV32I load-use teaching model. Run with Python 3.8+; no packages required.

Scope: a valid LW in EX followed by ADD or ADDI in ID. Load data becomes
available after MEM, with forwarding to EX. This is not an RTL simulator.
"""

from itertools import product


def must_stall(load_rd, instruction):
    """Decode source operands only for the two consumer encodings supported."""
    opcode = instruction & 0x7F
    funct3 = (instruction >> 12) & 7
    if funct3 or opcode not in (0x33, 0x13):
        raise ValueError("expected ADD or ADDI")
    if opcode == 0x33 and instruction >> 25:
        raise ValueError("expected ADD, not another register operation")

    rs1 = (instruction >> 15) & 31
    rs2 = (instruction >> 20) & 31
    return load_rd != 0 and (
        load_rd == rs1 or (opcode == 0x33 and load_rd == rs2)
    )


def cases():
    # Build the oracle from assembly operands, independently of bit decoding.
    # All consumers write x6. The second ADDI group varies immediate bits.
    for rd, a, b in product(range(32), repeat=3):
        fields = (b << 20) | (a << 15) | (6 << 7)
        yield rd, fields | 0x33, rd in {a, b} - {0}
        yield rd, fields | 0x13, rd in {a} - {0}


def main():
    # Fixed encodings also catch matching errors in the generator and decoder.
    examples = [
        (5, 0x00228333, True,  "add  x6, x5, x2"),
        (5, 0x00510333, True,  "add  x6, x2, x5"),
        (5, 0x00510313, False, "addi x6, x2, 5"),
        (0, 0x00200333, False, "add  x6, x0, x2"),
    ]
    for rd, word, expected, asm in examples:
        actual = must_stall(rd, word)
        if actual != expected:
            raise AssertionError((rd, asm, expected, actual))
        print(f"lw x{rd}, 0(x1) -> {asm:17} {'STALL' if actual else 'RUN'}")

    total = stalls = 0
    for rd, word, expected in cases():
        actual = must_stall(rd, word)
        if actual != expected:
            raise AssertionError(f"rd={rd}, word={word:#010x}, expected={expected}")
        total += 1
        stalls += actual
    if (total, stalls) != (65536, 31 * (63 + 32)):
        raise AssertionError((total, stalls))
    print(f"PASS: {total:,} generated cases | {stalls:,} stalls | {total-stalls:,} runs")


if __name__ == "__main__":
    main()
