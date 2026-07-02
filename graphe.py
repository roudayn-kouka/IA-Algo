import matplotlib.pyplot as plt
import numpy as np

# ====================================================================
# 1. DONNÉES DE PERFORMANCE (Issues de votre analyse)
# ====================================================================

# Les données sont structurées comme suit:
# (Scénario: (BFS_Noeuds, DFS_Noeuds, Astar_Noeuds), (BFS_Temps, DFS_Temps, Astar_Temps))
data = {
    "Easy (1 coup)": {
        "noeuds": [8, 4, 4],
        "temps": [1.74e-05, 8.11e-06, 1.53e-05]
    },
    "Medium (2 coups)": {
        "noeuds": [14, 5, 5],
        "temps": [1.67e-05, 4.77e-06, 1.62e-05]
    }
    # Note: Le cas 'Hard' n'est pas inclus car il n'y a pas de solution trouvée
    # et les métriques de nœuds/temps ne sont pas significatives pour la comparaison.
}

scenarios = list(data.keys())
algos = ['BFS', 'DFS', 'A*']

# Extraire les données pour les tracés
noeuds_bfs = [data[s]['noeuds'][0] for s in scenarios]
noeuds_dfs = [data[s]['noeuds'][1] for s in scenarios]
noeuds_astar = [data[s]['noeuds'][2] for s in scenarios]

temps_bfs = [data[s]['temps'][0] for s in scenarios]
temps_dfs = [data[s]['temps'][1] for s in scenarios]
temps_astar = [data[s]['temps'][2] for s in scenarios]

# ====================================================================
# 2. TRACAGE DES COURBES
# ====================================================================

# Définition des positions pour les barres (pour un graphique groupé)
x = np.arange(len(scenarios))
width = 0.25 # Largeur des barres

plt.style.use('seaborn-v0_8-whitegrid')

## 2.1. Graphique: Comparaison du Nombre de Nœuds Générés

fig, ax = plt.subplots(figsize=(10, 6))

# Tracé des barres pour chaque algorithme
rects1 = ax.bar(x - width, noeuds_bfs, width, label='BFS', color='#1f77b4')
rects2 = ax.bar(x, noeuds_dfs, width, label='DFS', color='#ff7f0e')
rects3 = ax.bar(x + width, noeuds_astar, width, label='A* (Manhattan)', color='#2ca02c')

# Personnalisation
ax.set_title('Comparaison du Nombre de Nœuds Générés', fontsize=16)
ax.set_ylabel('Nombre de Nœuds', fontsize=12)
ax.set_xlabel('Scénario', fontsize=12)
ax.set_xticks(x)
ax.set_xticklabels(scenarios)
ax.legend(title="Algorithme")

# Ajout des valeurs sur les barres
def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{int(height)}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom')

autolabel(rects1)
autolabel(rects2)
autolabel(rects3)

fig.tight_layout()
plt.show()


## 2.2. Graphique: Comparaison du Temps d'Exécution

fig2, ax2 = plt.subplots(figsize=(10, 6))

# Tracé des barres pour chaque algorithme
rects1_t = ax2.bar(x - width, temps_bfs, width, label='BFS', color='#1f77b4')
rects2_t = ax2.bar(x, temps_dfs, width, label='DFS', color='#ff7f0e')
rects3_t = ax2.bar(x + width, temps_astar, width, label='A* (Manhattan)', color='#2ca02c')

# Personnalisation
ax2.set_title('Comparaison du Temps d\'Exécution', fontsize=16)
ax2.set_ylabel('Temps d\'Exécution (secondes)', fontsize=12)
ax2.set_xlabel('Scénario', fontsize=12)
ax2.set_xticks(x)
ax2.set_xticklabels(scenarios)
ax2.legend(title="Algorithme")

# Ajout des valeurs sur les barres (format scientifique)
def autolabel_time(rects):
    for rect in rects:
        height = rect.get_height()
        ax2.annotate(f'{height:.2e}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom')

autolabel_time(rects1_t)
autolabel_time(rects2_t)
autolabel_time(rects3_t)


fig2.tight_layout()
plt.show()

# ====================================================================
# 3. CONCLUSION VISUELLE
# ====================================================================
print("\nLes deux graphiques affichent visuellement les résultats de votre analyse.")
print("1. Le graphique des Nœuds Générés illustre clairement que A* et DFS sont plus 'intelligents' ou chanceux que BFS sur ces problèmes courts.")
print("2. Le graphique du Temps d'Exécution montre que DFS est le plus rapide, car il a la surcharge de calcul la plus faible.")