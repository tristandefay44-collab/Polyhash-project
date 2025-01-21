#Le but de ce fichier est de créer une sortie visuelle pour mieux comprendre le problème global et de comprendre
#le comportement de nos stratégies via la création d'un excel avec les poids et d'une fenetre tour par tour via tkinter

from openpyxl import load_workbook
from openpyxl import Workbook
from openpyxl.styles import PatternFill
from src.datas.game import Game
import tkinter as tk

#cette fonction sert à transformer le rgb en hexadecimal car la fonction PatternFill ne peut pas prendre du rgb en argument
def rgb_to_hex(rgb):
    return "{:02X}{:02X}{:02X}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))

#cette fonction sert à faire un dégradé de couleur du vert vers le rouge en fonction du nombre de poids différent
def generate_color_gradient(n):
    start_color = (0, 255, 0)  # Vert
    end_color = (255, 0, 0)  # Rouge
    gradient = []

    for i in range(n):
        r = start_color[0] + (end_color[0] - start_color[0]) * i / (n - 1)
        g = start_color[1] + (end_color[1] - start_color[1]) * i / (n - 1)
        b = start_color[2] + (end_color[2] - start_color[2]) * i / (n - 1)
        gradient.append(rgb_to_hex((r, g, b)))

    return gradient


def excel_creation(game, nom):
    excel_creation_and_weight(game, nom)
    print("Excel créé")

#cette fonction va créer un excel avec les données du jeu mis en argument
def excel_creation_and_weight(game: Game, nom):
    weight_board = game.weight_board()
    weight_liste = game.weight_list()
    longueur = len(weight_liste.keys())
    color_gradient = generate_color_gradient(longueur)
    workbook = Workbook() #Nous utilisons openpyxl afin de créer des fichiers excel facilement
    sheet = workbook.active
    sheet.title = "Carte des poids"
    for row_idx, row in enumerate(weight_board, start=1): #Nous utilisons deux boucles afin de regarder chaque case de la carte
        for col_idx, value in enumerate(row, start=1):
            cell = sheet.cell(row=row_idx, column=col_idx, value=" ")
            if value != 0:
                cell.fill = PatternFill(
                    start_color=color_gradient[value - 1],
                    end_color=color_gradient[value - 1],
                    fill_type="solid",
                )
            else: #Si la case n'a pas de poids (0) on met la couleur à gris
                cell.fill = PatternFill(
                    start_color="D3D3D3", end_color="D3D3D3", fill_type="solid"
                )
    target_creation(game, sheet)
    start_creation(game, sheet)
    workbook.save("outputs/map" + nom + ".xlsx")

#Cette fonction sert à montrer où se situe les cibles sur la cartes via la mise du texte T aux bons endroits
def target_creation(game, sheet):
    for i in game.board.targets:
        cell = sheet.cell(row=(i[0] + 1), column=(i[1] + 1), value="T")
    return sheet

#Cette fonction sert à montrer où se situe le départ sur la cartes via la mise du texte S aux bon endroit et à une couleur différente
def start_creation(game, sheet):
    start_coos = game.board.start
    cell = sheet.cell(start_coos[0] + 1, start_coos[1] + 1, value="S")
    cell.fill = PatternFill(start_color="000000", end_color="000000", fill_type="solid")
    return sheet

#cette fonction sert à montrer en temps réel la localisation des ballons sur la carte
def visu_creation(game: Game):
    fenetre = tk.Tk()
    fenetre.title("Affichage carte")
    weight_board = game.weight_board()
    weight_liste = game.weight_coords()
    longueur = len(weight_liste.keys())
    color_gradient = generate_color_gradient(longueur)
    for row_idx in range(weight_board.height): #On parcours toute les cases 
        for col_idx in range(weight_board.width):
            value = weight_board[(row_idx, col_idx)]
            texte = ""
            alive_baloon = 0
            if (row_idx, col_idx) in game.board.targets: #on regarde si sur la case il y a une cible
                texte += "T"
            elif (row_idx, col_idx) == game.board.start:#on regarde si sur la case il y a le départ
                texte += "S"
            for baloon in game.baloons:
                if baloon.pos2d == (row_idx, col_idx):#on regarde si sur la case il y a un ballon
                    texte += "B"
                if baloon.alive:
                    alive_baloon += 1
                if baloon.target == (row_idx, col_idx): #on affiche si le ballon à atteint sa cible
                    texte += "N"
            if alive_baloon == 0: # si il n'y a plus de ballon "en vie" on arrète l'affichage
                fenetre.destroy()
            if value != 0: #on colorie les cases en fonction de leurs poids
                label = tk.Label(
                    fenetre,
                    text=texte,
                    bg="#" + str(color_gradient[value - 1]),
                    borderwidth=1,
                    relief="solid",
                    width=5,
                    height=2,
                )
                label.grid(row=row_idx + 1, column=col_idx + 1)
            else: # si il n'y a pas de poids on met en blanc
                label = tk.Label(
                    fenetre,
                    text=texte,
                    bg="white",
                    borderwidth=1,
                    relief="solid",
                    width=5,
                    height=2,
                )
                label.grid(row=row_idx + 1, column=col_idx + 1)

    def close(event=None): #si on appuis sur une touche, on ferme la fenetre et passe au tour d'après
        fenetre.destroy()

    fenetre.bind("<Key>", close)
    fenetre.mainloop()
    return fenetre
