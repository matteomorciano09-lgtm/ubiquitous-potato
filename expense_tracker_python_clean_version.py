# Expense Tracker - Versione pulita (CLI)

# Questo programma permette di:
# - aggiungere spese
# - visualizzarle
# - eliminarle

FILE_NAME = "spese.txt"


def aggiungi_spese():
    totale = 0
    numero = int(input("Quante spese vuoi aggiungere? "))

    for _ in range(numero):
        nome = input("Descrizione: ")
        importo = int(input("Importo: "))
        totale += importo

        with open(FILE_NAME, "a") as f:
            f.write(f"{nome}:{importo}\n")

    print(f"\nTotale inserito in questa sessione: {totale}€\n")


def mostra_spese():
    try:
        with open(FILE_NAME, "r") as f:
            righe = f.readlines()
    except FileNotFoundError:
        print("Nessuna spesa trovata.")
        return []

    if not righe:
        print("Nessuna spesa presente.")
        return []

    print("\n--- LISTA SPESE ---")
    for i, riga in enumerate(righe, 1):
        print(f"{i}. {riga.strip()}")

    return righe


def elimina_spesa(righe):
    scelta = input("Vuoi eliminare una spesa? (1 = sì): ")
    if scelta != "1":
        return

    try:
        indice = int(input("Numero della spesa da eliminare: "))
    except ValueError:
        print("Input non valido.")
        return

    nuove_righe = []

    for i, riga in enumerate(righe, 1):
        if i != indice:
            nuove_righe.append(riga)

    with open(FILE_NAME, "w") as f:
        f.writelines(nuove_righe)

    print("\nSpesa eliminata. Nuova lista:")

    with open(FILE_NAME, "r") as f:
        for i, riga in enumerate(f, 1):
            print(f"{i}. {riga.strip()}")


def main():
    aggiungi_spese()

    scelta = input("Vuoi vedere le spese? (1 = sì): ")

    if scelta == "1":
        righe = mostra_spese()
        if righe:
            elimina_spesa(righe)
    else:
        print("Grazie per aver usato il programma!")


if __name__ == "__main__":
    main()
