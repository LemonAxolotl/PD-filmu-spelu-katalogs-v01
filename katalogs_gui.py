
# Filmu un spēļu katalogs v2.5
# Tkinter | Clean Minimal | Dark / Light mode

import tkinter as tk
from tkinter import ttk, messagebox
import json
import random
from pathlib import Path


# =========================================================
# KONFIGURĀCIJA
# =========================================================

FAILA_CELS = Path(__file__).with_name("katalogs.json")

IERAKSTU_TIPI = ["Filma", "Seriāls", "Anime", "Spēle"]

ZANRI = {
    "Filma": [
        "Action", "Adventure", "Animation", "Comedy",
        "Crime", "Drama", "Fantasy", "Horror",
        "Mystery", "Romance", "Sci-Fi", "Thriller"
    ],
    "Seriāls": [
        "Action", "Adventure", "Comedy", "Crime",
        "Drama", "Fantasy", "Horror", "Mystery",
        "Romance", "Sci-Fi", "Thriller"
    ],
    "Anime": [
        "Action", "Adventure", "Comedy", "Drama",
        "Fantasy", "Horror", "Isekai", "Romance",
        "Sci-Fi", "Shounen", "Slice of Life"
    ],
    "Spēle": [
        "Action", "Adventure", "Casual", "Horror",
        "Indie", "RPG", "Sandbox", "Simulation",
        "Strategy", "Survival"
    ]
}

STATUŠI = ["Plānots", "Pabeigts"]


# =========================================================
# KRĀSU PALETES
# =========================================================

KRASAS = {
    "dark": {
        "background": "#080808",
        "surface": "#141414",
        "surface2": "#202020",
        "input": "#0D0D0D",
        "text": "#E2E2E2",
        "secondary": "#929292",
        "accent": "#B8B8B8",
        "accent_text": "#111111",
        "border": "#303030",
        "selected": "#3A3A3A",
        "danger": "#A64D4D"
    },

    "light": {
        "background": "#F2F2F2",
        "surface": "#FFFFFF",
        "surface2": "#E8E8E8",
        "input": "#F7F7F7",
        "text": "#202020",
        "secondary": "#707070",
        "accent": "#202020",
        "accent_text": "#FFFFFF",
        "border": "#D5D5D5",
        "selected": "#DADADA",
        "danger": "#C43D3D"
    }
}

aktivais_rezims = "dark"
katalogs = []
attelotie_elementi = []

redigējamais_indekss = None
vilkšanas_indekss = None


# =========================================================
# DATU SAGLABĀŠANA UN IELĀDE
# =========================================================

def saglabat_datus():
    try:
        with open(FAILA_CELS, "w", encoding="utf-8") as fails:
            json.dump(katalogs, fails, ensure_ascii=False, indent=4)
    except OSError as kluda:
        messagebox.showerror(
            "Saglabāšanas kļūda",
            f"Neizdevās saglabāt datus:\n{kluda}"
        )


def normalizet_ierakstu(ieraksts):
    """Nodrošina saderību ar iepriekšējām kataloga versijām."""

    nosaukums = ieraksts.get(
        "nosaukums",
        ieraksts.get("name", "")
    )

    tips = ieraksts.get("tips", "Filma")

    zanri = ieraksts.get(
        "zanri",
        ieraksts.get(
            "žanri",
            ieraksts.get(
                "zanrs",
                ieraksts.get("žanrs", "")
            )
        )
    )

    if isinstance(zanri, list):
        zanri = ", ".join(str(z) for z in zanri)

    vertejums = ieraksts.get(
        "vertejums",
        ieraksts.get("vērtējums", 0)
    )

    statuss = ieraksts.get("statuss", "Plānots")

    favorits = ieraksts.get(
        "favorits",
        ieraksts.get("favorites", False)
    )

    try:
        vertejums = float(vertejums)
        vertejums = max(0, min(10, vertejums))
    except (ValueError, TypeError):
        vertejums = 0

    if tips not in IERAKSTU_TIPI:
        tips = "Filma"

    if statuss not in STATUŠI:
        statuss = "Plānots"

    return {
        "nosaukums": str(nosaukums),
        "tips": tips,
        "zanri": str(zanri),
        "vertejums": vertejums,
        "statuss": statuss,
        "favorits": bool(favorits)
    }


