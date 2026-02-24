from tabulate import tabulate
from dmgformula import calc_base_dmg, calc_crit_and_expected_dmg

base_def = 876.15
rot_length = 18
scaling = 2.4048  # lvl 10 skill
res_debuff = 0.55  # durin res shred (35) + geo resonance (20)

# 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18
#             no def buff
# xx  x   x   5.  6 <- pps. x means buffed
# xx. x.  4   5.  6.   7.    8.   9.    10.   x <- flute. x means unbuffed.

# if skill gets broken:
# lag of 2s for pps buff to drop. 4 hits of silver isotoma that gets buffed. in 18s rot there are 10 hits of isotoma. 4 hits gets buffed, 6 hits dont
# for flute, 15s def buff. only gets it after 8s. 3 hits are not buffed. 7 hits buffed.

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
        "stat": 2639.3,
        "dmg_bonus": 0.965 + 0.37 + 0.2 + 0.25 * 2,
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
        "stat": 2464.8,
        "dmg_bonus": 0.754 + 0.345 + 0.2 + 0.25 * 2,
        "crit_rate": 59.2 / 100,
        "crit_dmg": 122.7 / 100,
    },
]

results = {}

for case in cases:
    if case["name"] == "flute_geo" or case["name"] == "flute_def":
        if case["name"] == "flute_geo":
            unbuffed_kwargs = {
                "stat": case["stat"],
                "scaling": scaling,
                "dmg_bonus": case["dmg_bonus"] + 0.42 - 0.381,
                "res_debuff": res_debuff,
            }
        else:
            unbuffed_kwargs = {
                "stat": case["stat"],
                "scaling": scaling,
                "dmg_bonus": case["dmg_bonus"],
                "res_debuff": res_debuff,
            }

        buffed_kwargs = {
            "stat": case["stat"] + base_def * 0.32,
            "scaling": scaling,
            "dmg_bonus": case["dmg_bonus"],
            "res_debuff": res_debuff,
        }

        unbuffed_base_dmg = calc_base_dmg(**unbuffed_kwargs)
        buffed_base_dmg = calc_base_dmg(**buffed_kwargs)

        _, unbuffed_expected = calc_crit_and_expected_dmg(
            unbuffed_base_dmg, case["crit_rate"], case["crit_dmg"]
        )

        _, buffed_expected = calc_crit_and_expected_dmg(
            buffed_base_dmg, case["crit_rate"], case["crit_dmg"]
        )

        results[case["name"]] = (unbuffed_expected * 3 + buffed_expected * 7) / rot_length
    elif case["name"] == "pps_geo" or case["name"] == "pps_def":
        if case["name"] == "pps_geo":
            buffed_kwargs = {
                "stat": case["stat"] + 0.16 * base_def,
                "scaling": scaling,
                "dmg_bonus": case["dmg_bonus"] + 0.2 + 0.389 - 0.37,
                "res_debuff": res_debuff,
            }
        else:
            buffed_kwargs = {
                "stat": case["stat"] + 0.16 * base_def,
                "scaling": scaling,
                "dmg_bonus": case["dmg_bonus"] + 0.2,
                "res_debuff": res_debuff,
            }
        # 4 hits gets buffed, 6 hits dont
        unbuffed_kwargs = {
            "stat": case["stat"],
            "scaling": scaling,
            "dmg_bonus": case["dmg_bonus"],
            "res_debuff": res_debuff,
        }

        unbuffed_base_dmg = calc_base_dmg(**unbuffed_kwargs)
        buffed_base_dmg = calc_base_dmg(**buffed_kwargs)

        _, unbuffed_expected = calc_crit_and_expected_dmg(
            unbuffed_base_dmg, case["crit_rate"], case["crit_dmg"]
        )

        _, buffed_expected = calc_crit_and_expected_dmg(
            buffed_base_dmg, case["crit_rate"], case["crit_dmg"]
        )

        results[case["name"]] = (unbuffed_expected * 3 + buffed_expected * 7) / rot_length
    else:
        kwargs = {
            "stat": case["stat"],
            "scaling": scaling,
            "dmg_bonus": case["dmg_bonus"],
            "res_debuff": res_debuff,
        }
        if "additive_dmg" in case:
            kwargs["additive_base_dmg"] = case["additive_dmg"]

        base_dmg = calc_base_dmg(**kwargs)

        _, expected = calc_crit_and_expected_dmg(
            base_dmg, case["crit_rate"], case["crit_dmg"]
        )

        results[case["name"]] = (expected * 10) / rot_length

data = [
    [
        "Weapon",
        "Goblet",
        "DPS",
        "Percentage of Base\n(cinnabar with geo goblet)",
    ]
]

base_expected = results["cinnabar_geo"]  # reference for percentage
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
    expected = results[name]
    data.append(
        [
            info["Weapon"],
            info["Goblet"],
            round(expected),
            f"{expected / base_expected:.0%}",
        ]
    )

# Print the table with tabulate
print("Albedo 19s rotation DPS with broken solar isotoma")
print(tabulate(data[1:], headers=data[0], tablefmt="grid"))
