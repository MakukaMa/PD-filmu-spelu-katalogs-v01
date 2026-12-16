# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import messagebox  # Nepieciešams uznirstošajiem kļūdu, brīdinājuma un veiksmes logiem

# Galvenais datu saraksts: katrs elements ir vārdnīca (dict) ar viena ieraksta laukiem.
# Programma strādā tikai ar funkcijām (def), bez klases (class), kā prasīts uzdevumā.
katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"}
]

# PIEVIENOTS: Glabā rediģējamā ieraksta indeksu sarakstā 'katalogs'.
# None nozīmē, ka pašlaik tiek pievienots jauns ieraksts; skaitlis (0, 1, ...) nozīmē, ka tiek rediģēts konkrēts ieraksts.
redigejamais_indekss = None


def validet_datus(nosaukums, zanrs, vertejums_teksts, tips, statuss):
    """
    Validē visus lietotāja ievadītos datus (gan pievienojot jaunu, gan saglabājot rediģētu ierakstu).
    Ja kāda pārbaude neizdodas:
      1) parāda skaidru kļūdas ziņojumu ar messagebox.showerror(...),
      2) atgriež None, lai izsaucējfunkcija zinātu, ka datus nedrīkst saglabāt.
    Ja viss ir kārtībā:
      - atgriež sakārtotu vārdnīcu ar attīrītiem tekstiem un skaitlisku vērtējumu (int).
    """
    # Noņem liekās atstarpes sākumā un beigās (piemēram, "  Dune  " -> "Dune", bet "   " -> "").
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

    # Mēģinām pārveidot tekstu par veselu skaitli (int) un noķeram ValueError, lai programma neapstātos.
    try:
        vertejums = int(vertejums_tirs)
    except ValueError:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt veselam skaitlim no 0 līdz 10 (piemēram, 8), nevis tekstam!")
        return None

    # Pārbaudām skaitliskās robežas — atļauti tikai skaitļi no 0 līdz 10 ieskaitot.
    if vertejums < 0 or vertejums > 10:
        messagebox.showerror("Kļūda", "Vērtējumam jābūt robežās no 0 līdz 10!")
        return None

    # Visas pārbaudes izietas — atgriežam gatavu vārdnīcu.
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
    Izsaucama startā, pēc jauna ieraksta pievienošanas, pēc rediģēšanas un pēc dzēšanas.
    """
    # Izdzēš visus iepriekšējos elementus no Listbox, lai nerastos dublikāti.
    saraksta_logs.delete(0, tk.END)

    # enumerate(..., start=1) piešķir katram ierakstam kārtas numuru, sākot ar 1.
    for nr, ieraksts in enumerate(katalogs, start=1):
        teksts = (
            f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) | "
            f"Žanrs: {ieraksts['zanrs']} | "
            f"Vērtējums: {ieraksts['vertejums']}/10 | "
            f"Statuss: {ieraksts['statuss']}"
        )
        saraksta_logs.insert(tk.END, teksts)


# PIEVIENOTS: Atsevišķa palīgfunkcija ievades lauku notīrīšanai un rediģēšanas režīma atiestatīšanai.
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

    # Atgriež galvenās pogas tekstu un krāsu uz pievienošanas režīmu, un paslēpj "Atcelt" pogu.
    pievienot_poga.config(text="Pievienot", bg="#2563eb")
    atcelt_poga.grid_remove()


# PIEVIENOTS: Ielādē sarakstā atzīmētā ieraksta datus ievades laukos, lai lietotājs varētu tos labot.
def sakt_redigesanu():
    """
    Sagatavo sarakstā izvēlēto ierakstu rediģēšanai:
      1) pārbauda, vai Listbox ir atzīmēts kāds elements,
      2) ieliek esošā ieraksta datus ievades laukos un OptionMenu izvēlnēs,
      3) saglabā rediģējamā ieraksta indeksu un pārslēdz pogu uz "Saglabāt izmaiņas".
    """
    global redigejamais_indekss

    izveletie = saraksta_logs.curselection()
    if not izveletie:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā uzklikšķini uz ieraksta, kuru vēlies rediģēt!")
        return

    indekss = izveletie[0]
    ieraksts = katalogs[indekss]
    redigejamais_indekss = indekss

    # Aizpildām laukus ar pašreizējām ieraksta vērtībām, lai lietotājam būtu ērti tās pamainīt.
    ievade_nosaukums.delete(0, tk.END)
    ievade_nosaukums.insert(0, ieraksts["nosaukums"])

    tips_var.set(ieraksts["tips"])

    ievade_zanrs.delete(0, tk.END)
    ievade_zanrs.insert(0, ieraksts["zanrs"])

    ievade_vertejums.delete(0, tk.END)
    ievade_vertejums.insert(0, str(ieraksts["vertejums"]))

    statuss_var.set(ieraksts["statuss"])

    # Pārslēdzam pogu uz saglabāšanas režīmu un parādam "Atcelt" pogu.
    pievienot_poga.config(text="Saglabāt izmaiņas", bg="#16a34a")
    atcelt_poga.grid()


def pievienot_ierakstu():
    """
    Apstrādā galvenās formas pogas klikšķi:
      1) nolasa vērtības no ievades laukiem un OptionMenu izvēlnēm,
      2) validē tās ar validet_datus(),
      3) ja redigejamais_indekss is None -> pievieno jaunu ierakstu sarakstam 'katalogs',
         ja redigejamais_indekss nav None -> atjaunina esošo ierakstu konkrētajā indeksā,
      4) notīra laukus, atjauno sarakstu un parāda paziņojumu.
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

    # PIEVIENOTS: Izšķir, vai tiek saglabāts labojums esošam elementam, vai pievienots jauns elements.
    if redigejamais_indekss is not None:
        katalogs[redigejamais_indekss] = apstradats_ieraksts
        notirit_formas_rezimu()
        atjaunot_sarakstu()
        messagebox.showinfo("Atjaunināts", "Ieraksts veiksmīgi rediģēts!")
    else:
        katalogs.append(apstradats_ieraksts)
        notirit_formas_rezimu()
        atjaunot_sarakstu()
        messagebox.showinfo("Veiksmīgi", "Ieraksts pievienots katalogam!")


