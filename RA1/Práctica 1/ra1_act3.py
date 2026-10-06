print("=== WELCOME TO NETFLIX'S PROFILE SETTINGS ===")

user_age = int(input("How old are you? "))
fav_genre = input("What is your favorite genre? (Action/Sci-fi/Anime/Comedy)")
suscription_plan = input("What is your suscription plan? (Basic/Standard/Premium) ")

normalized_plan = (suscription_plan.strip().lower())
normalized_genre = fav_genre.strip().capitalize()

if user_age < 16 and normalized_genre.strip() in ["Action"]:
    parental_control = "Restriction Active"

if suscription_plan.strip() in ["premium"]:
    quality = "Ultra HD (4K)"
elif suscription_plan.strip() in ["standard"]:
    quality = "Full HD (1080p)"
elif suscription_plan.strip() in ["basic"]:
    quality = "HD (720p)"
else:
    quality = "SD (480p)"

match fav_genre:
    case "Sci-fi | Ciencia Ficción":
        recommended_title = "Stranger Things"
    case "Anime | Manga":
        recommended_title = "Naruto"
    case "Comedy | Humor":
        recommended_title = "Shrek"
    case "Accion | Action":
        recommended_title = "Alice in borderland"
    case _:
        recommended_title = "Kpop Demon Hunters"

print("")
