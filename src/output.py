import os


def make_output_file(file: str, result: list[list[int]]):
    folder = "/".join(file.split("/")[:-1])
    if len(folder):
        os.makedirs("/".join(file.split("/")[:-1]), exist_ok=True)
    with open(file, "w+") as f:
        f.writelines("\n".join([" ".join(map(str, line)) for line in result]))
