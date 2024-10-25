def parse_output_file(file: str):
    """
    Parsing function to read informations from output file
    """
    with open(file, "r") as f:
        lines = f.readlines()
    actions = []
    for line in lines:
        actions.append(list(map(int, line.split(" "))))

    return actions
