# AI Recommendation SystemS

# ---------------- MOVIE DATA ----------------

movies = [
    {
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "language": "English"
    },
    {
        "title": "Inception",
        "genre": "Sci-Fi",
        "language": "English"
    },
    {
        "title": "Avengers",
        "genre": "Action",
        "language": "English"
    },
    {
        "title": "3 Idiots",
        "genre": "Comedy",
        "language": "Hindi"
    },
    {
        "title": "Dangal",
        "genre": "Drama",
        "language": "Hindi"
    },
    {
        "title": "Taare Zameen Par",
        "genre": "Drama",
        "language": "Hindi"
    },
    {
        "title": "The Dark Knight",
        "genre": "Action",
        "language": "English"
    },
    {
        "title": "PK",
        "genre": "Comedy",
        "language": "Hindi"
    }
]


# ---------------- USER INPUT ----------------

print("=" * 45)
print("      AI MOVIE RECOMMENDATION SYSTEM")
print("=" * 45)

print("\nAvailable Genres:")
print("1. Action")
print("2. Comedy")
print("3. Drama")
print("4. Sci-Fi")

genre_choice = input("\nEnter your preferred genre: ").strip().lower()

print("\nAvailable Languages:")
print("1. English")
print("2. Hindi")

language_choice = input("Enter your preferred language: ").strip().lower()


# ---------------- INPUT NORMALIZATION ----------------

genre_map = {
    "1": "action",
    "2": "comedy",
    "3": "drama",
    "4": "sci-fi"
}

language_map = {
    "1": "english",
    "2": "hindi"
}

if genre_choice in genre_map:
    preferred_genre = genre_map[genre_choice]
else:
    preferred_genre = genre_choice

if language_choice in language_map:
    preferred_language = language_map[language_choice]
else:
    preferred_language = language_choice


# ---------------- SIMILARITY LOGIC ----------------

recommendations = []

for movie in movies:

    score = 0

    # Genre matching
    if movie["genre"].lower() == preferred_genre:
        score += 1

    # Language matching
    if movie["language"].lower() == preferred_language:
        score += 1

    recommendations.append({
        "title": movie["title"],
        "genre": movie["genre"],
        "language": movie["language"],
        "score": score
    })


# ---------------- SORT RECOMMENDATIONS ----------------

recommendations.sort(
    key=lambda movie: movie["score"],
    reverse=True
)


# ---------------- DISPLAY RESULTS ----------------

print("\n" + "=" * 45)
print("          RECOMMENDED MOVIES")
print("=" * 45)

print(f"\nYour preferred genre: {preferred_genre.title()}")
print(f"Your preferred language: {preferred_language.title()}")

print("\nRecommendations:")

count = 0

for movie in recommendations:

    if movie["score"] > 0:

        count += 1

        print(
            f"{count}. {movie['title']} "
            f"({movie['genre']}, {movie['language']}) "
            f"- Similarity Score: {movie['score']}/2"
        )


# ---------------- NO MATCH HANDLING ----------------

if count == 0:
    print("\nSorry, no matching movies were found.")

print("\nThank you for using the AI Movie Recommendation System!")