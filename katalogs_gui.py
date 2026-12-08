# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for i, ieraksts in enumerate(katalogs):
        teksts = (f"{i + 1} - {ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 - {ieraksts['statuss']} - {ieraksts['zanrs']}")
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = zanrs_var.get()
    try:
        v = int(ievade_vertejums.get())
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējums jābūt skaitlim!")
        return
    s = statuss_var.get()

    if not n or not t or v is None or not s or not z:
        messagebox.showerror("Kļūda", "Lūdzu, aizpildiet visus laukus!")
        return
    elif v < 0 or v > 10:
        messagebox.showerror("Kļūda", "Vērtējums jābūt no 0 līdz 10!")
        return
    else:
        messagebox.showinfo("Veiksmīgi", f"Ieraksts veiksmīgi pievienots: {n} ({t}) - {v}/10 - {s} - {z}")


    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("")
    zanrs_var.set("")
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("")
    atjaunot_sarakstu()

logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x500")
logs.config(bg="#ffcccc")
tk.Label(logs, text="Mans katalogs").grid(row=0, column=0, columnspan=2, pady=10)

saraksta_logs = tk.Listbox(logs, width=55, height=10)
saraksta_logs.grid(row=1, column=0, columnspan=2, padx=10, pady=10)


tk.Label(logs, text="Nosaukums:").grid(row=2, column=0, sticky="w", padx=10)
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.grid(row=2, column=1, padx=10, pady=5)
ievade_nosaukums.config(fg="black", bg="#D3D3D3", font=("Arial", 10))

tk.Label(logs, text="Tips (Filma/Spēle):").grid(row=3, column=0, sticky="w", padx=10)
tips_var = tk.StringVar()
ievade_tips = tk.OptionMenu(logs, tips_var, "Filma", "Spēle")
ievade_tips.grid(row=3, column=1, padx=10, pady=5)

tk.Label(logs, text="Žanrs:").grid(row=4, column=0, sticky="w", padx=10)
zanrs_var = tk.StringVar()
ievade_zanrs = tk.OptionMenu(logs, zanrs_var, "Alternatīvā vēsture", "Animācija", "Antoloģija", "Apokalipses", "Arkāde", "Arktikas", "Asa sižeta", "Asa sižeta lomu spēle", "Atmiņu", "Atrasto kadru", "Atvērtās pasaules", "Augstā fantāzija", "Automašīnu", "Avangarda", "Ballīšu", "Bāzes būvniecības", "Bēgšanas istaba", "Bērnu", "Biogrāfiskā", "Ceļa", "Cietā zinātniskā fantastika", "Cīņas", "Cīņas mākslu", "Citplanētiešu", "Dārgumu meklēšanas", "Deju", "Dēmonu", "Detektīva spēle", "Detektīvs", "Distopija", "Dokumentālā", "Drāma", "Dzīves simulācija", "Džungļu", "Ekonomikas", "Eksperimentālā", "Eņģeļu", "Eposs", "Fantāzija", "Fizikas", "Gacha", "Gājienu stratēģija", "Gājienu taktika", "Galda spēle", "Gangsteru", "Ģenētikas", "Ģimenes", "Hakeru", "Hronika", "Ilūziju", "Interaktīvā filma", "Īsfilma", "Izdzīvošanas", "Izdzīvošanas smilšu kaste", "Izdzīvošanas šausmas", "Izglītojošā", "Kaiju", "Kapsētu", "Kara", "Karaliskā kauja", "Kāršu spēle", "Katastrofu", "Kiberdrošības", "Kiberpanks", "Klikšķināšanas", "Klonēšanas", "Kolekcionējamo kāršu", "Komēdija", "Koncertfilma", "Kosmiskās šausmas", "Kosmosa izpētes", "Kosmosa opera", "Kosmosa simulācija", "Kriminālfilma", "Krustojuma", "Krustvārdu mīklas", "Kultu", "Kultūras", "Kung fu", "Labirintu", "Laika ceļojumu", "Lauku saimniecības simulācija", "Laupīšanas", "Lavīšanās", "Leģendu", "Lidošanas simulācija", "Lomu spēle", "Maģiskais reālisms", "Mākslas", "Mākslīgā intelekta", "Makšķerēšanas", "Medību", "Melna komēdija", "Melnbaltā", "Melodrāma", "Metroidvania", "Mēmā", "Mīklu", "Minimālisma", "Mistērija", "Mūzikas", "Mūzikas ritma", "Mūzikls", "Mūzikas videospēle", "Mūzikas videospēle ar stāstu", "Mūzikas videospēle bez stāsta", "Mūzikas videospēle ar ritmu", "Mūzikas videospēle ar dziesmām", "Mūzikas videospēle ar instrumentiem", "Mūzikas videospēle ar vokāliem", "Mūzikas videospēle ar vokāliem un instrumentiem", "Mūzikas videospēle ar vokāliem un ritmu")
ievade_zanrs.grid(row=4, column=1, padx=10, pady=5)

tk.Label(logs, text="Vērtējums (0-10):").grid(row=5, column=0, sticky="w", padx=10)
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.grid(row=5, column=1, padx=10, pady=5)
ievade_vertejums.config(fg="black", bg="#D3D3D3", font=("Arial", 10))

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").grid(row=6, column=0, sticky="w", padx=10)
statuss_var = tk.StringVar()     
ievade_statuss = tk.OptionMenu(logs, statuss_var, "Pabeigts", "Plānots")
ievade_statuss.grid(row=6, column=1, padx=10, pady=5)

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).grid(row=7, column=0, columnspan=2, pady=10)


atjaunot_sarakstu()
logs.mainloop()


#smeg


