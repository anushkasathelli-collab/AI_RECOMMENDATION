# AI Movie Recommendation System

Project 3 – AI Recommendation Logic

Objective

The objective of this project is to create a simple recommendation system based on user preferences.

The system takes user preferences, matches them with movie attributes using similarity logic, and displays relevant movie recommendations.

Features

- User preference selection
- Genre-based matching
- Language-based matching
- Similarity score calculation
- Movies sorted according to similarity score
- Recommended movies displayed through a web interface
- Simple and easy-to-use Streamlit interface

How It Works

The recommendation system follows three main steps:

1. The user selects a preferred movie genre and language.
2. The system compares these preferences with the attributes of available movies.
3. A similarity score is calculated for each movie.
4. Movies with matching preferences receive higher scores.
5. The movies are sorted according to their similarity scores.
6. The recommended movies are displayed to the user.

Technologies Used

- Python
- Streamlit

Recommendation Logic

The system uses simple preference matching.

For every movie:

- Matching genre = 1 point
- Matching language = 1 point

Therefore, a movie can receive a maximum similarity score of 2/2.

Movies with higher scores are displayed as the most relevant recommendations.

Example

If the user selects:

- Genre: Sci-Fi
- Language: English

The system can recommend movies such as:

- Interstellar
- Inception

Project Structure

AI_RECOMMENDATION/
│
├── recommendation.py
├── app.py
└── README.md

How to Run

1. Install Streamlit

Open the terminal in the project folder and run:

python -m pip install streamlit

2. Run the Web Application

Run:

python -m streamlit run app.py

3. Open the Application

Streamlit will provide a local URL, usually:

http://localhost:8501

Open the URL in a web browser.

Conclusion

This project demonstrates a simple AI recommendation system using preference matching and similarity logic. It shows how user preferences can be compared with item attributes to provide relevant recommendations.