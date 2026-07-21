#Contiene los códigos para las gráficas
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects
import seaborn as sns
import re

import colores as colores


def PokemonesPorTipo(df, tipo={1,2}, palette = colores.Tipos()):


    if tipo == 1:
            string = "primario"
            yticks = np.arange(0,31,5)

    if tipo == 2:
            string = "secundario"
            yticks = np.arange(0,21,5)


    df = df["Type " + str(tipo)].value_counts().to_frame()

    plt.figure(figsize=(15,5))
    sns.barplot(x=df.index, y = df[df.columns[0]], palette=palette)

    plt.yticks(yticks, yticks)


    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")


    plt.ylabel("Pokemones")
    plt.title( "Pokemones por tipo {} de pokemon".format(string))

    plt.show()


def NumeroPorTipo(df):
    tipos = {"Con un tipo" : df["Type 2"].isnull().sum(),
    "Con dos tipos" : df["Type 2"].notnull().sum()}

    df = pd.DataFrame.from_dict(tipos, "index")
    df.reset_index(inplace=True)
    df.columns = ["tipos", "pokemones"]

    plt.bar(x=df.index, height = df["pokemones"], width = 0.5,
        color = colores.Logo().get("Yellow"))
    plt.xticks(df.index, df["tipos"])

    for i, v in enumerate(df["pokemones"]):
        text = plt.gca().text(i-0.05, v-10, df["pokemones"][i], color = colores.Logo().get("Light Blue"),
                      fontsize = 20)

    text = plt.gca().text(1.5, 30, "Existen más pokemones \n con un solo tipo", color = colores.Logo().get("Yellow"),
                      fontsize = 30)
    text.set_path_effects([path_effects.Stroke(linewidth=5, foreground= colores.Logo().get("Light Blue")),
                           path_effects.Normal()])

    plt.title("Pokemones por número de tipos")

    plt.show()

def StatsGeneral(df, fliers = True):

    plt.figure(figsize=(10,5))
    sns.boxplot(data=df.drop(labels = ["#", "Total", "Legendary"], axis = 1),
                palette= colores.Stats(),
               linewidth = 1.5, showfliers= fliers)

    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")


    plt.ylabel("Valor")
    plt.title("Estadísticas promedio")

    plt.show()



def StatPorTipo(stat, df, palette = colores.Tipos(), tipo = {1,2}):

    if tipo == 1:
            string = "primario"


    if tipo == 2:
            string = "secundario"




    df = df[[stat,"Name", "Type 1", "Type 2", "Legendary"]].pivot_table(values = stat ,index = ["Name", "Legendary"], columns = ["Type " + str(tipo)])

    plt.figure(figsize = (18,6))

    sns.violinplot(data = df, palette = palette,
                  cut = 1, bw = 0.3 , inner = None, width = 1)

    sns.swarmplot(data = df, color = "black", size = 4.5 )


    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")


    plt.ylabel(stat)
    plt.xlabel("")
    plt.title( stat + " por tipo {} de pokemon".format(string))

    plt.show()


def StatsPorTipoLeg(stat, df, palette = colores.Tipos(), tipo = {1,2}):


    if tipo == 1:
            string = "primario"


    if tipo == 2:
            string = "secundario"

    plt.figure(figsize = (18,6))

    sns.violinplot(data = df, x = "Type " + str(tipo), y = stat, palette = palette,
                  cut = 1, bw = 0.3 , inner = None, width = 1)

    ax = sns.swarmplot(data = df, x = "Type " + str(tipo), y = stat, hue = "Legendary", size = 4.5 ,
                  palette=["black", "white"], edgecolor= "black",linewidth = 0.1)


    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")


    plt.ylabel(stat)
    plt.xlabel("")
    plt.title(stat + " por tipo {} de pokemon".format(string))
    plt.legend()

    plt.show()

def SwarmPokemones(df, palette = colores.Tipos(), tipo ={1,2}):

    if tipo == 1:
            string = "primario"


    if tipo == 2:
            string = "secundario"


    plt.figure(figsize=(15,5))

    sns.swarmplot(data = df, x="Stat", y = "value", hue = "Type " + str(tipo), palette = palette,
                  dodge = False, size=6.5)

    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")

    plt.legend(bbox_to_anchor=(1,0.5), loc = 6, borderpad = 1, frameon = False)

    plt.title("Stats de todos los pokemon por tipo {}".format(string))
    plt.xlabel("")
    plt.ylabel("Valor")

    plt.show()


def StripPokemon(df, palette = colores.Tipos(), tipo ={1,2}):

    if tipo == 1:
            string = "primario"


    if tipo == 2:
            string = "secundario"


    plt.figure(figsize=(15,5))

    sns.stripplot(data = df, x="Stat", y = "value", hue = "Type " + str(tipo), palette = palette,
                  dodge = True, size=6.5)

    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "y")

    plt.legend(bbox_to_anchor=(1,0.5), loc = 6, borderpad = 1, frameon = False)

    plt.title("Stats de todos los pokemon por tipo {}".format(string))
    plt.xlabel("")
    plt.ylabel("Valor")

    plt.show()

def ScatterPokemones(df,  stat1 , stat2, tipos, tipo ={1,2}, palette = colores.Tipos(), tags = False):
    df = df[df["Type " + str(tipo)].isin(tipos)].reset_index(drop = True)

    plt.figure(figsize=(20,20))

    for atributo in tipos:

        #df = df[df["Type " + str(tipo)] == atributo].reset_index(drop = True)
        sns.regplot(data = df[df["Type " + str(tipo)] == atributo], x = stat1, y =stat2,
                    fit_reg=False,
                   color = palette.get(atributo), label = atributo)
        if tags:
            for i, txt in enumerate(df["Name"]):
                plt.annotate( txt , (df[stat1][i] + 1,df[stat2][i]-0.5), fontsize = 10)

    sns.despine(left = True, bottom = True)
    plt.gca().set_axisbelow(True)
    plt.grid(color = "gray", linestyle = "-.", axis = "both", linewidth = 0.3)

    plt.xlim(0,260)
    plt.ylim(0,140)

    plt.xticks(np.arange(0,260,20), np.arange(0,260,20))
    plt.yticks(np.arange(0,140,20), np.arange(0,140,20))


    plt.legend(bbox_to_anchor=(1,0.5), loc = 6, borderpad = 1, frameon = False)




    plt.show()
