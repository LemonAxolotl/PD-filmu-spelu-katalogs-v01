# Filmu un spēļu katalogs v2.0 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"},
    {"nosaukums": "Chainsaw Man", "tips": "Filma", "zanrs": "Animation", "vertejums": 9, "statuss": "Pabeigts"}
]

# Saglabā sarakstā redzamo ierakstu īstos indeksus
redzamie_indeksi = []

# Atjauno saraksta logu ar visiem kataloga ierakstiem
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    redzamie_indeksi.clear()
    for indekss, ieraksts in enumerate(katalogs):
        teksts = (
            f"{indekss + 1}. {ieraksts['nosaukums']} | {ieraksts['tips']} | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        saraksta_logs.insert(tk.END, teksts)
        redzamie_indeksi.append(indekss)

# Pārbauda ievadītos datus un pievieno jaunu ierakstu katalogam
def pievienot_ierakstu():
    nosaukums = ievade_nosaukums.get().strip()
    tips = izvele_tips.get()
    zanrs = ievade_zanrs.get().strip()
    vertejuma_teksts = ievade_vertejums.get().strip()
    statuss = izvele_statuss.get()

    if nosaukums == "" or zanrs == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return

    try:
        vertejums = int(vertejuma_teksts)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim (piemēram, 8)!")
        return

    if not (0 <= vertejums <= 10):
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 0 līdz 10!")
        return

    katalogs.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "zanrs": zanrs,
        "vertejums": vertejums,
        "statuss": statuss
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    izvele_tips.set("Filma")
    izvele_statuss.set("Pabeigts")

    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"'{nosaukums}' pievienots katalogam!")

# 1. JAUNĀ FUNKCIJA: Meklē ierakstus pēc nosaukuma vai žanra
def meklet_kataloga():
    vaicajums = ievade_meklesana.get().strip().lower()
    if vaicajums == "":
        atjaunot_sarakstu()
        return

    saraksta_logs.delete(0, tk.END)
    redzamie_indeksi.clear()

    for indekss, ieraksts in enumerate(katalogs):
        if vaicajums in ieraksts["nosaukums"].lower() or vaicajums in ieraksts["zanrs"].lower():
            teksts = (
                f"{indekss + 1}. {ieraksts['nosaukums']} | {ieraksts['tips']} | "
                f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
            )
            saraksta_logs.insert(tk.END, teksts)
            redzamie_indeksi.append(indekss)

    if len(redzamie_indeksi) == 0:
        messagebox.showinfo("Meklēšana", "Nekas netika atrasts!")
        atjaunot_sarakstu()

# 2. JAUNĀ FUNKCIJA: Izdzēš sarakstā izvēlēto ierakstu
def dzest_ierakstu():
    if len(katalogs) == 0:
        messagebox.showwarning("Brīdinājums", "Katalogs ir tukšs, nav ko dzēst!")
        return

    izveletie = saraksta_logs.curselection()
    if len(izveletie) == 0:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā ieklikšķini ierakstu, kuru vēlies dzēst!")
        return

    saraksta_pozicija = izveletie[0]
    istais_indekss = redzamie_indeksi[saraksta_pozicija]
    dzestais_nosaukums = katalogs[istais_indekss]["nosaukums"]

    apstiprinajums = messagebox.askyesno("Dzēst ierakstu", f"Vai tiešām vēlies dzēst '{dzestais_nosaukums}'?")
    if apstiprinajums:
        katalogs.pop(istais_indekss)
        ievade_meklesana.delete(0, tk.END)
        atjaunot_sarakstu()

# 3. JAUNĀ FUNKCIJA: Aprēķina vidējo vērtējumu (ignorējot 0) un labāko darbu
def aprekinat_statistiku():
    summa = 0
    novertetie_skaits = 0
    maks_vertejums = -1
    labakais_darbs = "Nav"

    for ieraksts in katalogs:
        if ieraksts["vertejums"] > 0:
            summa += ieraksts["vertejums"]
            novertetie_skaits += 1
            if ieraksts["vertejums"] > maks_vertejums:
                maks_vertejums = ieraksts["vertejums"]
                labakais_darbs = ieraksts["nosaukums"]

    if novertetie_skaits > 0:
        videjais = round(summa / novertetie_skaits, 2)
        zinojums = (
            f"Kopā katalogā: {len(katalogs)} ieraksti\n"
            f"Novērtētie darbi: {novertetie_skaits}\n"
            f"Vidējais vērtējums: {videjais}/10\n"
            f"Augstāk novērtētais: {labakais_darbs} ({maks_vertejums}/10)"
        )
    else:
        zinojums = (
            f"Kopā katalogā: {len(katalogs)} ieraksti\n"
            f"Vēl nav neviena novērtēta darba (visi ir ar vērtējumu 0)."
        )

    messagebox.showinfo("Kataloga statistika", zinojums)

