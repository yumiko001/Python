plot_red = "ARAGORN    -0850-1.20-1"

name = plot_red[0:10]
base_attack = plot_red[12:16]
crit_hit_mul = plot_red[17:21]
act_booster = plot_red[22:23]

# limpieza del texto
clean_name = name.strip()

# se realiza el casting
cas_base_attack = int(base_attack)
cas_crit_hit_mul = float(crit_hit_mul)
cas_act_booster = (bool(int(act_booster)))

# calculo del daño critico
max_crit_damage = cas_base_attack * cas_crit_hit_mul

# texto en pantalla
print("=" * 40)
print("        REPORTE DE PERSONAJE RPG        ")
print("=" * 40)
print(f"Nombre del Héroe:   {clean_name}")
print(f"Ataque Base:        {cas_base_attack} pts")
print(f"Multiplicador Crí:  {cas_crit_hit_mul}x")
print(f"Potenciador Activ:  {cas_act_booster}")
print("-" * 40)
print(f"DAÑO CRÍTICO MAX:   {max_crit_damage} pts")
print("=" * 40)
