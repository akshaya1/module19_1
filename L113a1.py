movies = {
    "Action": ["Avengers", "Batman"],
    "Comedy": ["Minions", "Toy Story"],
    "Sci-Fi": ["Interstellar", "Avatar"]
}

genre = input("Enter Genre: ")

if genre in movies:
    print("Recommended Movies:")
    for movie in movies[genre]:
        print(movie)
else:
    print("Genre not found")