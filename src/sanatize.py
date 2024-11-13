# Removing the comments in our input files


def sanatize_file(file: str) -> str:
    with open(file, "r") as f:
        lines = f.readlines()
        for i, line in enumerate(lines):
            lines[i] = sanatize_line(line)
    return "\n".join(lines)


def sanatize_line(line: str) -> str:
    return line.split("#")[0].strip()
