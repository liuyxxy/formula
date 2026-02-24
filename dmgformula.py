# def calc_dmg(base_dmg, base_dmg_mult, additive_base_dmg, dmg_bonus_mult, def_mult_target, res_mult_target, amp_mult, crit_dmg):
#     return ((base_dmg * base_dmg_mult) + additive_base_dmg) * \
#         dmg_bonus_mult * def_mult_target * res_mult_target * amp_mult * (1 + crit_dmg)
reaction_mult = {"burning": 0.25, 
             "swirl": 0.6, 
             "superconduct":1.5, 
             "ec": 2,
             "bloom": 2,
             "overload": 2.75,
             "burgeon": 3,
             "hb": 3,
             "shatter": 3,
             "pyro_vape": 1.5,
             "hydro_vape": 2,
             "pyro_melt": 2,
             "cryo_melt": 1.5}

def calc_transformative_dmg(reaction, em, reaction_bonus, res_debuff, level_mult=1446.853458,
                        additive=0, crit_dmg=0, enemy_res=0.1):
    em_bonus = 16 * em/(em + 2000)
    res = enemy_res - res_debuff
    if res < 0:
        final_res = 1 - res/2
    elif res >= 0 and res < 0.75:
        final_res = 1 - res
    else:
        final_res = 1/(4 * res + 1)
    return (reaction_mult[reaction] * level_mult * (1 + em_bonus + reaction_bonus) + additive) *\
        final_res * (1 + crit_dmg)

def calc_base_dmg(stat, scaling, dmg_bonus, res_debuff, 
                additive_base_dmg=0, base_dmg_mult=1, enemy_res = 0.1, enemy_level=105, 
                chara_level=90, def_red=0, def_ignore=0):
    base_dmg = scaling * stat
    defense = (chara_level + 100)/ (chara_level + 100 + (enemy_level + 100) *\
        (1 - min(def_red, 0.9)) * (1 - def_ignore))
    res = enemy_res - res_debuff
    if res < 0:
        final_res = 1 - res/2
    elif res >= 0 and res < 0.75:
        final_res = 1 - res
    else:
        final_res = 1/(4 * res + 1)
    
    return ((base_dmg * base_dmg_mult) + additive_base_dmg) * \
        (1 + dmg_bonus) * defense * final_res
        
def calc_amp_dmg(dmg, em, reaction_bonus, reaction):
    em_bonus = 2.78 * em/(em + 1400)
    amp = reaction_mult[reaction] * (1 + em_bonus + reaction_bonus)
    return dmg * amp

def calc_crit_and_expected_dmg(dmg, crit_rate, crit_dmg):
    return ((dmg * (1 + crit_dmg)), (dmg * (1 + crit_rate * crit_dmg)))
