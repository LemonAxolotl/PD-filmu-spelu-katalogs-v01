# Filmu un spēļu katalogs v0.2 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"},
    {"nosaukums": "Chainsaw Man", "tips": "Filma", "zanrs": "Animation", "vertejums": 9, "statuss": "Pabeigts"}
]

# Atjauno saraksta logu ar visiem kataloga ierakstiem
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for nr, ieraksts in enumerate(katalogs, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} | {ieraksts['tips']} | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        saraksta_logs.insert(tk.END, teksts)

# Pārbauda ievadītos datus un pievieno jaunu ierakstu katalogam
def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = izvele_tips.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = izvele_statuss.get()

    if n == "" or z == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return

    try:
        v = int(v_teksts)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim (piemēram, 8)!")
        return

    if not (0 <= v <= 10):
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 0 līdz 10!")
        return

    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    izvele_tips.set("Filma")
    izvele_statuss.set("Pabeigts")

    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"'{n}' pievienots katalogam!")

# 1. JAUNĀ FUNKCIJA: Meklē ierakstus pēc nosaukuma vai žanra
def meklet_kataloga():
    vaicajums = ievade_meklesana.get().strip().lower()
    if vaicajums == "":
        atjaunot_sarakstu()
        return

    saraksta_logs.delete(0, tk.END)
    atrasti = 0

    for nr, ieraksts in enumerate(katalogs, start=1):
        if vaicajums in ieraksts["nosaukums"].lower() or vaicajums in ieraksts["zanrs"].lower():
            teksts = (
                f"{nr}. {ieraksts['nosaukums']} | {ieraksts['tips']} | "
                f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
            )
            saraksta_logs.insert(tk.END, teksts)
            atrasti += 1

    # Robežgadījums: ja nekas netiek atrasts
    if atrasti == 0:
        messagebox.showinfo("Meklēšana", "Nekas netika atrasts!")
        atjaunot_sarakstu()

# Galvenais logs
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("580x540")
logs.configure(bg="#f0f4f8")

virsraksts = tk.Label(
    logs,
    text="🎬 Mans filmu un spēļu katalogs",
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
poga_pievienot.pack(pady=10)

atjaunot_sarakstu()
logs.mainloop()