def ieladet_datus():
    global katalogs

    if not FAILA_CELS.exists():
        katalogs = []
        return

    try:
        with open(FAILA_CELS, "r", encoding="utf-8") as fails:
            dati = json.load(fails)

        if not isinstance(dati, list):
            raise ValueError("JSON failā nav atrasts ierakstu saraksts.")

        katalogs = [
            normalizet_ierakstu(ieraksts)
            for ieraksts in dati
            if isinstance(ieraksts, dict)
        ]

    except (OSError, json.JSONDecodeError, ValueError) as kluda:
        messagebox.showerror(
            "Ielādes kļūda",
            f"Neizdevās ielādēt katalogu:\n{kluda}"
        )
        katalogs = []


# =========================================================
# STILA PALĪGFUNKCIJAS
# =========================================================

def krasas():
    return KRASAS[aktivais_rezims]


def registret_stilu(element, tips="surface"):
    attelotie_elementi.append((element, tips))
    return element


def izveidot_rami(parent, tips="surface", **kwargs):
    ramja_stils = {
        "bd": 0,
        "highlightthickness": 0
    }
    ramja_stils.update(kwargs)

    ramis = tk.Frame(parent, **ramja_stils)
    return registret_stilu(ramis, tips)


def izveidot_tekstu(parent, teksts, tips="text", **kwargs):
    teksta_stils = {
        "text": teksts,
        "font": ("Arial", 10),
        "bd": 0
    }
    teksta_stils.update(kwargs)

    etiķete = tk.Label(parent, **teksta_stils)
    return registret_stilu(etiķete, tips)


def izveidot_pogu(parent, teksts, komanda, tips="button", **kwargs):
    pogas_stils = {
        "relief": tk.FLAT,
        "bd": 0,
        "cursor": "hand2",
        "font": ("Arial", 10),
        "padx": 12,
        "pady": 8
    }

    pogas_stils.update(kwargs)

    poga = tk.Button(
        parent,
        text=teksts,
        command=komanda,
        **pogas_stils
    )

    return registret_stilu(poga, tips)


def izveidot_ievadi(parent, **kwargs):
    ievades_stils = {
        "font": ("Arial", 10),
        "relief": tk.FLAT,
        "bd": 0,
        "insertwidth": 1
    }
    ievades_stils.update(kwargs)

    ievade = tk.Entry(parent, **ievades_stils)
    return registret_stilu(ievade, "input")


def izveidot_sarakstu(parent, **kwargs):
    saraksta_stils = {
        "font": ("Arial", 10),
        "relief": tk.FLAT,
        "bd": 0,
        "highlightthickness": 0,
        "activestyle": "none"
    }
    saraksta_stils.update(kwargs)

    saraksts = tk.Listbox(parent, **saraksta_stils)
    return registret_stilu(saraksts, "list")


