
# Filmu un spēļu katalogs v2.5 (Tkinter)

import tkinter as tk
from tkinter import messagebox
import json
import random
from pathlib import Path


# JSON faila atrašanās vieta
FAILA_CELS = Path(__file__).with_name("katalogs.json")


# Pieejamie ierakstu tipi
IERAKSTU_TIPI = [
    "Filma",
    "Seriāls",
    "Anime",
    "Spēle"
]


# Žanri katram ieraksta tipam
ZANRI_PEC_TIPA = {
    "Filma": [
        "Action",
        "Adventure",
        "Comedy",
        "Drama",
        "Fantasy",
        "Horror",
        "Romance",
        "Sci-Fi",
        "Thriller"
    ],
    "Seriāls": [
        "Comedy",
        "Crime",
        "Drama",
        "Fantasy",
        "Mystery",
        "Romance",
        "Sci-Fi",
        "Thriller"
    ],
    "Anime": [
        "Action",
        "Adventure",
        "Fantasy",
        "Isekai",
        "Mecha",
        "Romance",
        "Seinen",
        "Shounen",
        "Slice of Life"
    ],
    "Spēle": [
        "Action",
        "Adventure",
        "Horror",
        "Open World",
        "RPG",
        "Sandbox",
        "Simulation",
        "Sports",
        "Strategy"
    ]
}


# Sākotnējie kataloga ieraksti
sakotnejais_katalogs = [
    {
        "nosaukums": "Interstellar",
        "tips": "Filma",
        "zanrs": "Sci-Fi",
        "vertejums": 9,
        "statuss": "Pabeigts",
        "favorits": False
    },
    {
        "nosaukums": "The Witcher 3",
        "tips": "Spēle",
        "zanrs": "RPG",
        "vertejums": 10,
        "statuss": "Pabeigts",
        "favorits": False
    },
    {
        "nosaukums": "Dune: Part Two",
        "tips": "Filma",
        "zanrs": "Sci-Fi",
        "vertejums": 0,
        "statuss": "Plānots",
        "favorits": False
    },
    {
        "nosaukums": "Minecraft",
        "tips": "Spēle",
        "zanrs": "Sandbox",
        "vertejums": 8,
        "statuss": "Pabeigts",
        "favorits": False
    },
    {
        "nosaukums": "Chainsaw Man",
        "tips": "Anime",
        "zanrs": "Action",
        "vertejums": 9,
        "statuss": "Pabeigts",
        "favorits": False
    }
]


# Ielādē kataloga datus no JSON faila
def ieladet_datus():
    if not FAILA_CELS.exists():
        return [ieraksts.copy() for ieraksts in sakotnejais_katalogs]

    try:
        with open(FAILA_CELS, "r", encoding="utf-8") as fails:
            dati = json.load(fails)

        obligatie_lauki = [
            "nosaukums",
            "tips",
            "zanrs",
            "vertejums",
            "statuss"
        ]

        if not isinstance(dati, list) or not all(
            isinstance(ieraksts, dict)
            and all(lauks in ieraksts for lauks in obligatie_lauki)
            for ieraksts in dati
        ):
            raise ValueError("JSON faila datu struktūra nav pareiza!")

        # Vecajiem ierakstiem pievieno favorīta statusu
        for ieraksts in dati:
            ieraksts.setdefault("favorits", False)

        return dati

    except (json.JSONDecodeError, OSError, ValueError) as kluda:
        print(f"Ielādes kļūda: {kluda}")
        return [ieraksts.copy() for ieraksts in sakotnejais_katalogs]


# Saglabā kataloga datus JSON failā
def saglabat_datus():
    try:
        with open(FAILA_CELS, "w", encoding="utf-8") as fails:
            json.dump(
                katalogs,
                fails,
                ensure_ascii=False,
                indent=4
            )

    except OSError as kluda:
        messagebox.showerror(
            "Saglabāšanas kļūda",
            f"Neizdevās saglabāt datus!\n{kluda}"
        )


# Ielādē datus
katalogs = ieladet_datus()

# Saglabā sarakstā redzamo ierakstu īstos indeksus
redzamie_indeksi = []

