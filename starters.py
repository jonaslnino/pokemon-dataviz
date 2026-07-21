#Contiene los colores de los pokemon según su tipo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects
import seaborn as sns
import re
import matplotlib.patches as mpatches
from math import pi

import colores as colores


def Starters(df):
    starters = df[:9].reset_index(drop = True)
    starters["Stage"] = ["1st","2nd","3rd"]*3
    starters["Family"] = ["Bulbasaur","Bulbasaur","Bulbasaur", "Charmander", "Charmander", "Charmander", "Squirtle", "Squirtle", "Squirtle"]
    return starters


def StatsPorInicial(df):
    fig, axes = plt.subplots(nrows = 2, ncols= 3, figsize = (15,5), sharex=True, sharey=True )

    fig.suptitle("Pokemones iniciales por evolución")

    sns.barplot(data = df, x ="Stage", y = "HP", hue = "Type 1", palette = colores.Tipos(), ax = axes[0,0])
    sns.barplot(data = df, x ="Stage", y = "Attack", hue = "Type 1", palette = colores.Tipos(), ax = axes[0,1])
    sns.barplot(data = df, x ="Stage", y = "Defense", hue = "Type 1", palette = colores.Tipos(), ax = axes[0,2])
    sns.barplot(data = df, x ="Stage", y = "Sp. Atk", hue = "Type 1", palette = colores.Tipos(), ax = axes[1,0])
    sns.barplot(data = df, x ="Stage", y = "Sp. Def", hue = "Type 1", palette = colores.Tipos(), ax = axes[1,1])
    sns.barplot(data = df, x ="Stage", y = "Speed", hue = "Type 1", palette = colores.Tipos(), ax = axes[1,2])

    for row in axes:
        for ax in row:
            ax.set_axisbelow(True)
            ax.grid(color = "gray", linestyle = "-.", axis = "y")
            ax.legend_.remove()
            ax.set_xlabel("")
            ax.set_ylim(0,100)

    axes[1,1].set_xlabel("Stage del pokemon")

    sns.despine(left = True, bottom = True)

    bulbasaur_patch = mpatches.Patch(color="#78C850", label='Bulbasaur')
    charmander_patch = mpatches.Patch(color="#F08030", label='Charmander')
    squirtle_patch = mpatches.Patch(color="#6890F0", label='Squirtle')

    plt.legend(handles=[bulbasaur_patch, charmander_patch, squirtle_patch], bbox_to_anchor = (1,1.25), loc = 2)

    plt.show()

def StatsTotales(df):
    sns.barplot(data = df, x ="Stage", y = "Total", hue = "Type 1", palette = colores.Tipos())

    plt.title("Stats totales de pokemones iniciales")
    plt.xlabel("Stage por pokemon inicial")
    plt.ylim(0,551)
    plt.yticks(np.arange(0,551,50))


    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")

    plt.gca().legend_.remove()


    bulbasaur_patch = mpatches.Patch(color="#78C850", label='Bulbasaur')
    charmander_patch = mpatches.Patch(color="#F08030", label='Charmander')
    squirtle_patch = mpatches.Patch(color="#6890F0", label='Squirtle')

    plt.legend(handles=[bulbasaur_patch, charmander_patch, squirtle_patch], bbox_to_anchor = (1,0.75), loc = 2, frameon = False)

    plt.show()

def StatsSwarm(df):
    sns.swarmplot(data = df[df["Stage"]=="3rd"], x = "Stat", y = "Value", hue = "Type 1",palette= colores.Tipos(), size= 15, alpha = 1)
    sns.swarmplot(data = df[df["Stage"]=="2nd"], x = "Stat", y = "Value", hue = "Type 1",palette= colores.Tipos(), size= 10,alpha = 1)
    sns.swarmplot(data = df[df["Stage"]=="1st"], x = "Stat", y = "Value", hue = "Type 1",palette= colores.Tipos(), size= 5, alpha = 1)


    plt.title("Stats de los pokemon iniciales")
    plt.xlabel("")
    plt.ylabel("Valor")

    plt.gca().legend_.remove()

    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")


    bulbasaur_patch = mpatches.Patch(color="#78C850", label='Bulbasaur')
    charmander_patch = mpatches.Patch(color="#F08030", label='Charmander')
    squirtle_patch = mpatches.Patch(color="#6890F0", label='Squirtle')

    plt.legend(handles=[bulbasaur_patch, charmander_patch, squirtle_patch], bbox_to_anchor = (1,0.75), loc = 2, frameon = False)

    plt.show()

def RadarPokemon(df,pokename, normalizar = False):


    df = df.drop(["#", "Type 2","Total", "Legendary"], axis = 1)
    pokename = pokename
    poketipo = df[df["Name"]== pokename]["Type 1"].values[0]

    # number of variable
    stats=list(df)[2:]
    N = len(stats)

    # We are going to plot the first line of the data frame.
    # But we need to repeat the first value to close the circular graph:
    values = df[df["Name"] == pokename].drop(['Name', "Type 1"], axis = 1).values.flatten().tolist()
    values += values[:1]
    values

    # What will be the angle of each axis in the plot? (we divide the plot / number of variable)
    angles = [n / float(N) * 2 * pi for n in range(N)]
    angles += angles[:1]

    # Initialise the spider plot
    ax = plt.subplot(111, polar=True)

    #Draw one axe per variable + add labels labels yet
    plt.xticks(angles[:-1], stats, color='black', size=8)

    # Draw ylabels
    ax.set_rlabel_position(0)

    if normalizar == True:
        plt.yticks(np.arange(0,160,20), np.arange(0,160,20), color="grey", size=7)
        plt.ylim(0,160)

    # Plot data
    ax.plot(angles, values, linewidth=1, linestyle='solid', color = colores.Tipos().get(poketipo))

    # Fill area
    ax.fill(angles, values, 'b', alpha=0.1, color = colores.Tipos().get(poketipo))

    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")
    plt.title("Stats de {}".format(pokename))

def RadarPokemones(df,pokenames,normalizar = False):

    df = df.drop(["#", "Type 2","Total", "Legendary"], axis = 1)
    pokenames = pokenames



    # number of variable
    stats=list(df)[2:]
    N = len(stats)


    for pokename in pokenames:
        poketipo = df[df["Name"]== pokename]["Type 1"].values[0]

        # We are going to plot the first line of the data frame.
        # But we need to repeat the first value to close the circular graph:
        values = df[df["Name"] == pokename].drop(['Name', "Type 1"], axis = 1).values.flatten().tolist()
        values += values[:1]
        values

        # What will be the angle of each axis in the plot? (we divide the plot / number of variable)
        angles = [n / float(N) * 2 * pi for n in range(N)]
        angles += angles[:1]

        # Initialise the spider plot
        ax = plt.subplot(111, polar=True)

        #Draw one axe per variable + add labels labels yet
        plt.xticks(angles[:-1], stats, color='black', size=8)

        # Draw ylabels
        ax.set_rlabel_position(0)

        if normalizar == True:
            plt.yticks(np.arange(0,160,20), np.arange(0,160,20), color="grey", size=7)
            plt.ylim(0,160)

        # Plot data
        ax.plot(angles, values, linewidth=1, linestyle='solid', color = colores.Tipos().get(poketipo), label = pokename)

        # Fill area
        ax.fill(angles, values, 'b', alpha=0.1, color = colores.Tipos().get(poketipo))

    plt.title("Stats de pokemones".format(pokename))
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")

    plt.legend(bbox_to_anchor=(1.2,1), loc = 2)
