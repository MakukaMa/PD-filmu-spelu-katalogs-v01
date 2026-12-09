# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox  # Nepieciešams uznirstošajiem kļūdu un veiksmes logiem (messagebox.showerror / showinfo)

# Galvenais datu saraksts: katrs elements ir vārdnīca (dict) ar viena ieraksta laukiem.
# Programma strādā tikai ar funkcijām (def), bez klases (class), kā prasīts uzdevumā.
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]


def validet_datus(nosaukums, zanrs, vertejums_teksts, tips, statuss):
    """
    Validē visus lietotāja ievadītos datus pirms pievienošanas katalogam.
    Ja kāda pārbaude neizdodas:
      1) parāda skaidru kļūdas ziņojumu ar messagebox.showerror(...),
      2) atgriež None, lai pievienot_ierakstu() zinātu, ka ierakstu nedrīkst saglabāt.
    Ja viss ir kārtībā:
      - atgriež sakārtotu vārdnīcu ar attīrītiem tekstiem un skaitlisku vērtējumu (int).
    """
    # Noņem liekās atstarpes sākumā un beigās (piemēram, "  Dune  " -> "Dune", bet "   " -> "").
    nosaukums_tirs = nosaukums.strip()
    zanrs_tirs = zanrs.strip()
    vertejums_tirs = vertejums_teksts.strip()

    # 1. Pārbaude: tukši teksta lauki vai tikai atstarpes.
    # Ja lietotājs atstāj nosaukumu vai žanru tukšu vai ieraksta tikai atstarpes, ierakstu nepievieno.
    if nosaukums_tirs == "" or zanrs_tirs == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši vai saturēt tikai atstarpes!")
        return None

    # 3. Pārbaude: atļautās vērtības laukiem "Tips" un "Statuss".
    # Papildus OptionMenu izvēlnēm pārbaudām arī šeit kodā, lai vērtība vienmēr būtu tikai no atļautā saraksta.
    if tips not in ["Filma", "Spēle"] or statuss not in ["Pabeigts", "Plānots"]:
        messagebox.showerror("Kļūda", "Nepareiza izvēle laukā Tips vai Statuss!")
        return None

    # 2. Pārbaude: vērtējuma tips un robežas (0..10).
    # Vispirms pārbaudām, vai vērtējuma lauks nav tukšs (lai int("") neizmestu neapstrādātu kļūdu).
    if vertejums_tirs == "":
        messagebox.showerror("Kļūda", "Vērtējuma lauks nedrīkst būt tukšs! Ievadi veselu skaitli no 0 līdz 10.")
        return None

    # Mēģinām pārveidot tekstu par veselu skaitli (int).
    # Ja lietotājs ieraksta piemēram "labs" vai "8.5", Python izmet ValueError, kuru noķeram ar except,
    # lai programma neapstātos ("NEAVARĒ") un parādītu saprotamu kļūdas logu.
    try:
        vertejums = int(vertejums_tirs)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10 (piemēram, 8), nevis tekstam!")
        return None

    # Pārbaudām skaitliskās robežas — atļauti tikai skaitļi no 0 līdz 10 ieskaitot (piemēram, -5 un 15 tiek noraidīti).
    if vertejums < 0 or vertejums > 10:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 0 līdz 10!")
        return None

    # Visas pārbaudes izietas — atgriežam gatavu vārdnīcu pievienošanai sarakstā 'katalogs'.
    return {
        "nosaukums": nosaukums_tirs,
        "tips": tips,
        "zanrs": zanrs_tirs,
        "vertejums": vertejums,
        "statuss": statuss
    }


def atjaunot_sarakstu():
    """
    Pārzīmē Listbox sarakstu ekrānā atbilstoši aktuālajam 'katalogs' sarakstam.
    Izsaucama gan startā, gan pēc katra jauna ieraksta veiksmīgas pievienošanas.
    """
    # Izdzēš visus iepriekšējos elementus no Listbox, lai nerastos dublikāti.
    saraksta_logs.delete(0, tk.END)

    # enumerate(..., start=1) piešķir katram ierakstam kārtas numuru, sākot ar 1 (1., 2., 3., ...).
    # Rindā tiek attēlots kārtas numurs, nosaukums, tips, žanrs, vērtējums un statuss.
    for nr, ieraksts in enumerate(katalogs, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"Žanrs: {ieraksts['zanrs']} | "
            f"Vērtējums: {ieraksts['vertejums']}/10 | "
            f"Statuss: {ieraksts['statuss']}"
        )
        saraksta_logs.insert(tk.END, teksts)