# Izlases un meklēšanas filtri
tikai_izlase = False
meklesanas_aktivs = ""

# Drag & Drop mainīgais
vilksanas_indekss = None


# Atjauno saraksta logu
def atjaunot_sarakstu():
    saraksta_logs.delete(0, tk.END)
    redzamie_indeksi.clear()

    for indekss, ieraksts in enumerate(katalogs):

        # Izlaiž ierakstus, kuri nav izlasē
        if tikai_izlase and not ieraksts.get("favorits", False):
            continue

        # Meklē pēc nosaukuma vai žanra
        if meklesanas_aktivs:
            if (
                meklesanas_aktivs not in ieraksts["nosaukums"].lower()
                and meklesanas_aktivs not in ieraksts["zanrs"].lower()
            ):
                continue

        zvaigzne = "★ " if ieraksts.get("favorits", False) else ""

        teksts = (
            f"{zvaigzne}{indekss + 1}. {ieraksts['nosaukums']} | "
            f"{ieraksts['tips']} | {ieraksts['zanrs']} | "
            f"{ieraksts['vertejums']}/10 | "
            f"[{ieraksts['statuss']}]"
        )

        saraksta_logs.insert(tk.END, teksts)
        redzamie_indeksi.append(indekss)

    # Maina izlases pogas tekstu
    if tikai_izlase:
        izlases_poga.config(text="Rādīt visus")
    else:
        izlases_poga.config(text="Rādīt izlasi")


# Atjauno žanru sarakstu atbilstoši izvēlētajam tipam
def atjaunot_zanrus(event=None):
    tips = izvele_tips.get()
    pieejamie_zanri = ZANRI_PEC_TIPA.get(tips, [])

    zanru_saraksts.delete(0, tk.END)

    for zanrs in pieejamie_zanri:
        zanru_saraksts.insert(tk.END, zanrs)


# Iegūst izvēlētos un lietotāja ievadītos žanrus
def iegut_zanrus():
    izveletie_indeksi = zanru_saraksts.curselection()
    izveletie_zanri = []

    for indekss in izveletie_indeksi:
        zanrs = zanru_saraksts.get(indekss)
        izveletie_zanri.append(zanrs)

    papildu_teksts = ievade_cits_zanrs.get().strip()

    if papildu_teksts != "":
        papildu_zanri = papildu_teksts.split(",")

        for zanrs in papildu_zanri:
            zanrs = zanrs.strip()

            if zanrs != "":
                izveletie_zanri.append(zanrs)

    # Noņem atkārtotus žanrus
    unikāli_zanri = []

    for zanrs in izveletie_zanri:
        jau_pievienots = False

        for ieprieksejais in unikāli_zanri:
            if zanrs.lower() == ieprieksejais.lower():
                jau_pievienots = True
                break

        if not jau_pievienots:
            unikāli_zanri.append(zanrs)

    return unikāli_zanri


# Pievieno jaunu ierakstu katalogam
def pievienot_ierakstu():
    nosaukums = ievade_nosaukums.get().strip()
    tips = izvele_tips.get()
    zanri = iegut_zanrus()
    vertejuma_teksts = ievade_vertejums.get().strip()
    statuss = izvele_statuss.get()

    if nosaukums == "":
        messagebox.showerror(
            "Kļūda",
            "Nosaukums nedrīkst būt tukšs!"
        )
        return

    if len(zanri) == 0:
        messagebox.showerror(
            "Kļūda",
            "Izvēlies vai ievadi vismaz vienu žanru!"
        )
        return

    if tips not in IERAKSTU_TIPI:
        messagebox.showerror(
            "Kļūda",
            "Izvēlies derīgu ieraksta tipu!"
        )
        return

    try:
        vertejums = int(vertejuma_teksts)
    except ValueError:
        messagebox.showerror(
            "Kļūda",
            "Vērtējumam jābūt veselam skaitlim!"
        )
        return

    if not (0 <= vertejums <= 10):
        messagebox.showerror(
            "Kļūda",
            "Vērtējumam jābūt robežās no 0 līdz 10!"
        )
        return

    katalogs.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "zanrs": ", ".join(zanri),
        "vertejums": vertejums,
        "statuss": statuss,
        "favorits": False
    })

    ievade_nosaukums.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_cits_zanrs.delete(0, tk.END)

    izvele_tips.set("Filma")
    atjaunot_zanrus()
    izvele_statuss.set("Pabeigts")

    atjaunot_sarakstu()
    saglabat_datus()

    messagebox.showinfo(
        "Veiksmīgi",
        f"'{nosaukums}' pievienots katalogam!"
    )


