# fase1
print("\n✧˚₊· PHASE 1: STARTING MULTI-SUMMON (10 PULL) ·₊˚✧")
print()

xp = 0

for pull in range(1, 11):
    xp_gained = 100 + (pull * 10)
    xp += xp_gained
    print(f"Opening pull {pull}... Registered drop!({xp_gained} XP)")

print()
print(f"SUMMONING COMPLETED! TOTAL XP: {xp}XP")

# fase 2
print("\n\n✧˚₊· PHASE 2: DECODING DROPS ·₊˚✧")

drop_plot = "CRCCERCCRE"

print(f"\nPROCESSING SERVER DROP: {drop_plot}")

epic_item = 0
common_item = 0
rare_item = 0
stardust = 0

for letter in drop_plot:
    if letter == "C":
        common_item += 1
        stardust += 10
        print("REGISTERED: COMMON DROP ('C') PROCESSED (+10 STARDUST)")

    elif letter == "R":
        rare_item += 1
        stardust += 50
        print("REGISTERED: RARE DROP ('C') PROCESSED (+50 STARDUST)")

    elif letter == "E":
        epic_item += 1
        stardust += 250
        print("REGISTERED: EPIC DROP ('E') PROCESSED (+250 STARDUST)")

print("\n⋆˚꩜｡ FULL DROPS REPORT:")
print(f" - COMMON ITEMS: {common_item}")
print(f" - RARE ITEMS: {rare_item}")
print(f" - EPIC ITEMS: {epic_item}")
print(f" - STARDUST: {stardust}")

# fase3
print("\n\n✧˚₊· PHASE 3: PURCHASE SIMULATOR ·₊˚✧")

gems = int(input("\nWRITE YOUR GEMS TO SUMMON (160 GEMS/PULL): "))
print("\nPROCESSING...")

pull_price = 160
pull_purchased = 0

while gems >= pull_price:
    gems -= pull_price
    pull_purchased += 1
    print(f"\nGPULLING: {pull_purchased} | GEMS: {gems}")

print("\n⋆˚꩜｡ PURCHASED COMPLETE:")
print(f" - TOTAL PURCHASED PULLS: {pull_purchased}")
print(f" - REMAINING GEMS: {gems} gems")
