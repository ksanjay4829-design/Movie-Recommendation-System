# 🎬 Movie Recommendation System

A **Python Machine Learning project** that recommends movies similar to a given one using **cosine similarity** based on genres, keywords, cast, and director.

---

## 🚀 Features
✅ Recommends top 5 similar movies based on the entered title  
✅ Uses a simple content-based filtering approach  
✅ Built with Pandas and Scikit-learn  
✅ Beginner-friendly and easy to run locally  

---

## 🧠 How It Works
1. Loads movie data from `movies.csv`
2. Combines important features — `genres`, `keywords`, `cast`, and `director`
3. Converts text data into numerical vectors using **CountVectorizer**
4. Calculates similarity between movies using **Cosine Similarity**
5. Displays the top 5 movies similar to the entered title

---

## 💻 How to Run the Project

```bash
git clone https://github.com/ksanjay4829-design/Movie-Recommendation-System.git
cd Movie-Recommendation-System
pip install -r requirements.txt
python movie_recommend.py
  example:
🎬 Welcome to the Movie Recommendation System 🎥
Enter a movie name: Inception
output:
Top 5 movies similar to 'Inception':
The Dark Knight
Interstellar
Avatar
Titanic