# Meklē ierakstus pēc nosaukuma vai žanra
def meklet_kataloga():
    global meklesanas_aktivs

    meklesanas_aktivs = ievade_meklesana.get().strip().lower()

    atjaunot_sarakstu()

    if len(redzamie_indeksi) == 0:
        messagebox.showinfo(
            "Meklēšana",
            "Nekas netika atrasts!"
        )


# Parāda visus ierakstus
def radit_visus():
    global tikai_izlase, meklesanas_aktivs

    tikai_izlase = False
    meklesanas_aktivs = ""

    ievade_meklesana.delete(0, tk.END)

    atjaunot_sarakstu()


# Dzēš izvēlēto ierakstu
def dzest_ierakstu():
    if len(katalogs) == 0:
        messagebox.showwarning(
            "Brīdinājums",
            "Katalogs ir tukšs, nav ko dzēst!"
        )
        return

    izveletie = saraksta_logs.curselection()

    if len(izveletie) == 0:
        messagebox.showwarning(
            "Brīdinājums",
            "Vispirms sarakstā izvēlies ierakstu!"
        )
        return

    saraksta_pozicija = izveletie[0]
    istais_indekss = redzamie_indeksi[saraksta_pozicija]

    dzestais_nosaukums = katalogs[istais_indekss]["nosaukums"]

    apstiprinajums = messagebox.askyesno(
        "Dzēst ierakstu",
        f"Vai tiešām vēlies dzēst '{dzestais_nosaukums}'?"
    )

    if apstiprinajums:
        katalogs.pop(istais_indekss)

        atjaunot_sarakstu()
        saglabat_datus()


# Aprēķina kataloga statistiku
def aprekinat_statistiku():
    summa = 0
    skaits = 0
    maks = -1
    labakais = ""

    for ieraksts in katalogs:
        if ieraksts["vertejums"] > 0:
            summa += ieraksts["vertejums"]
            skaits += 1

            if ieraksts["vertejums"] > maks:
                maks = ieraksts["vertejums"]
                labakais = ieraksts["nosaukums"]

    if skaits > 0:
        videjais = round(summa / skaits, 2)

        zinojums = (
            f"Kopā katalogā: {len(katalogs)} ieraksti\n"
            f"Novērtētie darbi: {skaits}\n"
            f"Vidējais vērtējums: {videjais}/10\n"
            f"Augstāk novērtētais: {labakais} ({maks}/10)"
        )

    else:
        zinojums = (
            f"Kopā katalogā: {len(katalogs)} ieraksti\n"
            "Vēl nav neviena novērtēta darba!"
        )

    messagebox.showinfo(
        "Kataloga statistika",
        zinojums
    )


# Nejauši iesaka vienu no plānotajiem darbiem
def nejauss_ieteikums():
    planotie = []

    for ieraksts in katalogs:
        if ieraksts["statuss"] == "Plānots":
            planotie.append(ieraksts)

    if len(planotie) > 0:
        izvele = random.choice(planotie)

        zinojums = (
            f"Šovakar iesakām:\n\n"
            f"{izvele['nosaukums']}\n"
            f"Tips: {izvele['tips']}\n"
            f"Žanrs: {izvele['zanrs']}\n"
            f"Vērtējums: {izvele['vertejums']}/10"
        )

        messagebox.showinfo(
            "Ko skatīties / spēlēt šovakar?",
            zinojums
        )

    else:
        messagebox.showinfo(
            "Nav plānoto darbu",
            "Tev pašlaik nav neviena plānota ieraksta katalogā!"
        )


