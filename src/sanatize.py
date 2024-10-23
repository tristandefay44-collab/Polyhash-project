def sanatize(file: str) -> str:
    with open(file, "r") as f:
        lines = f.readlines()
        for i, line in enumerate(lines):
            lines[i] = line.split(" #")[0]
    return "\n".join(lines)