def pielietot_stilu():
    c = krasas()

    root.configure(bg=c["background"])

    ttk_stils = ttk.Style(root)
    if "clam" in ttk_stils.theme_names():
        ttk_stils.theme_use("clam")

    ttk_stils.configure(
        "Catalog.TCombobox",
        fieldbackground=c["input"],
        background=c["surface2"],
        foreground=c["text"],
        arrowcolor=c["secondary"],
        bordercolor=c["border"],
        lightcolor=c["border"],
        darkcolor=c["border"],
        padding=(8, 6),
        font=("Arial", 10)
    )
    ttk_stils.map(
        "Catalog.TCombobox",
        fieldbackground=[
            ("readonly", c["input"]),
            ("disabled", c["surface2"])
        ],
        background=[
            ("readonly", c["surface2"]),
            ("active", c["selected"])
        ],
        foreground=[
            ("disabled", c["secondary"]),
            ("readonly", c["text"])
        ],
        selectbackground=[("readonly", c["selected"])],
        selectforeground=[("readonly", c["text"])],
        bordercolor=[("focus", c["secondary"])]
    )

    root.option_add("*TCombobox*Listbox.background", c["input"])
    root.option_add("*TCombobox*Listbox.foreground", c["text"])
    root.option_add("*TCombobox*Listbox.selectBackground", c["selected"])
    root.option_add("*TCombobox*Listbox.selectForeground", c["text"])

    for elements, tips in attelotie_elementi:
        try:
            if tips == "background":
                elements.configure(bg=c["background"])
                if isinstance(elements, tk.Label):
                    elements.configure(fg=c["text"])

            elif tips == "surface":
                elements.configure(
                    bg=c["surface"],
                    highlightbackground=c["border"],
                    highlightcolor=c["border"]
                )

            elif tips == "surface2":
                elements.configure(bg=c["surface2"])
                if isinstance(elements, tk.Label):
                    elements.configure(fg=c["text"])

            elif tips == "text":
                elements.configure(
                    bg=c["surface"],
                    fg=c["text"]
                )

            elif tips == "secondary":
                elements.configure(
                    bg=c["surface"],
                    fg=c["secondary"]
                )

            elif tips == "hint":
                elements.configure(
                    bg=c["background"],
                    fg=c["secondary"]
                )

            elif tips == "input":
                elements.configure(
                    bg=c["input"],
                    fg=c["text"],
                    insertbackground=c["text"],
                    selectbackground=c["selected"],
                    selectforeground=c["text"]
                )

            elif tips == "list":
                elements.configure(
                    bg=c["input"],
                    fg=c["text"],
                    selectbackground=c["selected"],
                    selectforeground=c["text"]
                )

            elif tips == "button":
                elements.configure(
                    bg=c["surface2"],
                    fg=c["text"],
                    activebackground=c["selected"],
                    activeforeground=c["text"]
                )

            elif tips == "primary":
                elements.configure(
                    bg=c["accent"],
                    fg=c["accent_text"],
                    activebackground=c["selected"],
                    activeforeground=c["text"]
                )

            elif tips == "danger":
                elements.configure(
                    bg=c["danger"],
                    fg=c["text"],
                    activebackground=c["danger"],
                    activeforeground=c["text"]
                )

            elif tips == "check":
                elements.configure(
                    bg=c["surface"],
                    fg=c["text"],
                    activebackground=c["surface"],
                    activeforeground=c["text"],
                    selectcolor=c["input"]
                )

            elif tips == "border":
                elements.configure(
                    bg=c["surface"],
                    highlightbackground=c["border"]
                )

            elif tips == "scroll":
                elements.configure(
                    bg=c["surface2"],
                    troughcolor=c["input"],
                    activebackground=c["selected"],
                    highlightbackground=c["surface"],
                    bd=0,
                    relief=tk.FLAT
                )

        except tk.TclError:
            pass

    rezima_poga.configure(
        text="☀ Gaišais režīms"
        if aktivais_rezims == "dark"
        else "☾ Tumšais režīms"
    )


def mainit_rezimu():
    global aktivais_rezims

    aktivais_rezims = (
        "light" if aktivais_rezims == "dark" else "dark"
    )

    pielietot_stilu()


# =========================================================
# PALĪGFUNKCIJAS
# =========================================================

def iegut_filtrētos_indeksus():
    meklejums = meklešanas_ievade.get().strip().lower()
    tikai_favoriti = favoritu_filtrs.get()

    rezultati = []

    for i, ieraksts in enumerate(katalogs):
        if tikai_favoriti and not ieraksts["favorits"]:
            continue

        teksts = (
            ieraksts["nosaukums"] + " " +
            ieraksts["tips"] + " " +
            ieraksts["zanri"] + " " +
            ieraksts["statuss"]
        ).lower()

        if meklejums and meklejums not in teksts:
            continue

        rezultati.append(i)

    return rezultati


