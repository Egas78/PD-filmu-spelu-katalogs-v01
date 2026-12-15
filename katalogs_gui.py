# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
from tkinter import *
from tkinter import messagebox


katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

def izmainit_krasu():
    jauna_krasa = krasa_var.get()
    logs.config(bg=jauna_krasa)

    if jauna_krasa == "#09003b":
        teksta_krasa = "white"
        aizkrasojums="#09003b"
    else:   
        teksta_krasa = "black"
        aizkrasojums="#ffcccc"

    for uzraksts in [virsrakts, nosaukums, tips, zanrs, vertejums, statuss]:
        uzraksts.config(bg=jauna_krasa, fg=teksta_krasa)

    # Mainām krāsu un iestatījumus VISIEM Radiobutton
    for poga in [ievade_tips, ievade_tips2, ievade_statuss, ievade_statuss2, krasa_entry, krasa_entry2]:
        poga.config(
            bg=jauna_krasa,
            fg=teksta_krasa,
            selectcolor=aizkrasojums,
            activebackground=jauna_krasa,
            activeforeground=teksta_krasa
        )


def atjaunot_sarakstu():
    saraksta_logs.delete(0, END)
    for i, ieraksts in enumerate(katalogs):
        teksts = (f"{i + 1} - {ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 - {ieraksts['statuss']} - {ieraksts['zanrs']}")
        saraksta_logs.insert(END, teksts)   

def filtret_sarakstu():
    izvele = filtrs_var.get()
    if izvele == "Rādīt visus":
        atjaunot_sarakstu()
        return

    atrastie = []
    for ieraksts in katalogs:
        if izvele == "Rādīt tikai 'Plānots'" and ieraksts["statuss"] == "Plānots":
            atrastie.append(ieraksts)
        elif izvele == "Rādīt tikai 'Pabeigts'" and ieraksts["statuss"] == "Pabeigts":
            atrastie.append(ieraksts)

    if len(atrastie) == 0:
        messagebox.showinfo("Nav rezultātu", "Nekas netika atrasts!")
        return

    saraksta_logs.delete(0, END)
    for i, ieraksts in enumerate(atrastie):
        teksts = f"{i + 1} - {ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10 - {ieraksts['statuss']} - {ieraksts['zanrs']}"
        saraksta_logs.insert(END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = tips_var.get()
    z = zanrs_var.get()
    s = statuss_var.get()

    try:
        v = int(ievade_vertejums.get())
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējums jābūt skaitlim!")
        return

    if not n or not t or not s or not z:
        messagebox.showerror("Kļūda", "Lūdzu, aizpildiet visus laukus!")
        return
    
    if v < 0 or v > 10:
        messagebox.showerror("Kļūda", "Vērtējums jābūt no 0 līdz 10!")
        return

    t = "Filma" if t == 1 else "Spēle"
    s = "Pabeigts" if s == 1 else "Plānots"

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    #Dzēš ievades laukus pēc pievienošanas
    ievade_nosaukums.delete(0, END)
    tips_var.set(0)
    zanrs_var.set("")
    ievade_vertejums.delete(0, END)
    statuss_var.set(0)


    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"Ieraksts veiksmīgi pievienots: {n} ({t}) - {v}/10 - {s} - {z}")


def dzest_izveleto():
    """Parāda, kā atrast iezīmēto rindu Listbox un pajautāt apstiprinājumu."""
    iezimetais = saraksta_logs.curselection()  # Atgriež piem. (0,) vai () ja nekas nav izvēlēts

    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
        return

    indekss = iezimetais[0]
    nosaukums = katalogs[indekss]["nosaukums"]

    # Jā / Nē apstiprinājuma logs (atgriež True vai False)
    if messagebox.askyesno("Apstiprinājums", f"Vai tiešām vēlies izdzēst '{nosaukums}'?"):
        katalogs.pop(indekss)
        atjaunot_sarakstu()


