#!/usr/bin/env python3
"""
VillagerScript Interpreter

VillagerScript is a Brainfuck-inspired esoteric programming language based on
Minecraft villager noises.

Commands:
    hmm       Increment current cell
    hrrm      Decrement current cell
    huh       Move pointer right
    hrr       Move pointer left
    hmmmm     Output current cell
    eh?       Input character/value
    hrrmm     Jump forward if current cell is 0
    mmrrh     Jump backward if current cell is non-zero

Professions:
    farmer    Normal mode: increments/decrements by 1
    cleric    Blessed mode: increments/decrements by 10
    librarian ASCII output mode
"""

import sys


VALID_TOKENS = {
    "hmm",
    "hrrm",
    "huh",
    "hrr",
    "hmmmm",
    "eh?",
    "hrrmm",
    "mmrrh",
    "farmer",
    "cleric",
    "librarian",
}


def tokenize(source_code: str) -> list[str]:
    """
    Convert source code into VillagerScript tokens.

    This tokenizer ignores whitespace and invalid words.
    Example:
        "hmm hello huh" becomes ["hmm", "huh"]
    """
    raw_parts = source_code.split()
    tokens = []

    for part in raw_parts:
        cleaned = part.strip()

        if cleaned in VALID_TOKENS:
            tokens.append(cleaned)

    return tokens


def build_loop_map(tokens: list[str]) -> dict[int, int]:
    """
    Match hrrmm and mmrrh loop commands.

    hrrmm = loop start
    mmrrh = loop end

    Returns a dictionary mapping:
        start_index -> end_index
        end_index -> start_index
    """
    stack = []
    loop_map = {}

    for index, token in enumerate(tokens):
        if token == "hrrmm":
            stack.append(index)

        elif token == "mmrrh":
            if not stack:
                raise SyntaxError(f"Unmatched loop end 'mmrrh' at token {index}")

            start_index = stack.pop()
            loop_map[start_index] = index
            loop_map[index] = start_index

    if stack:
        raise SyntaxError(f"Unmatched loop start 'hrrmm' at token {stack[-1]}")

    return loop_map


def run_villagerscript(
    source_code: str,
    input_buffer: str = "",
    output_mode: str = "integer",
    tape_size: int = 30000,
) -> str:
    """
    Run a VillagerScript program.

    Args:
        source_code:
            The VillagerScript source code.
        input_buffer:
            Optional input for eh?.
        output_mode:
            "integer" outputs raw integer values.
            "ascii" outputs ASCII characters.
        tape_size:
            Number of cells in the memory tape.

    Returns:
        Program output as a string.
    """
    tokens = tokenize(source_code)
    loop_map = build_loop_map(tokens)

    tape = [0] * tape_size
    pointer = 0
    instruction_pointer = 0

    profession = "farmer"
    step = 1

    input_index = 0
    output = []

    while instruction_pointer < len(tokens):
        token = tokens[instruction_pointer]

        # Profession switches
        if token == "farmer":
            profession = "farmer"
            step = 1
            output_mode = "integer"

        elif token == "cleric":
            profession = "cleric"
            step = 10
            output_mode = "integer"

        elif token == "librarian":
            profession = "librarian"
            output_mode = "ascii"
            # Librarian changes output style, but keeps current arithmetic power.

        # Core commands
        elif token == "hmm":
            tape[pointer] += step

        elif token == "hrrm":
            tape[pointer] -= step

        elif token == "huh":
            pointer += 1
            if pointer >= tape_size:
                raise IndexError("Pointer moved beyond the right side of the tape")

        elif token == "hrr":
            pointer -= 1
            if pointer < 0:
                raise IndexError("Pointer moved beyond the left side of the tape")

        elif token == "hmmmm":
            value = tape[pointer]

            if output_mode == "ascii":
                output.append(chr(value % 256))
            else:
                output.append(str(value))

        elif token == "eh?":
            if input_index < len(input_buffer):
                tape[pointer] = ord(input_buffer[input_index])
                input_index += 1
            else:
                tape[pointer] = 0

        elif token == "hrrmm":
            if tape[pointer] == 0:
                instruction_pointer = loop_map[instruction_pointer]

        elif token == "mmrrh":
            if tape[pointer] != 0:
                instruction_pointer = loop_map[instruction_pointer]

        instruction_pointer += 1

    return "".join(output)


def main() -> None:
    """
    Command-line interface.

    Usage:
        python villagerscript.py program.villager
    """
    if len(sys.argv) < 2:
        print("Usage: python villagerscript.py <program.villager>")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        with open(filename, "r", encoding="utf-8") as file:
            source_code = file.read()

        result = run_villagerscript(source_code)
        print(result)

    except FileNotFoundError:
        print(f"Error: File not found: {filename}")
        sys.exit(1)

    except Exception as error:
        print(f"VillagerScript Error: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()