def atjaunot_sarakstu():
    saraksts.delete(0, tk.END)

    for i in iegut_filtrētos_indeksus():
        ieraksts = katalogs[i]

        zvaigzne = "★ " if ieraksts["favorits"] else ""

        vertejums = ieraksts["vertejums"]

        if vertejums > 0:
            vertejuma_teksts = f"{vertejums:g}/10"
        else:
            vertejuma_teksts = "Nav vērtējuma"

        rinda = (
            f"{zvaigzne}{ieraksts['nosaukums']}  "
            f"·  {ieraksts['tips']}  ·  "
            f"{vertejuma_teksts}  ·  "
            f"{ieraksts['statuss']}"
        )

        saraksts.insert(tk.END, rinda)

    ierakstu_skaits.configure(
        text=f"{len(iegut_filtrētos_indeksus())} ieraksti"
    )


def atlasitais_indekss():
    atlase = saraksts.curselection()

    if not atlase:
        return None

    indeksi = iegut_filtrētos_indeksus()
    pozicija = atlase[0]

    if pozicija >= len(indeksi):
        return None

    return indeksi[pozicija]


def notirit_formu():
    global redigējamais_indekss

    nosaukuma_ievade.delete(0, tk.END)
    zanru_ievade.delete(0, tk.END)
    zanru_saraksts.selection_clear(0, tk.END)

    tips_izvele.set("Filma")
    statuss_izvele.set("Plānots")
    vertejuma_ievade.delete(0, tk.END)
    vertejuma_ievade.insert(0, "0")

    favorits_var.set(False)

    global redigējamais_indekss
    redigējamais_indekss = None

    saglabat_poga.configure(text="Pievienot ierakstu")


def iegut_zanrus():
    izveletie = [
        zanru_saraksts.get(i)
        for i in zanru_saraksts.curselection()
    ]

    papildu = [
        z.strip()
        for z in zanru_ievade.get().split(",")
        if z.strip()
    ]

    visi = []

    for z in izveletie + papildu:
        if z not in visi:
            visi.append(z)

    return ", ".join(visi)


# =========================================================
# ŽANRU ATJAUNOŠANA
# =========================================================

def atjaunot_zanrus(event=None):
    tips = tips_izvele.get()

    zanru_saraksts.delete(0, tk.END)

    for zanrs in ZANRI.get(tips, []):
        zanru_saraksts.insert(tk.END, zanrs)


# =========================================================
# PIEVIENOŠANA UN REDIĢĒŠANA
# =========================================================

def saglabat_ierakstu():
    global redigējamais_indekss

    nosaukums = nosaukuma_ievade.get().strip()
    tips = tips_izvele.get()
    zanri = iegut_zanrus()
    statuss = statuss_izvele.get()

    if not nosaukums:
        messagebox.showwarning(
            "Trūkst informācijas",
            "Ievadi ieraksta nosaukumu."
        )
        return

    try:
        vertejums = float(vertejuma_ievade.get())

        if not 0 <= vertejums <= 10:
            raise ValueError

    except ValueError:
        messagebox.showwarning(
            "Nepareizs vērtējums",
            "Vērtējumam jābūt skaitlim no 0 līdz 10."
        )
        return

    ieraksts = {
        "nosaukums": nosaukums,
        "tips": tips,
        "zanri": zanri,
        "vertejums": vertejums,
        "statuss": statuss,
        "favorits": favorits_var.get()
    }

    if redigējamais_indekss is None:
        katalogs.append(ieraksts)
    else:
        katalogs[redigējamais_indekss] = ieraksts

    saglabat_datus()
    atjaunot_sarakstu()
    notirit_formu()