logs = Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x580")
logs.config(bg="#ffcccc")
#button/label/listbox/
virsrakts = Label(logs,
                  text="Mans katalogs",
                  fg="white",
                  font=("Arial", 16, "bold"))
virsrakts.grid(row=0, column=0, columnspan=2, pady=10)


saraksta_logs = Listbox(logs,
                        width=55,
                        height=10)
saraksta_logs.grid(row=1, column=0, columnspan=2, padx=10, pady=10)


nosaukums = Label(logs,
                 text="Nosaukums:",
                  fg="white",
                  font=("Arial", 16, "bold"))
nosaukums.grid(row=2, column=0, sticky="w", padx=10)


tips = Label(logs,
            text="Tips (Filma/Spēle):",
                  fg="white",
                  font=("Arial", 16, "bold"))
tips.grid(row=3, column=0, sticky="w", padx=10)


zanrs = Label(logs,
              text="Žanrs:",
              fg="white",
              font=("Arial", 16, "bold"))
zanrs.grid(row=4, column=0, sticky="w", padx=10)


vertejums = Label(logs,
                  text="Vērtējums (0-10):",
                  fg="white",
                  font=("Arial", 16, "bold")    )
vertejums.grid(row=5, column=0, sticky="w", padx=10)


statuss = Label(logs,
                text="Statuss:",
                fg="white",
                font=("Arial", 16, "bold"))
statuss.grid(row=6, column=0, sticky="w", padx=10)
#Pogas
dzest=Button(logs,
             text="Dzēst izvēlēto",
             command=dzest_izveleto)
dzest.grid(row=7, column=0)


krasa_var = StringVar(value="#09003b")
krasa_entry = Radiobutton(logs,
                          text="Tumšā",
                          variable=krasa_var,
                          value="#09003b",
                          command=izmainit_krasu)
krasa_entry.grid(row=9, column=0, padx=10, pady=5)
krasa_entry2 = Radiobutton(logs,
                           text="Gaišā", 
                           variable=krasa_var,
                           value="#ffcccc",
                           command=izmainit_krasu)
krasa_entry2.grid(row=9, column=1, padx=10, pady=5)



pievienot=Button(logs,
    text="Pievienot",
    command=pievienot_ierakstu)
pievienot.grid(row=7, column=0, columnspan=2, pady=10)

filtret_poga = Button(logs, text="Filtrēt", command=filtret_sarakstu, bg="#81b3ff")
filtret_poga.grid(row=8, column=1, padx=10, pady=10)

filtrs_var = StringVar()
filtrs_var.set("Rādīt visus")
filtrs = OptionMenu(logs, filtrs_var,
                    "Rādīt visus",
                    "Rādīt tikai 'Plānots'", 
                    "Rādīt tikai 'Pabeigts'")
filtrs.grid(row=8, column=0, padx=10, pady=10)


ievade_nosaukums = Entry(logs)
ievade_nosaukums.grid(row=2, column=1, padx=10, pady=5)
ievade_nosaukums.config(fg="black", bg="#D3D3D3", font=("Arial", 10))


tips_var = IntVar()
ievade_tips = Radiobutton(logs,
                          text="Filma",
                          variable=tips_var,
                          value=1,
                          selectcolor="#09003b",
                          fg="white")
ievade_tips.grid(row=3, column=1, padx=10, pady=5)

ievade_tips2 = Radiobutton(logs,
                           text="Spēle",
                           variable=tips_var,
                           value=2,
                           selectcolor="#09003b",
                           fg="white")
ievade_tips2.grid(row=3, column=2, padx=10, pady=5)


