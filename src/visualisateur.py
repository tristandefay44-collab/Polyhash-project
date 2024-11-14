from openpyxl import load_workbook
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from src.datas import Game

def rgb_to_hex(rgb):
    return '{:02X}{:02X}{:02X}'.format(int(rgb[0]), int(rgb[1]), int(rgb[2]))

def generate_color_gradient(n):
    start_color = (0, 255, 0)    # Vert
    end_color = (255, 0, 0)      # Rouge
    gradient = []

    for i in range(n):
        r = start_color[0] + (end_color[0] - start_color[0]) * i / (n - 1)
        g = start_color[1] + (end_color[1] - start_color[1]) * i / (n - 1)
        b = start_color[2] + (end_color[2] - start_color[2]) * i / (n - 1)
        gradient.append(rgb_to_hex((r, g, b)))

    return gradient

def excel_creation(game,nom):
    excel_creation_and_weight(game,nom)
    print("Excel créé")

def excel_creation_and_weight(game: Game,nom):
    weight_board=game.weight_board()
    weight_liste=game.weight_list()
    longueur= len(weight_liste.keys())
    color_gradient = generate_color_gradient(longueur)
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Carte des poids"
    for row_idx, row in enumerate(weight_board, start=1):
        for col_idx, value in enumerate(row, start=1):
            cell = sheet.cell(row=row_idx, column=col_idx, value=" ")
            if value!=0:
                cell.fill = PatternFill(start_color=color_gradient[value-1], end_color=color_gradient[value-1], fill_type="solid")
            else:
                cell.fill = PatternFill(start_color="D3D3D3", end_color="D3D3D3", fill_type="solid")
    target_creation(game,sheet)
    start_creation(game,sheet)
    workbook.save("outputs/map"+nom+".xlsx")

def target_creation(game,sheet):
    for i in game.board.targets:
        cell = sheet.cell(row=(i[0]+1), column=(i[1]+1),value="T")
    return sheet

def start_creation(game,sheet):
    start_coos=game.board.start
    cell = sheet.cell(start_coos[0]+1,start_coos[1]+1,value="S")
    cell.fill = PatternFill(start_color="000000", end_color="000000", fill_type="solid")
    return sheet