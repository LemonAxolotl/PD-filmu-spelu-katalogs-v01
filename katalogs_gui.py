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

def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    for nr, ieraksts in enumerate(katalogs, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} | {ieraksts['tips']} | "
            f"{ieraksts['zanrs']} | {ieraksts['vertejums']}/10 | [{ieraksts['statuss']}]"
        )
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get().strip()
    t = izvele_tips.get()
    z = ievade_zanrs.get().strip()
    v_teksts = ievade_vertejums.get().strip()
    s = izvele_statuss.get()

    # 1. Tukšu teksta lauku pārbaude
    if n == "" or z == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši!")
        return

    # 2. Vērtējuma tipa un robežu pārbaude
    try:
        v = int(v_teksts)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim (piemēram, 8)!")
        return

    if not (0 <= v <= 10):
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 0 līdz 10!")
        return

    # 3. Pievienošana sarakstam
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    # Lauku attīrīšana un atjaunošana
    ievade_nosaukums.delete(0, tk.END)
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    izvele_tips.set("Filma")
    izvele_statuss.set("Pabeigts")

    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"'{n}' pievienots katalogam!")

# Galvenais logs
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.2")
logs.geometry("580x500")
logs.configure(bg="#f0f4f8")

# Virsraksts
virsraksts = tk.Label(
    logs,
    text="🎬 Mans filmu un spēļu katalogs",
    font=("Arial", 16, "bold"),
    bg="#f0f4f8",
    fg="#1e293b"
)
virsraksts.pack(pady=10)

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

# 0. rinda: Nosaukums
tk.Label(formas_ramis, text="Nosaukums:", bg="#f0f4f8", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=4)
ievade_nosaukums = tk.Entry(formas_ramis, width=35, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", pady=4, padx=10)

# 1. rinda: Tips (OptionMenu)
tk.Label(formas_ramis, text="Tips:", bg="#f0f4f8", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=4)
izvele_tips = tk.StringVar(value="Filma")
izvelne_tips = tk.OptionMenu(formas_ramis, izvele_tips, "Filma", "Spēle")
izvelne_tips.config(width=15, bg="#e2e8f0")
izvelne_tips.grid(row=1, column=1, sticky="w", pady=4, padx=10)

# 2. rinda: Žanrs
tk.Label(formas_ramis, text="Žanrs:", bg="#f0f4f8", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=4)
ievade_zanrs = tk.Entry(formas_ramis, width=35, font=("Arial", 10))
ievade_zanrs.grid(row=2, column=1, sticky="w", pady=4, padx=10)

# 3. rinda: Vērtējums
tk.Label(formas_ramis, text="Vērtējums (0–10):", bg="#f0f4f8", font=("Arial", 10)).grid(row=3, column=0, sticky="w", pady=4)
ievade_vertejums = tk.Entry(formas_ramis, width=10, font=("Arial", 10))
ievade_vertejums.grid(row=3, column=1, sticky="w", pady=4, padx=10)

# 4. rinda: Statuss (OptionMenu)
tk.Label(formas_ramis, text="Statuss:", bg="#f0f4f8", font=("Arial", 10)).grid(row=4, column=0, sticky="w", pady=4)
izvele_statuss = tk.StringVar(value="Pabeigts")
izvelne_statuss = tk.OptionMenu(formas_ramis, izvele_statuss, "Pabeigts", "Plānots")
izvelne_statuss.config(width=15, bg="#e2e8f0")
izvelne_statuss.grid(row=4, column=1, sticky="w", pady=4, padx=10)

# Poga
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