from openpyxl import load_workbook
from openpyxl import Workbook
from openpyxl.styles import PatternFill
import matplotlib

from datas import Game


def excel_creation(game):
    excel_creation_and_weight(game)
    target_creation(game)
    start_creation(game)

def excel_creation_and_weight(game: Game):
    weight_board=game.weight_board()
    weight_liste=game.weight_list()
    longueur= len(weight_liste.keys)

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Carte des poids"
    for row_idx, row in enumerate(weight_liste, start=1):
        for col_idx, value in enumerate(row, start=1):
            cell = sheet.cell(row=row_idx, column=col_idx, value="")
            cell.fill = PatternFill(start_color=matplotlib.colors.to_hex((0+255/(longueur-value),255-255/(longueur-value),0)), end_color=matplotlib.colors.to_hex((0+255/(longueur-value),255-255/(longueur-value),0)), fill_type="solid")
    workbook.save("map.xlsx")

def target_creation(game):
    sheet = load_workbook(map.xlsx)
    for i in game.targets():
        cell = sheet.cell(row=i[0], column=i[i],value="T")
    workbook.save("map.xlsx")

def start_creation(game):
    sheet=load_workbook(map.xlsx)
    start_coos=game.start
    cell = sheet.cell(start_coos[0],start_coos[1],value="S")
    workbook.save("map.xlsx")
    print("Excel succesfully created")
    return Workbook