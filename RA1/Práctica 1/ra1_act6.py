"""
PAULA CANELA PÉREZ

ESP: VALIDADOR DE TEXTOS EN REDES SOCIALES

PEP 257

"""

MAX_CARACTERES = 200

print("\n ₊✩‧₊˚౨ 𝐒𝐀𝐍𝐈𝐓𝐈𝐙𝐄𝐑 𝐀𝐍𝐃 𝐏𝐎𝐒𝐓 𝐕𝐀𝐋𝐈𝐃𝐀𝐓𝐎𝐑 ৎ˚₊✩‧₊")

text = input("Enter the draft of the post:")
print("\n [Processing text sanitizer...]")

text = text.strip()

while "  " in text:
    text = text.replace("  ", "  ")

hashtags_count = 0

for character in text:
    if character == "#":
        hashtags_count += 1

length = len(text)

if length <= MAX_CARACTERES:
    available_cha = MAX_CARACTERES - length
    message = "APPROVED FOR PUBLICATION"
else:
    available_cha = length - MAX_CARACTERES
    message = "EXCEEDS CHARACTERS LIMIT"

print("\n     ────୨ৎ────")
print("𝑃𝑈𝐵𝐿𝐼𝐶𝐴𝑇𝐼𝑂𝑁 𝐴𝑈𝐷𝐼𝑇 𝑅𝐸𝑃𝑂𝑅𝑇")
print("      ────୨ৎ────")

print("\nSanitized Text:")
print(f"{text}")

print(f"\n- Final length: {length} / {MAX_CARACTERES}"
      " characters")

if length <= MAX_CARACTERES:
    print(f"- Available characters: {available_cha}")
else:
    print(f"- Exceed characters: {available_cha}")

print(f"- Total Hashtags: {hashtags_count}")

print("\n         ────୨ৎ────")
print(f"Final Message: {message}")
print("          ────୨ৎ────")
