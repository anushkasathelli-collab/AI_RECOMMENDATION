import streamlit as st


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)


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


# ---------------- RECOMMENDATION FUNCTION ----------------

def get_recommendations(preferred_genre, preferred_language):

    recommendations = []

    for movie in movies:

        score = 0

        # Genre matching
        if movie["genre"].lower() == preferred_genre.lower():
            score += 1

        # Language matching
        if movie["language"].lower() == preferred_language.lower():
            score += 1

        recommendations.append({
            "title": movie["title"],
            "genre": movie["genre"],
            "language": movie["language"],
            "score": score
        })

    # Sort by similarity score
    recommendations.sort(
        key=lambda movie: movie["score"],
        reverse=True
    )

    return recommendations


# ---------------- USER INTERFACE ----------------

st.title("🎬 AI Movie Recommendation System")

st.write(
    "Select your preferences and the system will recommend "
    "movies based on similarity."
)

st.subheader("Choose Your Preferences")


preferred_genre = st.selectbox(
    "Select your preferred genre:",
    ["Action", "Comedy", "Drama", "Sci-Fi"]
)


preferred_language = st.selectbox(
    "Select your preferred language:",
    ["English", "Hindi"]
)


# ---------------- RECOMMEND BUTTON ----------------

if st.button("🎯 Get Recommendations"):

    recommendations = get_recommendations(
        preferred_genre,
        preferred_language
    )

    st.subheader("⭐ Recommended Movies")

    found = False

    for movie in recommendations:

        if movie["score"] > 0:

            found = True

            st.write(
                f"### 🎬 {movie['title']}"
            )

            st.write(
                f"Genre: {movie['genre']}  |  "
                f"Language: {movie['language']}"
            )

            st.write(
                f"Similarity Score: "
                f"{movie['score']}/2"
            )

            st.divider()

    if not found:

        st.warning(
            "Sorry, no matching movies were found."
        )


# ---------------- PROJECT INFORMATION ----------------

st.sidebar.title("About the Project")

st.sidebar.write(
    "This project demonstrates a simple AI recommendation "
    "system using preference matching and similarity scoring."
)

st.sidebar.write(
    "The system compares the user's genre and language "
    "preferences with movie attributes and displays "
    "the most relevant recommendations."
)