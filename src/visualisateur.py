from openpyxl import load_workbook
from openpyxl import Workbook
from openpyxl.styles import PatternFill

from datas import Game

def excel_creation(game: Game):
    weight_board=game.weight_board()
    weight_liste=game.weight_list()
    longueur= len(weight_liste.keys)
    vert=rgb(0,255,0)
    rouge=rgb(255,0,0)
    # Créer un nouveau classeur Excel
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Carte des poids"

    # Remplir le tableau et appliquer les couleurs
    for row_idx, row in enumerate(data, start=1):
        for col_idx, value in enumerate(row, start=1):
            cell = sheet.cell(row=row_idx, column=col_idx, value=value)
            cell.fill = PatternFill(start_color=rgb(0+255/(longueur-value),255-255/(longueur-value),0), end_color=rgb(0+255/(longueur-value),255-255/(longueur-value),0), fill_type="solid")

    # Sauvegarder le fichier Excel
    workbook.save("map.xlsx")
