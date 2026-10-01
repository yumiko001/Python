user_age = input("How old are you? ")
fav_genre = input("What is your favorite genre? ")
suscription_plan = input("What is your suscription plan? ")

sus_plan = (suscription_plan.strip(), suscription_plan.lower())
right_fav_genre = fav_genre.strip().capitalize()

if user_age < 16 and right_fav_genre is "Accion":
    parental_control = "Restriccion Activa"
