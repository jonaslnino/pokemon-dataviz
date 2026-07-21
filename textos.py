#Contiene los códigos para los textos
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects
import seaborn as sns

import colores as colores

def TextoPokemon(texto, fontsize = 30, indent = 0):

    linewidth = fontsize/5

    plt.figure(figsize=(1,1))
    text = plt.gca().text(indent, 0, texto, color = colores.Logo().get("Yellow"),
                  fontsize = fontsize)
    text.set_path_effects([path_effects.Stroke(linewidth=linewidth, foreground= colores.Logo().get("Light Blue")),
                       path_effects.Normal()])
    plt.axis("off")

    sns.despine(left=True, bottom=True)

    plt.show()
