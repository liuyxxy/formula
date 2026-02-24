from tabulate import tabulate
from dmgformula import calc_base_dmg, calc_crit_and_expected_dmg

scaling = 2.4048  # lvl 10 skill
res_debuff = 0.55  # durin res shred (35) + geo resonance (20)

cases = [
    {
        "name": "cinnabar_def",
        "stat": 2758.5,
        "dmg_bonus": 0.288 + 0.386 + 0.2 + 0.25 * 2,
        "additive_dmg": 2206.8,
        "crit_rate": 69.2 / 100,
        "crit_dmg": 129.3 / 100,
    },
    {
        "name": "cinnabar_geo",
        "stat": 2573.4,
        "dmg_bonus": 0.754 + 0.36 + 0.2 + 0.25 * 2,
        "additive_dmg": 2058.7,
        "crit_rate": 55.9 / 100,
        "crit_dmg": 116.0 / 100,
    },
    {
        "name": "uraku_def",
        "stat": 2546.5,
        "dmg_bonus": 0.288 + 0.357 + 0.24 * 2 + 0.2 + 0.25 * 2,
        "crit_rate": 69.2 / 100,
        "crit_dmg": 191 / 100,
    },
    {
        "name": "uraku_geo",
        "stat": 2144.3,
        "dmg_bonus": 0.754 + 0.300 + 0.24 * 2 + 0.2 + 0.25 * 2,
        "crit_rate": 69.2 / 100,
        "crit_dmg": 177.8 / 100,
    },
    {
        "name": "pps_def",
        "stat": 3018.9,
        "dmg_bonus": 0.73 + 0.42 + 0.2 + 0.25 * 2,
        "crit_rate": 69.2 / 100,
        "crit_dmg": 129.3 / 100,
    },
    {
        "name": "pps_geo",
        "stat": 2779.5,
        "dmg_bonus": 1.176 + 0.389 + 0.2 + 0.25 * 2,
        "crit_rate": 59.2 / 100,
        "crit_dmg": 116 / 100,
    },
    {
        "name": "flute_def", 
        "stat": 2758.5,
        "dmg_bonus": 0.288 + 0.386 + 0.2 + 0.25 * 2,
        "crit_rate": 69.2 / 100,
        "crit_dmg": 129.3 / 100,
    },
    {
        "name": "flute_geo", 
        "stat": 2573.4,
        "dmg_bonus": 0.754 + 0.36 + 0.2 + 0.25 * 2,
        "crit_rate": 55.9 / 100,
        "crit_dmg": 116 / 100,
    },
]

results = {}

for case in cases:
    kwargs = {
        "stat": case["stat"],
        "scaling": scaling,
        "dmg_bonus": case["dmg_bonus"],
        "res_debuff": res_debuff,
    }
    if "additive_dmg" in case:
        kwargs["additive_base_dmg"] = case["additive_dmg"]

    base_dmg = calc_base_dmg(**kwargs)

    crit, expected = calc_crit_and_expected_dmg(
        base_dmg, case["crit_rate"], case["crit_dmg"]
    )
    results[case["name"]] = {"base": base_dmg, "crit": crit, "expected": expected}

data = [
    [
        "Weapon",
        "Goblet",
        "Avg Damage Per Skill",
        "Percentage of Base\n(cinnabar with geo goblet)",
    ]
]

base_expected = results["cinnabar_geo"]["expected"]  # reference for percentage
case_info = {
    "cinnabar_geo": {"Weapon": "Cinnabar", "Goblet": "GEO"},
    "cinnabar_def": {"Weapon": "Cinnabar", "Goblet": "DEF"},
    "uraku_geo": {"Weapon": "Uraku", "Goblet": "GEO"},
    "uraku_def": {"Weapon": "Uraku", "Goblet": "DEF"},
    "pps_geo": {"Weapon": "PPS", "Goblet": "GEO"},
    "pps_def": {"Weapon": "PPS", "Goblet": "DEF"},
    "flute_geo": {"Weapon": "Flute", "Goblet": "GEO"},
    "flute_def": {"Weapon": "Flute", "Goblet": "DEF"},
}

for name, info in case_info.items():
    expected = results[name]["expected"]
    data.append(
        [
            info["Weapon"],
            info["Goblet"],
            round(expected),
            f"{expected / base_expected:.0%}",
        ]
    )
    
def get_results():
    return results

# Print the table with tabulate
# print(tabulate(data[1:], headers=data[0], tablefmt="grid"))
