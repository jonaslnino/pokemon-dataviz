# Pokémon Data Viz

> An old project I dug out of my archive and uploaded as-is (lightly cleaned). Back around 2020 I ran a live-streaming series called **"Jugando con Datos,"** where I explored datasets in Python on the fly — this was the Pokémon episode.

Exploratory data analysis and visualization of the Gen-1 Pokémon dataset. It's a for-fun project, but it shows the basics: `pandas` for wrangling, `seaborn`/`matplotlib` for charts, custom color palettes, and a few reusable plotting helpers. The analysis and commentary inside the notebooks are in Spanish, from the streams.

## A couple of the charts

Base stats by primary type — where each type sits on offense vs. defense:

![Stats by type](images/stats-by-type.png)

Distribution of stats across types (swarm plot):

![Stats by type — swarm](images/stats-by-type-swarm.png)

Legendary vs. non-legendary comparison:

![Legendary vs non-legendary](images/legendary.png)

## What's inside

| File | What it is |
|---|---|
| `pokemon-analysis.ipynb` | The main notebook — cleaning, color mapping, exploration, and the starter/legendary breakdowns (well narrated). |
| `live-stream-ep2.ipynb` | The raw notebook from the live stream itself — mostly code, kept for authenticity. |
| `colores.py` | Color palette per Pokémon type. |
| `graficas.py`, `starters.py`, `textos.py` | Reusable plotting and helper functions (bar charts, radar/spider plots, swarm plots). |
| `pokemon.csv`, `jcd_pokemon_gen1.csv` | The dataset (full + Gen-1 subset). |
| `dataset.txt` | Data dictionary. |

## Run it

```bash
pip install pandas numpy matplotlib seaborn
jupyter notebook pokemon-analysis.ipynb
```

## Data

Pokémon dataset from [Kaggle](https://www.kaggle.com/abcsds/pokemon) (credit: Alberto Barradas). Used here for non-commercial, educational purposes.

---

<sub>Part of my "Jugando con Datos" live-stream series (~2020). Archived and lightly cleaned up. — Jonas López</sub>
