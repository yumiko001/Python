plot = "VIEWER-7890_TIER-2_BITS0250_WATCH045_MOD1"

# slicing
id_subs = plot[7:11]
sub_level = plot[12:18]
bits = plot[23:27]
watch_hours = plot[33:36]
mod_rol = plot[37:41]

# casting
int_bits = int(bits)
int_watch_hours = int(watch_hours)
is_mod = (mod_rol == "MOD1")

# condiciones booleanas sin if
es_suscriptor_activo = (sub_level != "TIER-0")
es_donador_destacado = (int_bits > 200)
tiene_recompensa_fidelidad = ((int_watch_hours >= 40) and es_suscriptor_activo)
activar_alerta_shoutout = is_mod or es_donador_destacado
tiene_acceso_chat_vip = is_mod or (es_suscriptor_activo and (int_watch_hours >= 10))

# texto en pantalla
print("=" * 50)
print("   TWITCH STREAM OVERLAY - VIEWER METRICS CARD   ")
print("=" * 50)
print("Espectator ID:" + id_subs)
print("Sub Level:" + sub_level)
print("Bits Sent" + bits)
print(f"Moderator Rol: {is_mod}")
print("-" * 50)
print("          ESTADOS Y RECOMPENSAS CALCULADAS       ")
print("-" * 50)
print(f"Es suscriptor activo? {es_suscriptor_activo}")
print(f"Es donador destacado?  {es_donador_destacado}")
print(f"Activar alerta en pantalla? {activar_alerta_shoutout}")
print(f"Tiene accesi al chat VIP? {tiene_acceso_chat_vip}")
print("=" * 50)