# Pievieno vai noņem ierakstu no izlases
def parslēgt_favoritu():
    izveletie = saraksta_logs.curselection()

    if len(izveletie) == 0:
        messagebox.showwarning(
            "Brīdinājums",
            "Vispirms sarakstā izvēlies ierakstu!"
        )
        return

    saraksta_pozicija = izveletie[0]
    istais_indekss = redzamie_indeksi[saraksta_pozicija]

    ieraksts = katalogs[istais_indekss]

    # Maina favorīta statusu
    ieraksts["favorits"] = not ieraksts.get("favorits", False)

    saglabat_datus()
    atjaunot_sarakstu()

    if ieraksts["favorits"]:
        messagebox.showinfo(
            "Izlase",
            f"'{ieraksts['nosaukums']}' pievienots izlasei!"
        )
    else:
        messagebox.showinfo(
            "Izlase",
            f"'{ieraksts['nosaukums']}' noņemts no izlases!"
        )


# Pārslēdz izlases filtru
def parslēgt_izlases_filtru():
    global tikai_izlase

    tikai_izlase = not tikai_izlase

    atjaunot_sarakstu()


# =========================
# DRAG & DROP FUNKCIJAS
# =========================

# Sāk ieraksta vilkšanu
def sakt_vilksanu(event):
    global vilksanas_indekss

    pozicija = saraksta_logs.nearest(event.y)

    # Pārbauda, vai pele atrodas uz reāla ieraksta
    ieraksta_robezas = saraksta_logs.bbox(pozicija)

    if ieraksta_robezas is None:
        vilksanas_indekss = None
        return

    y_sakums = ieraksta_robezas[1]
    augstums = ieraksta_robezas[3]

    if not (y_sakums <= event.y <= y_sakums + augstums):
        vilksanas_indekss = None
        return

    if pozicija >= len(redzamie_indeksi):
        vilksanas_indekss = None
        return

    vilksanas_indekss = pozicija

    saraksta_logs.selection_clear(0, tk.END)
    saraksta_logs.selection_set(pozicija)


# Pārvieto ierakstu uz jauno vietu
def beigt_vilksanu(event):
    global vilksanas_indekss

    if vilksanas_indekss is None:
        return

    if len(redzamie_indeksi) == 0:
        vilksanas_indekss = None
        return

    sakuma_pozicija = vilksanas_indekss
    beigu_pozicija = saraksta_logs.nearest(event.y)

    # Ierobežo mērķa pozīciju
    if beigu_pozicija < 0:
        beigu_pozicija = 0

    if beigu_pozicija >= len(redzamie_indeksi):
        beigu_pozicija = len(redzamie_indeksi) - 1

    # Pārbauda, vai ieraksts tiešām ir pārvietots
    if sakuma_pozicija != beigu_pozicija:

        # Iegūst tikai pašlaik redzamos ierakstus
        redzamie_ieraksti = []

        for indekss in redzamie_indeksi:
            redzamie_ieraksti.append(katalogs[indekss])

        # Pārvieto izvēlēto ierakstu redzamajā sarakstā
        parvietojamais = redzamie_ieraksti.pop(sakuma_pozicija)

        redzamie_ieraksti.insert(
            beigu_pozicija,
            parvietojamais
        )

        # Atjauno redzamo ierakstu vietas katalogā
        # Pārējie, filtrā paslēptie ieraksti paliek savās vietās
        for i, indekss in enumerate(redzamie_indeksi):
            katalogs[indekss] = redzamie_ieraksti[i]

        # Saglabā jauno secību
        saglabat_datus()

        # Atjauno sarakstu
        atjaunot_sarakstu()

        # Atzīmē pārvietoto ierakstu
        saraksta_logs.selection_set(beigu_pozicija)
        saraksta_logs.activate(beigu_pozicija)

    vilksanas_indekss = None


# Saglabā datus un aizver programmu
def aizvert_programmu():
    saglabat_datus()
    logs.destroy()


# GALVENAIS LOGS
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v2.5")
logs.geometry("650x700")
logs.configure(bg="#f0f4f8")