# Galvenais logs
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v2.0")
logs.geometry("580x570")
logs.configure(bg="#f0f4f8")

virsraksts = tk.Label(
    logs,
    text="🎬 Mans filmu un spēļu katalogs (v2.0)",
    font=("Arial", 16, "bold"),
    bg="#f0f4f8",
    fg="#1e293b"
)
virsraksts.pack(pady=10)

# Meklēšanas josla
meklesanas_ramis = tk.Frame(logs, bg="#f0f4f8")
meklesanas_ramis.pack(pady=5, padx=15, fill=tk.X)

tk.Label(meklesanas_ramis, text="Meklēt (nosaukums/žanrs):", bg="#f0f4f8", font=("Arial", 10)).pack(side=tk.LEFT)
ievade_meklesana = tk.Entry(meklesanas_ramis, width=22, font=("Arial", 10))
ievade_meklesana.pack(side=tk.LEFT, padx=8)

tk.Button(meklesanas_ramis, text="Meklēt", command=meklet_kataloga, bg="#e2e8f0").pack(side=tk.LEFT, padx=3)
tk.Button(meklesanas_ramis, text="Rādīt visus", command=atjaunot_sarakstu, bg="#e2e8f0").pack(side=tk.LEFT, padx=3)

# Saraksta bloks
saraksta_ramis = tk.Frame(logs, bg="#f0f4f8")
saraksta_ramis.pack(pady=5, padx=15, fill=tk.X)

saraksta_logs = tk.Listbox(
    saraksta_ramis,
    width=70,
    height=10,
    font=("Consolas", 10),
    bg="#ffffff",
    fg="#0f172a",
    selectbackground="#3b82f6"
)
saraksta_logs.pack(fill=tk.X)

# Darbību pogu bloks
darbibu_ramis = tk.Frame(logs, bg="#f0f4f8")
darbibu_ramis.pack(pady=5, padx=15, fill=tk.X)

tk.Button(
    darbibu_ramis,
    text="🗑️ Dzēst izvēlēto",
    command=dzest_ierakstu,
    bg="#ef4444",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10
).pack(side=tk.LEFT)

tk.Button(
    darbibu_ramis,
    text="📊 Kataloga statistika",
    command=aprekinat_statistiku,
    bg="#10b981",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10
).pack(side=tk.RIGHT)

# Ievades formas bloks ar .grid()
formas_ramis = tk.LabelFrame(
    logs,
    text=" Pievienot jaunu ierakstu ",
    font=("Arial", 10, "bold"),
    bg="#f0f4f8",
    fg="#334155",
    padx=15,
    pady=10
)
formas_ramis.pack(pady=10, padx=15, fill=tk.X)

tk.Label(formas_ramis, text="Nosaukums:", bg="#f0f4f8", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=4)
ievade_nosaukums = tk.Entry(formas_ramis, width=35, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", pady=4, padx=10)

tk.Label(formas_ramis, text="Tips:", bg="#f0f4f8", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=4)
izvele_tips = tk.StringVar(value="Filma")
izvelne_tips = tk.OptionMenu(formas_ramis, izvele_tips, "Filma", "Spēle")
izvelne_tips.config(width=15, bg="#e2e8f0")
izvelne_tips.grid(row=1, column=1, sticky="w", pady=4, padx=10)

tk.Label(formas_ramis, text="Žanrs:", bg="#f0f4f8", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=4)
ievade_zanrs = tk.Entry(formas_ramis, width=35, font=("Arial", 10))
ievade_zanrs.grid(row=2, column=1, sticky="w", pady=4, padx=10)

tk.Label(formas_ramis, text="Vērtējums (0–10):", bg="#f0f4f8", font=("Arial", 10)).grid(row=3, column=0, sticky="w", pady=4)
ievade_vertejums = tk.Entry(formas_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=3, column=1, sticky="w", pady=4, padx=10)

tk.Label(formas_ramis, text="Statuss:", bg="#f0f4f8", font=("Arial", 10)).grid(row=4, column=0, sticky="w", pady=4)
izvele_statuss = tk.StringVar(value="Pabeigts")
izvelne_statuss = tk.OptionMenu(formas_ramis, izvele_statuss, "Pabeigts", "Plānots")
izvelne_statuss.config(width=15, bg="#e2e8f0")
izvelne_statuss.grid(row=4, column=1, sticky="w", pady=4, padx=10)

poga_pievienot = tk.Button(
    logs,
    text="Pievienot katalogam",
    command=pievienot_ierakstu,
    font=("Arial", 11, "bold"),
    bg="#2563eb",
    fg="white",
    padx=15,
    pady=6,
    cursor="hand2"
)
poga_pievienot.pack(pady=8)

atjaunot_sarakstu()
logs.mainloop()