def ieladet_redigesanai(event=None):
    global redigējamais_indekss

    indekss = atlasitais_indekss()

    if indekss is None:
        return

    ieraksts = katalogs[indekss]

    redigējamais_indekss = indekss

    nosaukuma_ievade.delete(0, tk.END)
    nosaukuma_ievade.insert(0, ieraksts["nosaukums"])

    tips_izvele.set(ieraksts["tips"])
    atjaunot_zanrus()

    zanru_saraksts.selection_clear(0, tk.END)

    ieraksta_zanri = [
        z.strip() for z in ieraksts["zanri"].split(",")
    ]

    for i in range(zanru_saraksts.size()):
        if zanru_saraksts.get(i) in ieraksta_zanri:
            zanru_saraksts.selection_set(i)

    pielagotie = [
        z for z in ieraksta_zanri
        if z not in ZANRI.get(ieraksts["tips"], [])
    ]

    zanru_ievade.delete(0, tk.END)
    zanru_ievade.insert(0, ", ".join(pielagotie))

    vertejuma_ievade.delete(0, tk.END)
    vertejuma_ievade.insert(0, str(ieraksts["vertejums"]))

    statuss_izvele.set(ieraksts["statuss"])
    favorits_var.set(ieraksts["favorits"])

    saglabat_poga.configure(text="Saglabāt izmaiņas")


# =========================================================
# DZĒŠANA
# =========================================================

def dzest_ierakstu():
    indekss = atlasitais_indekss()

    if indekss is None:
        messagebox.showwarning(
            "Nav atlases",
            "Vispirms izvēlies ierakstu."
        )
        return

    nosaukums = katalogs[indekss]["nosaukums"]

    apstiprinajums = messagebox.askyesno(
        "Dzēst ierakstu",
        f"Vai tiešām vēlies dzēst '{nosaukums}'?"
    )

    if not apstiprinajums:
        return

    del katalogs[indekss]

    saglabat_datus()
    atjaunot_sarakstu()
    notirit_formu()


# =========================================================
# FAVORĪTI
# =========================================================

def mainit_favoritu():
    indekss = atlasitais_indekss()

    if indekss is None:
        messagebox.showwarning(
            "Nav atlases",
            "Vispirms izvēlies ierakstu."
        )
        return

    katalogs[indekss]["favorits"] = not katalogs[indekss]["favorits"]

    saglabat_datus()
    atjaunot_sarakstu()


def mainit_favoritu_filtru():
    atjaunot_sarakstu()


# =========================================================
# STATISTIKA
# =========================================================

def radit_statistiku():
    if not katalogs:
        messagebox.showinfo(
            "Statistika",
            "Katalogs pašlaik ir tukšs."
        )
        return

    skaits = len(katalogs)

    pabeigti = sum(
        1 for i in katalogs
        if i["statuss"] == "Pabeigts"
    )

    planoti = sum(
        1 for i in katalogs
        if i["statuss"] == "Plānots"
    )

    favoriti = sum(
        1 for i in katalogs
        if i["favorits"]
    )

    vertejumi = [
        i["vertejums"]
        for i in katalogs
        if i["vertejums"] > 0
    ]

    videjais = (
        sum(vertejumi) / len(vertejumi)
        if vertejumi else 0
    )

    teksts = (
        f"Kopējais ierakstu skaits: {skaits}\n"
        f"Filmas: {sum(i['tips'] == 'Filma' for i in katalogs)}\n"
        f"Seriāli: {sum(i['tips'] == 'Seriāls' for i in katalogs)}\n"
        f"Anime: {sum(i['tips'] == 'Anime' for i in katalogs)}\n"
        f"Spēles: {sum(i['tips'] == 'Spēle' for i in katalogs)}\n\n"
        f"Pabeigti: {pabeigti}\n"
        f"Plānoti: {planoti}\n"
        f"Favorīti: {favoriti}\n\n"
        f"Vidējais vērtējums: {videjais:.2f}/10"
        if vertejumi else
        f"Kopējais ierakstu skaits: {skaits}\n"
        f"Pabeigti: {pabeigti}\n"
        f"Plānoti: {planoti}\n"
        f"Favorīti: {favoriti}\n\n"
        "Vidējais vērtējums: nav pieejams"
    )

    messagebox.showinfo("Kataloga statistika", teksts)


# =========================================================
# NEJAUŠS IETEIKUMS
# =========================================================