logs.protocol("WM_DELETE_WINDOW", aizvert_programmu)


# Virsraksts
virsraksts = tk.Label(
    logs,
    text="Mans filmu un spēļu katalogs (v2.5)",
    font=("Arial", 16, "bold"),
    bg="#f0f4f8",
    fg="#1e293b"
)
virsraksts.pack(pady=10)


# Meklēšanas josla
meklesanas_ramis = tk.Frame(
    logs,
    bg="#f0f4f8"
)
meklesanas_ramis.pack(
    pady=5,
    padx=15,
    fill=tk.X
)

tk.Label(
    meklesanas_ramis,
    text="Meklēt (nosaukums/žanrs):",
    bg="#f0f4f8",
    font=("Arial", 10)
).pack(side=tk.LEFT)

ievade_meklesana = tk.Entry(
    meklesanas_ramis,
    width=22,
    font=("Arial", 10)
)
ievade_meklesana.pack(
    side=tk.LEFT,
    padx=8
)

tk.Button(
    meklesanas_ramis,
    text="Meklēt",
    command=meklet_kataloga,
    bg="#e2e8f0"
).pack(
    side=tk.LEFT,
    padx=3
)

tk.Button(
    meklesanas_ramis,
    text="Rādīt visus",
    command=radit_visus,
    bg="#e2e8f0"
).pack(
    side=tk.LEFT,
    padx=3
)


# Saraksta bloks
saraksta_ramis = tk.Frame(
    logs,
    bg="#f0f4f8"
)
saraksta_ramis.pack(
    pady=5,
    padx=15,
    fill=tk.X
)

saraksta_logs = tk.Listbox(
    saraksta_ramis,
    width=85,
    height=10,
    font=("Consolas", 10),
    bg="#ffffff",
    fg="#0f172a",
    selectbackground="#3b82f6",
    exportselection=False
)
saraksta_logs.pack(fill=tk.X)

# Drag & Drop peles notikumi
saraksta_logs.bind("<Button-1>", sakt_vilksanu)
saraksta_logs.bind("<ButtonRelease-1>", beigt_vilksanu)


# DARBĪBU POGU BLOKS
darbibu_ramis = tk.Frame(
    logs,
    bg="#f0f4f8"
)
darbibu_ramis.pack(
    pady=5,
    padx=15,
    fill=tk.X
)


# Dzēšanas poga
tk.Button(
    darbibu_ramis,
    text="Dzēst izvēlēto",
    command=dzest_ierakstu,
    bg="#ef4444",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10
).pack(side=tk.LEFT)


# Izlases poga
tk.Button(
    darbibu_ramis,
    text="★ Izlasei / noņemt",
    command=parslēgt_favoritu,
    bg="#f59e0b",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=8
).pack(
    side=tk.LEFT,
    padx=5
)


# Nejaušā ieteikuma poga
tk.Button(
    darbibu_ramis,
    text="Ko izvēlēties šovakar?",
    command=nejauss_ieteikums,
    bg="#6366f1",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10
).pack(
    side=tk.LEFT,
    padx=5
)


# Statistikas poga
tk.Button(
    darbibu_ramis,
    text="Statistika",
    command=aprekinat_statistiku,
    bg="#10b981",
    fg="white",
    font=("Arial", 10, "bold"),
    padx=10
).pack(side=tk.RIGHT)


# Izlases filtra poga
izlases_poga = tk.Button(
    meklesanas_ramis,
    text="Rādīt izlasi",
    command=parslēgt_izlases_filtru,
    bg="#fde68a"
)
izlases_poga.pack(
    side=tk.LEFT,
    padx=3
)


# Ievades formas bloks
formas_ramis = tk.LabelFrame(
    logs,
    text=" Pievienot jaunu ierakstu ",
    font=("Arial", 10, "bold"),
    bg="#f0f4f8",
    fg="#334155",
    padx=15,
    pady=10
)
formas_ramis.pack(
    pady=10,
    padx=15,
    fill=tk.X
)