zanrs_var = StringVar()
ievade_zanrs = OptionMenu(logs,
                          zanrs_var,
                          "Alternatīvā vēsture", "Animācija", "Antoloģija", "Apokalipses", "Arkāde", "Arktikas", "Asa sižeta", "Asa sižeta lomu spēle", "Atmiņu", "Atrasto kadru", "Atvērtās pasaules", "Augstā fantāzija", "Automašīnu", "Avangarda", "Ballīšu", "Bāzes būvniecības", "Bēgšanas istaba", "Bērnu", "Biogrāfiskā", "Ceļa", "Cietā zinātniskā fantastika", "Cīņas", "Cīņas mākslu", "Citplanētiešu", "Dārgumu meklēšanas", "Deju", "Dēmonu", "Detektīva spēle", "Detektīvs", "Distopija", "Dokumentālā", "Drāma", "Dzīves simulācija", "Džungļu", "Ekonomikas", "Eksperimentālā", "Eņģeļu", "Eposs", "Fantāzija", "Fizikas", "Gacha", "Gājienu stratēģija", "Gājienu taktika", "Galda spēle", "Gangsteru", "Ģenētikas", "Ģimenes", "Hakeru", "Hronika", "Ilūziju", "Interaktīvā filma", "Īsfilma", "Izdzīvošanas", "Izdzīvošanas smilšu kaste", "Izdzīvošanas šausmas", "Izglītojošā", "Kaiju", "Kapsētu", "Kara", "Karaliskā kauja", "Kāršu spēle", "Katastrofu", "Kiberdrošības", "Kiberpanks", "Klikšķināšanas", "Klonēšanas", "Kolekcionējamo kāršu", "Komēdija", "Koncertfilma", "Kosmiskās šausmas", "Kosmosa izpētes", "Kosmosa opera", "Kosmosa simulācija", "Kriminālfilma", "Krustojuma", "Krustvārdu mīklas", "Kultu", "Kultūras", "Kung fu", "Labirintu", "Laika ceļojumu", "Lauku saimniecības simulācija", "Laupīšanas", "Lavīšanās", "Leģendu", "Lidošanas simulācija", "Lomu spēle", "Maģiskais reālisms", "Mākslas", "Mākslīgā intelekta", "Makšķerēšanas", "Medību", "Melna komēdija", "Melnbaltā", "Melodrāma", "Metroidvania", "Mēmā", "Mīklu", "Minimālisma", "Mistērija", "Mūzikas", "Mūzikas ritma", "Mūzikls", "Mūzikas videospēle", "Mūzikas videospēle ar stāstu", "Mūzikas videospēle bez stāsta", "Mūzikas videospēle ar ritmu", "Mūzikas videospēle ar dziesmām", "Mūzikas videospēle ar instrumentiem", "Mūzikas videospēle ar vokāliem", "Mūzikas videospēle ar vokāliem un instrumentiem", "Mūzikas videospēle ar vokāliem un ritmu")
ievade_zanrs.grid(row=4, column=1, padx=10, pady=5)


ievade_vertejums = Entry(logs)
ievade_vertejums.grid(row=5, column=1, padx=10, pady=5)
ievade_vertejums.config(fg="black", bg="#D3D3D3", font=("Arial", 10))


statuss_var = IntVar()     
ievade_statuss = Radiobutton(logs,
                            text="Pabeigts",
                            variable=statuss_var,
                            value=1,
                           selectcolor="#09003b",
                           fg="white")
ievade_statuss.grid(row=6, column=1, padx=10, pady=5)

ievade_statuss2 = Radiobutton(logs,
                            text="Plānots", 
                            variable=statuss_var,
                            value=2, 
                            selectcolor="#09003b",
                            fg="white")
ievade_statuss2.grid(row=6, column=2, padx=10, pady=5)



#Krasa
krasa="#09003b"
btn_krasa="#81b3ff"
logs["bg"] = krasa
virsrakts["bg"] = krasa
nosaukums["bg"] = krasa
tips["bg"] = krasa
zanrs["bg"] = krasa
vertejums["bg"] = krasa
statuss["bg"] = krasa
pievienot["bg"] = btn_krasa
dzest["bg"] = btn_krasa



ievade_tips["bg"] = krasa
ievade_tips2["bg"] = krasa
ievade_statuss["bg"] = krasa
ievade_statuss2["bg"] = krasa



izmainit_krasu()
atjaunot_sarakstu()
logs.mainloop()


#smeg