def nejauss_ieteikums():
    planotie = [
        i for i in katalogs
        if i["statuss"] == "Plānots"
    ]

    if not planotie:
        messagebox.showinfo(
            "Nejaušs ieteikums",
            "Nav neviena plānota ieraksta."
        )
        return

    ieraksts = random.choice(planotie)

    zanri = ieraksts["zanri"] or "Nav norādīti"

    messagebox.showinfo(
        "Tavs nākamais ieraksts",
        f"{ieraksts['nosaukums']}\n\n"
        f"Tips: {ieraksts['tips']}\n"
        f"Žanri: {zanri}\n"
        f"Vērtējums: {ieraksts['vertejums']:g}/10"
    )


# =========================================================
# VILKŠANA UN PĀRVIETOŠANA
# =========================================================

def vilksanas_sakums(event):
    global vilkšanas_indekss

    atlase = saraksts.nearest(event.y)
    indeksi = iegut_filtrētos_indeksus()

    if 0 <= atlase < len(indeksi):
        vilkšanas_indekss = indeksi[atlase]
    else:
        vilkšanas_indekss = None


def vilksanas_beigas(event):
    global vilkšanas_indekss

    if vilkšanas_indekss is None:
        return

    indeksi = iegut_filtrētos_indeksus()

    if not indeksi:
        vilkšanas_indekss = None
        return

    merkis_pozicija = saraksts.nearest(event.y)

    if merkis_pozicija < 0:
        merkis_pozicija = 0

    if merkis_pozicija >= len(indeksi):
        merkis_pozicija = len(indeksi) - 1

    merkis_indekss = indeksi[merkis_pozicija]

    if vilkšanas_indekss != merkis_indekss:
        ieraksts = katalogs.pop(vilkšanas_indekss)

        if vilkšanas_indekss < merkis_indekss:
            merkis_indekss -= 1

        katalogs.insert(merkis_indekss, ieraksts)

        saglabat_datus()
        atjaunot_sarakstu()

    vilkšanas_indekss = None


# =========================================================
# GALVENĀ LOGA IZVEIDE
# =========================================================

root = tk.Tk()
root.title("Filmu un spēļu katalogs v2.5")
root.geometry("1150x750")
root.minsize(950, 650)


# =========================================================
# GALVENE
# =========================================================

galvene = izveidot_rami(root, "background")
galvene.pack(fill=tk.X, padx=25, pady=(22, 12))

virsraksta_bloks = izveidot_rami(galvene, "background")
virsraksta_bloks.pack(side=tk.LEFT)

virsraksts = izveidot_tekstu(
    virsraksta_bloks,
    "Filmu un spēļu katalogs",
    "background",
    font=("Arial", 22, "bold")
)
virsraksts.pack(anchor="w")

apakstvirsraksts = izveidot_tekstu(
    virsraksta_bloks,
    "Tava filmu, seriālu, anime un spēļu izlase",
    "hint",
    font=("Arial", 10)
)
apakstvirsraksts.pack(anchor="w", pady=(2, 0))

rezima_poga = izveidot_pogu(
    galvene,
    "☀ Gaišais režīms",
    mainit_rezimu
)
rezima_poga.pack(side=tk.RIGHT)


# =========================================================
# GALVENAIS SATURS
# =========================================================

saturs = izveidot_rami(root, "background")
saturs.pack(fill=tk.BOTH, expand=True, padx=25, pady=10)

saturs.grid_columnconfigure(0, weight=1)
saturs.grid_columnconfigure(1, weight=2)
saturs.grid_rowconfigure(0, weight=1)


# =========================================================
# KREISĀ PUSE — IEVADES FORMA
# =========================================================

forma = izveidot_rami(saturs, "surface", highlightthickness=1)
forma.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 12)
)

forma.grid_columnconfigure(0, weight=1)

izveidot_tekstu(
    forma,
    "Pievienot ierakstu",
    "text",
    font=("Arial", 15, "bold")
).pack(anchor="w", padx=18, pady=(18, 15))


# Nosaukums

izveidot_tekstu(
    forma,
    "Nosaukums",
    "secondary"
).pack(anchor="w", padx=18)

nosaukuma_ievade = izveidot_ievadi(forma)
nosaukuma_ievade.pack(fill=tk.X, padx=18, pady=(5, 12), ipady=7)