# Nosaukums
tk.Label(
    formas_ramis,
    text="Nosaukums:",
    bg="#f0f4f8",
    font=("Arial", 10)
).grid(
    row=0,
    column=0,
    sticky="w",
    pady=4
)

ievade_nosaukums = tk.Entry(
    formas_ramis,
    width=35,
    font=("Arial", 10)
)
ievade_nosaukums.grid(
    row=0,
    column=1,
    sticky="w",
    pady=4,
    padx=10
)


# Tips
tk.Label(
    formas_ramis,
    text="Tips:",
    bg="#f0f4f8",
    font=("Arial", 10)
).grid(
    row=1,
    column=0,
    sticky="w",
    pady=4
)

izvele_tips = tk.StringVar(value="Filma")

izvelne_tips = tk.OptionMenu(
    formas_ramis,
    izvele_tips,
    *IERAKSTU_TIPI,
    command=atjaunot_zanrus
)
izvelne_tips.config(
    width=15,
    bg="#e2e8f0"
)
izvelne_tips.grid(
    row=1,
    column=1,
    sticky="w",
    pady=4,
    padx=10
)


# Žanru izvēle
tk.Label(
    formas_ramis,
    text="Žanri:",
    bg="#f0f4f8",
    font=("Arial", 10)
).grid(
    row=2,
    column=0,
    sticky="nw",
    pady=4
)

zanru_saraksts = tk.Listbox(
    formas_ramis,
    width=35,
    height=5,
    selectmode=tk.MULTIPLE,
    exportselection=False,
    font=("Arial", 10),
    bg="white",
    selectbackground="#3b82f6"
)
zanru_saraksts.grid(
    row=2,
    column=1,
    sticky="w",
    pady=4,
    padx=10
)

# Paskaidrojums par vairāku žanru izvēli
tk.Label(
    formas_ramis,
    text="Izvēlies vairākus ar Ctrl vai Shift.",
    bg="#f0f4f8",
    fg="#64748b",
    font=("Arial", 9)
).grid(
    row=3,
    column=1,
    sticky="w",
    padx=10
)


# Iespēja ievadīt savus žanrus
tk.Label(
    formas_ramis,
    text="Citi žanri:",
    bg="#f0f4f8",
    font=("Arial", 10)
).grid(
    row=4,
    column=0,
    sticky="w",
    pady=4
)

ievade_cits_zanrs = tk.Entry(
    formas_ramis,
    width=35,
    font=("Arial", 10)
)
ievade_cits_zanrs.grid(
    row=4,
    column=1,
    sticky="w",
    pady=4,
    padx=10
)

tk.Label(
    formas_ramis,
    text="Vairākus atdali ar komatiem.",
    bg="#f0f4f8",
    fg="#64748b",
    font=("Arial", 9)
).grid(
    row=5,
    column=1,
    sticky="w",
    padx=10
)


# Vērtējums
tk.Label(
    formas_ramis,
    text="Vērtējums (0–10):",
    bg="#f0f4f8",
    font=("Arial", 10)
).grid(
    row=6,
    column=0,
    sticky="w",
    pady=4
)

ievade_vertejums = tk.Entry(
    formas_ramis,
    width=10,
    font=("Arial", 10)
)
ievade_vertejums.grid(
    row=6,
    column=1,
    sticky="w",
    pady=4,
    padx=10
)


# Statuss
tk.Label(
    formas_ramis,
    text="Statuss:",
    bg="#f0f4f8",
    font=("Arial", 10)
).grid(
    row=7,
    column=0,
    sticky="w",
    pady=4
)

izvele_statuss = tk.StringVar(value="Pabeigts")

izvelne_statuss = tk.OptionMenu(
    formas_ramis,
    izvele_statuss,
    "Pabeigts",
    "Plānots"
)
izvelne_statuss.config(
    width=15,
    bg="#e2e8f0"
)
izvelne_statuss.grid(
    row=7,
    column=1,
    sticky="w",
    pady=4,
    padx=10
)


# Pievienošanas poga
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


# Sākotnēji parāda visus žanrus un ierakstus
atjaunot_zanrus()
atjaunot_sarakstu()


# Palaiž programmu
logs.mainloop()
