# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import json  # Ļauj saglabāt un ielādēt sarakstu JSON failā, lai dati nepazustu pēc aizvēršanas
import os  # Ļauj pārbaudīt, vai saglabātais fails jau eksistē uz datora
import tkinter as tk
from tkinter import messagebox  # Nepieciešams uznirstošajiem kļūdu, brīdinājuma, jautājuma un veiksmes logiem

# Faila nosaukums, kurā tiks glabāts saraksts starp programmas palaišanas reizēm.
DATU_FAILS = "katalogs_dati.json"

# Sākotnējais noklusējuma saraksts, pie kura var atgriezties, restartējot sarakstu.
SAKOTNEJAIS_KATALOGS = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]


def saglabat_faila():
    """
    Saglabā 'katalogs' sarakstu failā DATU_FAILS (JSON formātā),
    lai dati saglabātos arī pēc programmas apstādināšanas vai loga aizvēršanas.
    """
    try:
        with open(DATU_FAILS, "w", encoding="utf-8") as fails:
            json.dump(katalogs, fails, ensure_ascii=False, indent=4)
    except OSError as kluda:
        messagebox.showerror("Saglabāšanas kļūda", f"Neizdevās saglabāt datus failā:\n{kluda}")


def ieladet_no_faila():
    """
    Ielādē sarakstu no DATU_FAILS, ja fails pastāv un ir derīgs JSON.
    Ja fails vēl neeksistē, atgriež noklusējuma saraksta kopiju.
    Ja fails ir bojāts, parāda brīdinājumu un atgriež noklusējuma saraksta kopiju, lai programma neapstātos.
    """
    if not os.path.exists(DATU_FAILS):
        return [ieraksts.copy() for ieraksts in SAKOTNEJAIS_KATALOGS]

    try:
        with open(DATU_FAILS, "r", encoding="utf-8") as fails:
            ieladetie_dati = json.load(fails)
        if isinstance(ieladetie_dati, list):
            return ieladetie_dati
    except (OSError, json.JSONDecodeError):
        messagebox.showwarning(
            "Brīdinājums",
            "Saglabāto datu failu neizdevās nolasīt. Tiek ielādēts sākotnējais saraksts."
        )

    return [ieraksts.copy() for ieraksts in SAKOTNEJAIS_KATALOGS]


# Galvenais datu saraksts: sākumā tiek ielādēts no faila (ja tāds jau ir).
katalogs = ieladet_no_faila()

# Glabā rediģējamā ieraksta indeksu sarakstā 'katalogs' (None = pievienošanas režīms).
redigejamais_indekss = None

# PIEVIENOTS: Glabā iepriekšējos loga izmērus, lai zinātu, kad logs tiek paplašināts/mainīts.
ieprieksejais_platums = None
ieprieksejais_augstums = None
centresanas_atlikums = None


