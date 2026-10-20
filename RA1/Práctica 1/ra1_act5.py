print(f"\n°❀⋆.ೃ࿔*:･ 𝕊ℙ𝕆𝕋𝕀𝔽𝕐 𝕊𝕄𝔸ℝ𝕋 ℚ𝕌𝔼𝕌𝔼 𝕄𝔸ℕ𝔸𝔾𝔼ℝ °❀⋆.ೃ࿔*:･")

cola_reproduccion = [
    "SONG: Blinding Lights - The Weeknd",
    "AD: Coca-Cola Summer Splash",
    "SONG: Starboy - The Weeknd",
    "ERROR: Audio File Corrupt (0x302)",
    "SONG: Die With A Smile - Bruno Mars",
    "AD: Spotify Premium Promo",
    "SONG: One Dance - Drake",
    "CRITICAL: Battery Low 2%",
    "SONG: Stay - Justin Bieber"
]

listened_songs = 0

final_state = "You've listened all the playlist"

for element in cola_reproduccion:
    if "AD: " in element:
        print(f"\n[Skipping ad] --> {element}")
        continue

    if "ERROR: " in element:
        print(f"\n[CONECTION FAILURE] --> {element}")
        continue

    if "CRITICAL: " in element:
        print(f"\n[SYSTEM ALERT] --> {element}")
        continue

    if "SONG: " in element:
        print(f"\nListening: --> {element}... [OK]")
        listened_songs += 1
        continue

print("")
print("    ⊹₊˚‧︵‿₊୨ᰔ୧₊‿︵‧˚₊⊹")
print("𝔽𝕚𝕟𝕒𝕝 𝕣𝕖𝕡𝕣𝕠𝕕𝕦𝕔𝕥𝕚𝕠𝕟 𝕣𝕖𝕡𝕠𝕣𝕥")
print("    ⊹₊˚‧︵‿₊୨ᰔ୧₊‿︵‧˚₊⊹")
print(f"\nSongs played successfully: {listened_songs}")
print(f"\nFinal state: {final_state}")
