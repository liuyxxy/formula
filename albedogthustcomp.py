from tabulate import tabulate
import albedo
import albedogt

results1 = albedo.get_results()
results2 = albedogt.get_results()

case_info = {
    "cinnabar_geo": ("Cinnabar", "GEO"),
    "cinnabar_def": ("Cinnabar", "DEF"),
    "uraku_geo": ("Uraku", "GEO"),
    "uraku_def": ("Uraku", "DEF"),
    "pps_geo": ("PPS", "GEO"),
    "pps_def": ("PPS", "DEF"),
    "flute_geo": ("Flute", "GEO"),
    "flute_def": ("Flute", "DEF"),
}

base1 = results1["cinnabar_geo"]["expected"]
base2 = results2["cinnabar_geo"]["expected"]

headers = [
    "Weapon", "Goblet",
    "Avg DMG (HUSK)", "% Base 1",
    "Avg DMG (GT)", "% Base 2",
]

data = []

for name, (weapon, goblet) in case_info.items():
    e1 = results1[name]["expected"]
    e2 = results2[name]["expected"]

    data.append([
        weapon,
        goblet,
        round(e1),
        f"{e1 / base1:.0%}",
        round(e2),
        f"{e2 / base2:.0%}",
    ])

print(tabulate(data, headers=headers, tablefmt="grid"))