def dzest_ierakstu():
    """
    Dzēš lietotāja atzīmēto ierakstu no saraksta:
      1) pārbauda, vai Listbox sarakstā ir atzīmēts kāds elements (curselection()),
      2) ja nekas nav atzīmēts, parāda brīdinājuma logu un neko nedzēš,
      3) ja elements ir atzīmēts, paņem tā indeksu, izņem no 'katalogs' ar .pop(indekss),
         atjauno sarakstu un parāda paziņojumu.
    """
    izveletie = saraksta_logs.curselection()

    if not izveletie:
        messagebox.showwarning("Brīdinājums", "Vispirms sarakstā uzklikšķini uz ieraksta, kuru vēlies dzēst!")
        return

    indekss = izveletie[0]
    dzestais_ieraksts = katalogs.pop(indekss)

    # Ja dzēstais ieraksts tieši tajā brīdī bija atvērts rediģēšanai, atiestatām formu uz parastu režīmu.
    if redigejamais_indekss == indekss:
        notirit_formas_rezimu()
    elif redigejamais_indekss is not None and indekss < redigejamais_indekss:
        # Ja izdzēsts ieraksts pirms rediģējamā, samazinām indeksu par 1, lai tas rādītu uz to pašu ierakstu.
        redigejamais_indekss -= 1

    atjaunot_sarakstu()
    messagebox.showinfo("Dzēsts", f"Ieraksts '{dzestais_ieraksts['nosaukums']}' tika dzēsts no kataloga.")