def pievienot_ierakstu():
    """
    Apstrādā pogas "Pievienot" klikšķi:
      1) nolasa vērtības no ievades laukiem un OptionMenu izvēlnēm,
      2) izsauc validet_datus(), lai pārbaudītu korektumu,
      3) ja dati derīgi, pievieno ierakstu 'katalogs', notīra laukus, atjauno sarakstu un rāda paziņojumu.
    """
    # Nolasām ievadītās/izvēlētās vērtības no saskarnes elementiem.
    n = ievade_nosaukums.get()
    t = tips_var.get()
    z = ievade_zanrs.get()
    v_teksts = ievade_vertejums.get()
    s = statuss_var.get()

    # Validējam datus; ja atgriežas None, kļūdas ziņojums jau parādīts un pārtraucam darbību.
    jauns_ieraksts = validet_datus(n, z, v_teksts, t, s)
    if jauns_ieraksts is None:
        return

    # Pievienojam jauno ierakstu sarakstam atmiņā.
    katalogs.append(jauns_ieraksts)

    # Notīrām ievades laukus un atiestatām OptionMenu vērtības nākamajam ierakstam.
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")

    # Atjaunojam redzamo sarakstu un informējam lietotāju par veiksmīgu pievienošanu.
    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", "Ieraksts pievienots katalogam!")


# --- Galvenā loga un krāsu iestatījumi ---
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("580x530")  # Pietiekams platums un augstums, lai ietilptu visi bloki un teksta rindas
logs.configure(bg="#f0f4f8")  # Gaišs fons galvenajam logam

# 1. bloks: Virsraksta Frame ar .grid() (atdalīts no pārējiem blokiem, nevis vienā .pack() stabiņā).
virsraksta_frame = tk.Frame(logs, bg="#1e3a5f", padx=10, pady=8)
virsraksta_frame.grid(row=0, column=0, sticky="ew")
tk.Label(
    virsraksta_frame,
    text="Mans katalogs",
    bg="#1e3a5f",
    fg="white",
    font=("Arial", 13, "bold")
).grid(row=0, column=0)

# 2. bloks: Saraksta Frame ar .grid(), kurā atrodas Listbox ar visiem ierakstiem.
saraksta_frame = tk.Frame(logs, bg="#f0f4f8", padx=10, pady=6)
saraksta_frame.grid(row=1, column=0, sticky="ew")
saraksta_logs = tk.Listbox(saraksta_frame, width=72, height=10, bg="white", fg="#111827")
saraksta_logs.grid(row=0, column=0)

# 3. bloks: Ievades lauku Frame ar .grid() režģi (rindu un kolonnu sakārtojums).
ievades_frame = tk.Frame(logs, bg="#e2e8f0", padx=10, pady=10)
ievades_frame.grid(row=2, column=0, padx=10, pady=6, sticky="ew")

# Nosaukuma ievades lauks (0. rinda)
tk.Label(ievades_frame, text="Nosaukums:", bg="#e2e8f0").grid(row=0, column=0, sticky="w", pady=3)
ievade_nosaukums = tk.Entry(ievades_frame, width=30, bg="white")
ievade_nosaukums.grid(row=0, column=1, padx=6, pady=3)

# Tipa izvēlne OptionMenu: ļauj izvēlēties tikai "Filma" vai "Spēle" (1. rinda)
tk.Label(ievades_frame, text="Tips (Filma/Spēle):", bg="#e2e8f0").grid(row=1, column=0, sticky="w", pady=3)
tips_var = tk.StringVar(value="Filma")  # Noklusējuma vērtība
izvelne = tk.OptionMenu(ievades_frame, tips_var, "Filma", "Spēle")
izvelne.config(bg="white")
izvelne.grid(row=1, column=1, sticky="w", padx=6, pady=3)

# Žanra ievades lauks (2. rinda)
tk.Label(ievades_frame, text="Žanrs:", bg="#e2e8f0").grid(row=2, column=0, sticky="w", pady=3)
ievade_zanrs = tk.Entry(ievades_frame, width=30, bg="white")
ievade_zanrs.grid(row=2, column=1, padx=6, pady=3)

# Vērtējuma ievades lauks (3. rinda) — paredzēts veselam skaitlim 0..10
tk.Label(ievades_frame, text="Vērtējums (0-10):", bg="#e2e8f0").grid(row=3, column=0, sticky="w", pady=3)
ievade_vertejums = tk.Entry(ievades_frame, width=12, bg="white")
ievade_vertejums.grid(row=3, column=1, sticky="w", padx=6, pady=3)

# Statusa izvēlne OptionMenu: novērš pareizrakstības kļūdas starp "Pabeigts" un "Plānots" (4. rinda)
tk.Label(ievades_frame, text="Statuss (Pabeigts/Plānots):", bg="#e2e8f0").grid(row=4, column=0, sticky="w", pady=3)
statuss_var = tk.StringVar(value="Pabeigts")  # Noklusējuma vērtība
statuss_izvelne = tk.OptionMenu(ievades_frame, statuss_var, "Pabeigts", "Plānots")
statuss_izvelne.config(bg="white")
statuss_izvelne.grid(row=4, column=1, sticky="w", padx=6, pady=3)

# Poga "Pievienot", kas izsauc pievienot_ierakstu() (5. rinda, apvienotas 2 kolonnas)
tk.Button(
    ievades_frame,
    text="Pievienot",
    command=pievienot_ierakstu,
    bg="#2563eb",
    fg="white",
    padx=12,
    pady=4
).grid(row=5, column=0, columnspan=2, pady=10)

# Sākotnējā saraksta aizpildīšana pirms loga parādīšanas un galvenā GUI cikla palaišana.
atjaunot_sarakstu()
logs.mainloop()