# Tips

izveidot_tekstu(
    forma,
    "Tips",
    "secondary"
).pack(anchor="w", padx=18)

tips_izvele = ttk.Combobox(
    forma,
    values=IERAKSTU_TIPI,
    state="readonly",
    style="Catalog.TCombobox",
    font=("Arial", 10)
)
tips_izvele.set("Filma")
tips_izvele.pack(fill=tk.X, padx=18, pady=(5, 12), ipady=4)
tips_izvele.bind("<<ComboboxSelected>>", atjaunot_zanrus)


# Žanri

izveidot_tekstu(
    forma,
    "Žanri (vari izvēlēties vairākus)",
    "secondary"
).pack(anchor="w", padx=18)

zanru_saraksts = izveidot_sarakstu(
    forma,
    height=5,
    selectmode=tk.MULTIPLE,
    exportselection=False
)
zanru_saraksts.pack(fill=tk.X, padx=18, pady=(5, 5))

izveidot_tekstu(
    forma,
    "Papildu žanri (atdalīti ar komatiem)",
    "secondary",
    font=("Arial", 9)
).pack(anchor="w", padx=18, pady=(4, 0))

zanru_ievade = izveidot_ievadi(forma)
zanru_ievade.pack(fill=tk.X, padx=18, pady=(5, 12), ipady=7)


# Vērtējums

izveidot_tekstu(
    forma,
    "Vērtējums (0–10)",
    "secondary"
).pack(anchor="w", padx=18)

vertejuma_ievade = izveidot_ievadi(forma)
vertejuma_ievade.insert(0, "0")
vertejuma_ievade.pack(fill=tk.X, padx=18, pady=(5, 12), ipady=7)


# Statuss

izveidot_tekstu(
    forma,
    "Statuss",
    "secondary"
).pack(anchor="w", padx=18)

statuss_izvele = ttk.Combobox(
    forma,
    values=STATUŠI,
    state="readonly",
    style="Catalog.TCombobox",
    font=("Arial", 10)
)
statuss_izvele.set("Plānots")
statuss_izvele.pack(fill=tk.X, padx=18, pady=(5, 12), ipady=4)


# Favorīts

favorits_var = tk.BooleanVar(value=False)

favoritu_izvele = tk.Checkbutton(
    forma,
    text="Pievienot favorītiem",
    variable=favorits_var,
    font=("Arial", 10),
    bd=0,
    highlightthickness=0,
    anchor="w"
)
registret_stilu(favoritu_izvele, "check")
favoritu_izvele.pack(fill=tk.X, padx=18, pady=(0, 12))


# Saglabāšanas pogas

saglabat_poga = izveidot_pogu(
    forma,
    "Pievienot ierakstu",
    saglabat_ierakstu,
    "primary",
    font=("Arial", 10, "bold")
)
saglabat_poga.pack(fill=tk.X, padx=18, pady=(5, 5))

izveidot_pogu(
    forma,
    "Notīrīt formu",
    notirit_formu
).pack(fill=tk.X, padx=18, pady=(0, 15))


# =========================================================
# LABĀ PUSE — KATALOGS
# =========================================================

kataloga_puse = izveidot_rami(saturs, "surface", highlightthickness=1)
kataloga_puse.grid(
    row=0,
    column=1,
    sticky="nsew"
)

kataloga_puse.grid_rowconfigure(2, weight=1)
kataloga_puse.grid_columnconfigure(0, weight=1)


# Kataloga virsraksts

kataloga_virsraksts = izveidot_rami(
    kataloga_puse,
    "surface"
)
kataloga_virsraksts.pack(
    fill=tk.X,
    padx=18,
    pady=(18, 12)
)

izveidot_tekstu(
    kataloga_virsraksts,
    "Mans katalogs",
    "text",
    font=("Arial", 15, "bold")
).pack(side=tk.LEFT)

ierakstu_skaits = izveidot_tekstu(
    kataloga_virsraksts,
    "0 ieraksti",
    "secondary"
)
ierakstu_skaits.pack(side=tk.RIGHT)