# --- Galvenā loga un krāsu iestatījumi ---
logs = tk.Tk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("580x570")  # Pietiekams augstums visiem blokiem un darbību pogām
logs.configure(bg="#f0f4f8")  # Gaišs fons galvenajam logam

# 1. bloks: Virsraksta Frame ar .grid().
virsraksta_frame = tk.Frame(logs, bg="#1e3a5f", padx=10, pady=8)
virsraksta_frame.grid(row=0, column=0, sticky="ew")
tk.Label(
    virsraksta_frame,
    text="Mans katalogs",
    bg="#1e3a5f",
    fg="white",
    font=("Arial", 13, "bold")
).grid(row=0, column=0)

# 2. bloks: Saraksta Frame ar .grid(), kurā atrodas Listbox un pogas rediģēšanai / dzēšanai.
saraksta_frame = tk.Frame(logs, bg="#f0f4f8", padx=10, pady=6)
saraksta_frame.grid(row=1, column=0, sticky="ew")
saraksta_logs = tk.Listbox(saraksta_frame, width=72, height=10, bg="white", fg="#111827")
saraksta_logs.grid(row=0, column=0, columnspan=2)

# PIEVIENOTS: Atsevišķs apakšbloks saraksta darbību pogām ("Rediģēt izvēlēto" un "Dzēst izvēlēto")
saraksta_pogas_frame = tk.Frame(saraksta_frame, bg="#f0f4f8")
saraksta_pogas_frame.grid(row=1, column=0, columnspan=2, sticky="e", pady=(6, 0))

tk.Button(
    saraksta_pogas_frame,
    text="Rediģēt izvēlēto",
    command=sakt_redigesanu,
    bg="#d97706",  # Dzintara/oranža krāsa rediģēšanas darbībai
    fg="white",
    padx=10,
    pady=4
).grid(row=0, column=0, padx=(0, 6))

tk.Button(
    saraksta_pogas_frame,
    text="Dzēst izvēlēto",
    command=dzest_ierakstu,
    bg="#dc2626",  # Sarkana krāsa dzēšanas darbībai
    fg="white",
    padx=10,
    pady=4
).grid(row=0, column=1)

# 3. bloks: Ievades lauku Frame ar .grid() režģi.
ievades_frame = tk.Frame(logs, bg="#e2e8f0", padx=10, pady=10)
ievades_frame.grid(row=2, column=0, padx=10, pady=6, sticky="ew")

# Nosaukuma ievades lauks (0. rinda)
tk.Label(ievades_frame, text="Nosaukums:", bg="#e2e8f0").grid(row=0, column=0, sticky="w", pady=3)
ievade_nosaukums = tk.Entry(ievades_frame, width=30, bg="white")
ievade_nosaukums.grid(row=0, column=1, padx=6, pady=3)

# Tipa izvēlne OptionMenu: ļauj izvēlēties tikai "Filma" vai "Spēle" (1. rinda)
tk.Label(ievades_frame, text="Tips (Filma/Spēle):", bg="#e2e8f0").grid(row=1, column=0, sticky="w", pady=3)
tips_var = tk.StringVar(value="Filma")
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
statuss_var = tk.StringVar(value="Pabeigts")
statuss_izvelne = tk.OptionMenu(ievades_frame, statuss_var, "Pabeigts", "Plānots")
statuss_izvelne.config(bg="white")
statuss_izvelne.grid(row=4, column=1, sticky="w", padx=6, pady=3)

# PIEVIENOTS: Pogu rinda formas apakšā — "Pievienot" (rediģēšanas laikā kļūst par "Saglabāt izmaiņas") un "Atcelt"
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
atcelt_poga.grid_remove()  # Sākotnēji paslēpta, parādās tikai rediģēšanas režīmā

# Sākotnējā saraksta aizpildīšana un galvenā GUI cikla palaišana.
atjaunot_sarakstu()
logs.mainloop()