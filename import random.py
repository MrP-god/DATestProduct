import random

# Creazione della tabella 2x3 con valori casuali tra 50 e 100 inclusi
righe = 2
colonne = 3
tabella = []

for r in range(righe):
    nuova_riga = []
    for c in range(colonne):
        # random.randint include entrambi gli estremi (50 e 100)
        valore_casuale = random.randint(50, 100)
        nuova_riga.append(valore_casuale)
    tabella.append(nuova_riga)

# Stampa in console degli elementi in formato tabellare
print("Tabella generata:")
for riga in tabella:
    for elemento in riga:
        # Usiamo l'argomento 'end' per separare gli elementi con uno spazio o tabulazione (\t)
        print(elemento, end="\t")
    # Va a capo alla fine di ogni riga
    print()
    