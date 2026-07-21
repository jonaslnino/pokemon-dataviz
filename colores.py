#Contiene los colores de los pokemon según su tipo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns



def Tipos():
    tipos = {
    "Bug" : "#A8B820",
    "Dark" : "#705848",
    "Dragon" : "#7038F8",
    "Electric" : "#F8D030",
    "Fairy" : "#EE99AC",
    "Fighting" : "#C03028",
    "Fire" : "#F08030",
    "Flying" : "#A890F0",
    "Ghost" : "#705898",
    "Grass" : "#78C850",
    "Ground" : "#E0C068",
    "Ice" : "#98D8D8",
    "Normal" : "#A8A878",
    "Poison" : "#A040A0",
    "Psychic" : "#F85888",
    "Rock" : "#B8A038",
    "Steel" : "#B8B8D0",
    "Water" : "#6890F0",
    }

    return tipos

def Logo():
    logo = {
    "Dark Blue" : "#3c5aa6",
    "Yellow Shadow" : "#c7a008",
    "Light Blue" : "#2a75bb",
    "Yellow" : "#ffcb05",
    }

    return logo

def Stats():
    stats = {
    "HP" : "#66c2a5",
    "Attack" : "#fc8d62",
    "Defense" : "#8da0cb",
    "Sp. Atk" : "#e78ac3",
    "Sp. Def" : "#a6d854",
    "Speed" : "#ffd92f"
    }

    return stats

def MostrarColores(paleta):
    sns.palplot(list(paleta.values()))
    plt.xticks(np.arange(0,len(paleta)),list(paleta.keys()))
    plt.show()
