import os


def make_output_file(file: str, result: list[list[int]]):
    """
    Create the output file from a filename and a list of actions per baloon
    """
    folder = "/".join(file.split("/")[:-1])
    if len(folder):
        os.makedirs("/".join(file.split("/")[:-1]), exist_ok=True)

    with open(file, "w+") as f:
        text = ""
        for i in range(len(result[0])):
            text += " ".join([str(l[i]) for l in result])
            if i != len(result[0]) - 1:
                text += "\n"
        f.write(text)
