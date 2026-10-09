print("=== WELCOME TO NETFLIX'S PROFILE SETTINGS ===")

user_age = int(input("How old are you? "))
fav_genre = input("What is your favorite genre? (Action/Sci-fi/Anime/Comedy)")
suscription_plan = input("What is your suscription plan? (Basic/Standard/Premium) ")

normalized_plan = (suscription_plan.strip().lower())
normalized_genre = fav_genre.strip().capitalize()

if user_age < 16 and normalized_genre.strip() in ["Action"]:
    parental_control = "Restriction Active"
    print("PARENTAL CONTROL ACTIVE. You're notable to watch action films, sorry")
    print("Your catalog recommendation have been automatically readjusted.")
    normalized_genre = "Comedy"
    redirected = "Comedy"
else:
    parental_control = "Inactive"
    redirected = None

if normalized_plan == "premium":
    quality = "Ultra HD (4K)"
elif normalized_plan == "standard":
    quality = "Full HD (1080p)"
elif normalized_plan == "basic":
    quality = "HD (720p)"
else:
    quality = "SD (480p)"

match normalized_genre:
    case "Sci-fi" | "Ciencia Ficción":
        recommended_title = "Stranger Things"
    case "Anime" | "Manga":
        recommended_title = "Naruto"
    case "Comedy" | "Humor":
        recommended_title = "Shrek"
    case "Accion" | "Action":
        recommended_title = "Alice in borderland"
    case _:
        recommended_title = "Kpop Demon Hunters"

print("PROFILE CONFIGURATION: SUCCESFUL")
if parental_control == "Restriction Active":
    print(f"- Parental Control: {parental_control} (Redirected to {redirected})")
else:
    print(f"- Parental Control: {parental_control} (16 years or older)")

print(f"- Video Quality: {quality}")
print(f'- Recommended title: "{recommended_title}" (Genre: {normalized_genre})')