# PIEVIENOTS: Aprēķina ekrāna centru un novieto galveno logu pa vidu.
def centret_logu():
    """
    Novieto galveno logu 'logs' ekrāna centrā atbilstoši tā pašreizējam platumam un augstumam.
    """
    global ieprieksejais_platums, ieprieksejais_augstums

    logs.update_idletasks()
    platums = logs.winfo_width()
    augstums = logs.winfo_height()

    # Ja pirms pilnas renderēšanas winfo_width()/winfo_height() vēl ir 1, izmantojam noklusējuma izmērus.
    if platums <= 1:
        platums = 620
    if augstums <= 1:
        augstums = 600

    ekrana_platums = logs.winfo_screenwidth()
    ekrana_augstums = logs.winfo_screenheight()

    x = max(0, (ekrana_platums - platums) // 2)
    y = max(0, (ekrana_augstums - augstums) // 2)

    ieprieksejais_platums = platums
    ieprieksejais_augstums = augstums
    logs.geometry(f"{platums}x{augstums}+{x}+{y}")


# PIEVIENOTS: Reagē uz loga izmēra maiņu (paplašināšanu/sašaurināšanu) un uztur to centrētu.
def apstradat_loga_izmeru(event):
    """
    Kad galvenais logs tiek paplašināts vai mainīts tā izmērs,
    pārcentrē logu ekrānā ar īsu aizkavi (.after), lai nesabojātu lietotāja vilkšanu.
    """
    global centresanas_atlikums

    # Reagējam tikai uz paša galvenā loga 'logs' izmēra izmaiņām.
    if event.widget is not logs:
        return

    if (
        event.width == ieprieksejais_platums
        and event.height == ieprieksejais_augstums
    ):
        return

    # Atceļam iepriekšējo plānoto pārcentrēšanu, ja izmērs vēl turpina mainīties.
    if centresanas_atlikums is not None:
        logs.after_cancel(centresanas_atlikums)

    centresanas_atlikums = logs.after(80, centret_logu)


def validet_datus(nosaukums, zanrs, vertejums_teksts, tips, statuss):
    """
    Validē visus lietotāja ievadītos datus (gan pievienojot jaunu, gan saglabājot rediģētu ierakstu).
    Ja kāda pārbaude neizdodas:
      1) parāda skaidru kļūdas ziņojumu ar messagebox.showerror(...),
      2) atgriež None, lai izsaucējfunkcija zinātu, ka datus nedrīkst saglabāt.
    Ja viss ir kārtībā:
      - atgriež sakārtotu vārdnīcu ar attīrītiem tekstiem un skaitlisku vērtējumu (int).
    """
    nosaukums_tirs = nosaukums.strip()
    zanrs_tirs = zanrs.strip()
    vertejums_tirs = vertejums_teksts.strip()

    # 1. Pārbaude: tukši teksta lauki vai tikai atstarpes.
    if nosaukums_tirs == "" or zanrs_tirs == "":
        messagebox.showerror("Kļūda", "Nosaukums un žanrs nedrīkst būt tukši vai saturēt tikai atstarpes!")
        return None

    # 3. Pārbaude: atļautās vērtības laukiem "Tips" un "Statuss".
    if tips not in ["Filma", "Spēle"] or statuss not in ["Pabeigts", "Plānots"]:
        messagebox.showerror("Kļūda", "Nepareiza izvēle laukā Tips vai Statuss!")
        return None

    # 2. Pārbaude: vērtējuma tips un robežas (0..10).
    if vertejums_tirs == "":
        messagebox.showerror("Kļūda", "Vērtējuma lauks nedrīkst būt tukšs! Ievadi veselu skaitli no 0 līdz 10.")
        return None

    try:
        vertejums = int(vertejums_tirs)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10 (piemēram, 8), nevis tekstam!")
        return None

    if vertejums < 0 or vertejums > 10:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 0 līdz 10!")
        return None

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
    """
    saraksta_logs.delete(0, tk.END)

    for nr, ieraksts in enumerate(katalogs, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"Žanrs: {ieraksts['zanrs']} | "
            f"Vērtējums: {ieraksts['vertejums']}/10 | "
            f"Statuss: {ieraksts['statuss']}"
        )
        saraksta_logs.insert(tk.END, teksts)


def notirit_formas_rezimu():
    """
    Notīra ievades laukus, atiestata OptionMenu izvēlnes un atgriež formu
    parastajā "pievienošanas" režīmā (redigejamais_indekss = None).
    """
    global redigejamais_indekss
    redigejamais_indekss = None

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    statuss_var.set("Pabeigts")

    pievienot_poga.config(text="Pievienot", bg="#2563eb")
    atcelt_poga.grid_remove()


def sakt_redigesanu():
    """
    Sagatavo sarakstā izvēlēto ierakstu rediģēšanai, ielādējot tā datus ievades laukos.
    """
    global redigejamais_indekss

    izveletie = saraksta_logs.curselection()
    if not izveletie:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā uzklikšķini uz ieraksta, kuru vēlies rediģēt!")
        return

    indekss = izveletie[0]
    ieraksts = katalogs[indekss]
    redigejamais_indekss = indekss

    ievade_nosaukums.delete(0, tk.END)
    ievade_nosaukums.insert(0, ieraksts["nosaukums"])

    tips_var.set(ieraksts["tips"])

    ievade_zanrs.delete(0, tk.END)
    ievade_zanrs.insert(0, ieraksts["zanrs"])

    ievade_vertejums.delete(0, tk.END)
    ievade_vertejums.insert(0, str(ieraksts["vertejums"]))

    statuss_var.set(ieraksts["statuss"])

    pievienot_poga.config(text="Saglabāt izmaiņas", bg="#16a34a")
    atcelt_poga.grid()


def pievienot_ierakstu():
    """
    Validē ievadi, pievieno jaunu ierakstu vai saglabā rediģēto ierakstu,
    atjauno sarakstu un saglabā izmaiņas JSON failā.
    """
    global redigejamais_indekss

    n = ievade_nosaukums.get()
    t = tips_var.get()
    z = ievade_zanrs.get()
    v_teksts = ievade_vertejums.get()
    s = statuss_var.get()

    apstradats_ieraksts = validet_datus(n, z, v_teksts, t, s)
    if apstradats_ieraksts is None:
        return

    if redigejamais_indekss is not None:
        katalogs[redigejamais_indekss] = apstradats_ieraksts
        notirit_formas_rezimu()
        atjaunot_sarakstu()
        saglabat_faila()
        messagebox.showinfo("Atjaunināts", "Ieraksts veiksmīgi rediģēts un saglabāts!")
    else:
        katalogs.append(apstradats_ieraksts)
        notirit_formas_rezimu()
        atjaunot_sarakstu()
        saglabat_faila()
        messagebox.showinfo("Veiksmīgi", "Ieraksts pievienots un saglabāts!")


def dzest_ierakstu():
    """
    Dzēš sarakstā atzīmēto ierakstu, atjauno sarakstu un saglabā izmaiņas JSON failā.
    """
    global redigejamais_indekss

    izveletie = saraksta_logs.curselection()
    if not izveletie:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā uzklikšķini uz ieraksta, kuru vēlies dzēst!")
        return

    indekss = izveletie[0]
    dzestais_ieraksts = katalogs.pop(indekss)

    if redigejamais_indekss == indekss:
        notirit_formas_rezimu()
    elif redigejamais_indekss is not None and indekss < redigejamais_indekss:
        redigejamais_indekss -= 1

    atjaunot_sarakstu()
    saglabat_faila()
    messagebox.showinfo("Dzēsts", f"Ieraksts '{dzestais_ieraksts['nosaukums']}' tika dzēsts.")


def restartet_sarakstu():
    """
    Pēc lietotāja apstiprinājuma atiestata 'katalogs' uz SAKOTNEJAIS_KATALOGS,
    notīra rediģēšanas formu, atjauno sarakstu ekrānā un saglabā atjaunoto sarakstu failā.
    """
    apstiprinats = messagebox.askyesno(
        "Restartēt sarakstu",
        "Vai tiešām vēlies restartēt sarakstu uz sākotnējo?\nVisi papildus pievienotie un labotie ieraksti tiks atiestatīti."
    )
    if not apstiprinats:
        return

    global katalogs
    katalogs = [ieraksts.copy() for ieraksts in SAKOTNEJAIS_KATALOGS]
    notirit_formas_rezimu()
    atjaunot_sarakstu()
    saglabat_faila()
    messagebox.showinfo("Restartēts", "Saraksts ir restartēts uz sākotnējo!")


def aizvert_logu():
    """
    Saglabā sarakstu failā un aizver galveno Tkinter logu.
    """
    saglabat_faila()
    logs.destroy()


# --- Galvenā loga un krāsu iestatījumi ---
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("620x600")
logs.minsize(560, 540)
logs.configure(bg="#f0f4f8")

# PIEVIENOTS: Ļauj kolonnai 0 un saraksta rindai (row=1) izplesties, kad logs tiek paplašināts.
logs.columnconfigure(0, weight=1)
logs.rowconfigure(1, weight=1)

# Piesaista aizvert_logu() gadījumam, kad lietotājs aizver logu ar 'X' pogu.
logs.protocol("WM_DELETE_WINDOW", aizvert_logu)

# PIEVIENOTS: Piesaista <Configure> notikumu, lai paplašinot logu tas paliktu pa vidu.
logs.bind("<Configure>", apstradat_loga_izmeru)

# 1. bloks: Virsraksta Frame ar .grid().
virsraksta_frame = tk.Frame(logs, bg="#1e3a5f", padx=10, pady=8)
virsraksta_frame.grid(row=0, column=0, sticky="ew")
virsraksta_frame.columnconfigure(0, weight=1)
tk.Label(
    virsraksta_frame,
    text="Mans katalogs",
    bg="#1e3a5f",
    fg="white",
    font=("Arial", 13, "bold")
).grid(row=0, column=0, sticky="w")

# 2. bloks: Saraksta Frame ar .grid(), kurā atrodas Listbox un darbību pogas.
saraksta_frame = tk.Frame(logs, bg="#f0f4f8", padx=10, pady=6)
saraksta_frame.grid(row=1, column=0, sticky="nsew")
saraksta_frame.columnconfigure(0, weight=1)
saraksta_frame.rowconfigure(0, weight=1)

saraksta_logs = tk.Listbox(saraksta_frame, width=72, height=10, bg="white", fg="#111827")
saraksta_logs.grid(row=0, column=0, columnspan=2, sticky="nsew")

# Pogu rinda zem saraksta — "Restartēt sarakstu", "Rediģēt izvēlēto" un "Dzēst izvēlēto".
saraksta_pogas_frame = tk.Frame(saraksta_frame, bg="#f0f4f8")
saraksta_pogas_frame.grid(row=1, column=0, columnspan=2, sticky="e", pady=(6, 0))

tk.Button(
    saraksta_pogas_frame,
    text="Restartēt sarakstu",
    command=restartet_sarakstu,
    bg="#475569",
    fg="white",
    padx=10,
    pady=4
).grid(row=0, column=0, padx=(0, 6))

tk.Button(
    saraksta_pogas_frame,
    text="Rediģēt izvēlēto",
    command=sakt_redigesanu,
    bg="#d97706",
    fg="white",
    padx=10,
    pady=4
).grid(row=0, column=1, padx=(0, 6))

tk.Button(
    saraksta_pogas_frame,
    text="Dzēst izvēlēto",
    command=dzest_ierakstu,
    bg="#dc2626",
    fg="white",
    padx=10,
    pady=4
).grid(row=0, column=2)

# 3. bloks: Ievades lauku Frame ar .grid() režģi.
ievades_frame = tk.Frame(logs, bg="#e2e8f0", padx=10, pady=10)
ievades_frame.grid(row=2, column=0, padx=10, pady=6, sticky="ew")
ievades_frame.columnconfigure(1, weight=1)

# Nosaukuma ievades lauks (0. rinda)
tk.Label(ievades_frame, text="Nosaukums:", bg="#e2e8f0").grid(row=0, column=0, sticky="w", pady=3)
ievade_nosaukums = tk.Entry(ievades_frame, width=30, bg="white")
ievade_nosaukums.grid(row=0, column=1, sticky="ew", padx=6, pady=3)

# Tipa izvēlne OptionMenu: ļauj izvēlēties tikai "Filma" vai "Spēle" (1. rinda)
tk.Label(ievades_frame, text="Tips (Filma/Spēle):", bg="#e2e8f0").grid(row=1, column=0, sticky="w", pady=3)
tips_var = tk.StringVar(value="Filma")
izvelne = tk.OptionMenu(ievades_frame, tips_var, "Filma", "Spēle")
izvelne.config(bg="white")
izvelne.grid(row=1, column=1, sticky="w", padx=6, pady=3)

# Žanra ievades lauks (2. rinda)
tk.Label(ievades_frame, text="Žanrs:", bg="#e2e8f0").grid(row=2, column=0, sticky="w", pady=3)
ievade_zanrs = tk.Entry(ievades_frame, width=30, bg="white")
ievade_zanrs.grid(row=2, column=1, sticky="ew", padx=6, pady=3)

# Vērtējuma ievades lauks (3. rinda) — paredzēts veselam skaitlim 0..10
tk.Label(ievades_frame, text="Vērtējums (0-10):", bg="#e2e8f0").grid(row=3, column=0, sticky="w", pady=3)
ievade_vertejums = tk.Entry(ievades_frame, width=12, bg="white")
ievade_vertejums.grid(row=3, column=1, sticky="w", padx=6, pady=3)

# Statusa izvēlne OptionMenu: novērš pareizrakstības kļūdas starp "Pabeigts" un "Plānots" (4. rinda)
tk.Label(ievades_frame, text="Statuss (Pabeigts/Plānots):", bg="#e2e8f0").grid(row=4, column=0, sticky="w", pady=3)
statuss_var = tk.StringVar(value="Pabeigts")
statuss_izvelne = tk.OptionMenu(ievades_frame, statuss_var, "Pabeigts", "Plānots")
statuss_izvelne.config(bg="white")
statuss_izvelne.grid(row=4, column=1, sticky="w", padx=6, pady=3)

# Pogu rinda formas apakšā — "Pievienot" (rediģēšanas laikā "Saglabāt izmaiņas") un "Atcelt"
darbibu_pogas_frame = tk.Frame(ievades_frame, bg="#e2e8f0")
darbibu_pogas_frame.grid(row=5, column=0, columnspan=2, pady=10)

pievienot_poga = tk.Button(
    darbibu_pogas_frame,
    text="Pievienot",
    command=pievienot_ierakstu,
    bg="#2563eb",
    fg="white",
    padx=12,
    pady=4
)
pievienot_poga.grid(row=0, column=0, padx=(0, 6))

atcelt_poga = tk.Button(
    darbibu_pogas_frame,
    text="Atcelt",
    command=notirit_formas_rezimu,
    bg="#64748b",
    fg="white",
    padx=10,
    pady=4
)
atcelt_poga.grid(row=0, column=1)
atcelt_poga.grid_remove()

# Sākotnējā saraksta aizpildīšana, loga centrēšana un galvenā GUI cikla palaišana.
atjaunot_sarakstu()
centret_logu()
logs.mainloop()