# Meklēšana

meklesanas_ramis = izveidot_rami(
    kataloga_puse,
    "surface"
)
meklesanas_ramis.pack(
    fill=tk.X,
    padx=18,
    pady=(0, 10)
)

izveidot_tekstu(
    meklesanas_ramis,
    "Meklēt nosaukumu, tipu vai žanru",
    "secondary"
).pack(anchor="w")

meklešanas_ievade = izveidot_ievadi(meklesanas_ramis)
meklešanas_ievade.pack(fill=tk.X, pady=(5, 5), ipady=7)
meklešanas_ievade.bind(
    "<KeyRelease>",
    lambda event: atjaunot_sarakstu()
)


# Favorītu filtrs

favoritu_filtrs = tk.BooleanVar(value=False)

favoritu_filtra_poga = tk.Checkbutton(
    meklesanas_ramis,
    text="Rādīt tikai favorītus",
    variable=favoritu_filtrs,
    command=mainit_favoritu_filtru,
    font=("Arial", 9),
    bd=0,
    highlightthickness=0,
    anchor="w"
)
registret_stilu(favoritu_filtra_poga, "check")
favoritu_filtra_poga.pack(anchor="w", pady=(2, 5))


# Ierakstu saraksts

saraksta_ramis = izveidot_rami(
    kataloga_puse,
    "surface"
)
saraksta_ramis.pack(
    fill=tk.BOTH,
    expand=True,
    padx=18,
    pady=(0, 10)
)

saraksta_ramis.grid_rowconfigure(0, weight=1)
saraksta_ramis.grid_columnconfigure(0, weight=1)

saraksts = izveidot_sarakstu(
    saraksta_ramis,
    selectmode=tk.SINGLE,
    activestyle="none",
    font=("Arial", 10)
)
saraksts.grid(
    row=0,
    column=0,
    sticky="nsew"
)

ritjosla = tk.Scrollbar(
    saraksta_ramis,
    orient=tk.VERTICAL,
    command=saraksts.yview
)
registret_stilu(ritjosla, "scroll")
ritjosla.grid(row=0, column=1, sticky="ns")

saraksts.configure(yscrollcommand=ritjosla.set)

saraksts.bind("<Double-Button-1>", ieladet_redigesanai)

saraksts.bind("<Button-1>", vilksanas_sakums)
saraksts.bind("<ButtonRelease-1>", vilksanas_beigas)


# =========================================================
# DARBĪBU POGAS
# =========================================================

darbibu_ramis = izveidot_rami(
    kataloga_puse,
    "surface"
)
darbibu_ramis.pack(
    fill=tk.X,
    padx=18,
    pady=(0, 18)
)

darbibu_ramis.grid_columnconfigure(0, weight=1)
darbibu_ramis.grid_columnconfigure(1, weight=1)

izveidot_pogu(
    darbibu_ramis,
    "Rediģēt",
    ieladet_redigesanai
).grid(row=0, column=0, sticky="ew", padx=(0, 5), pady=4)

izveidot_pogu(
    darbibu_ramis,
    "Dzēst",
    dzest_ierakstu,
    "danger"
).grid(row=0, column=1, sticky="ew", padx=(5, 0), pady=4)

izveidot_pogu(
    darbibu_ramis,
    "★ Favorīts",
    mainit_favoritu
).grid(row=1, column=0, sticky="ew", padx=(0, 5), pady=4)

izveidot_pogu(
    darbibu_ramis,
    "Statistika",
    radit_statistiku
).grid(row=1, column=1, sticky="ew", padx=(5, 0), pady=4)

izveidot_pogu(
    darbibu_ramis,
    "Nejaušs ieteikums",
    nejauss_ieteikums
).grid(
    row=2,
    column=0,
    columnspan=2,
    sticky="ew",
    pady=(5, 0)
)


# =========================================================
# PROGRAMMAS PALAIŠANA
# =========================================================

ieladet_datus()
atjaunot_zanrus()
atjaunot_sarakstu()
pielietot_stilu()

root.mainloop()
