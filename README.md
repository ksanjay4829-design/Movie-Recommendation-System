# 🎬 Movie Recommendation System

A small content-based movie recommender written in Python. Enter a movie title and it lists similar movies, ranked by cosine similarity of their genres, keywords, cast and director.

## How it works

1. Loads movie data from `movies.csv`.
2. Joins `genres`, `keywords`, `cast` and `director` into one text field per movie.
3. Turns that text into word-count vectors with `CountVectorizer`.
4. Scores every pair of movies with cosine similarity.
5. Prints up to 5 of the closest matches to the title you entered.

## Run it

```bash
git clone https://github.com/ksanjay4829-design/Movie-Recommendation-System.git
cd Movie-Recommendation-System
pip install -r requirements.txt
python movie_recommend.py
```

## Example

```text
🎬 Welcome to the Movie Recommendation System 🎥
Enter a movie name: Inception

Top 5 movies similar to 'Inception':

Interstellar
The Dark Knight
Avatar
Titanic
```

The sample dataset has only 5 movies, so you get 4 recommendations. Add rows to `movies.csv` with the same columns to expand it.

## Project structure

```text
movie_recommend.py   # recommender script
movies.csv           # sample dataset
requirements.txt     # dependencies
```

## Possible improvements

- Use a larger public movie dataset.
- Try TF-IDF weighting instead of raw word counts.
- Suggest close matches when a title is misspelled.

## License

See [LICENSE](LICENSE).

## Author

M. Sanjay Kumar ([@ksanjay4829-design](https://github.com/ksanjay4829-design))
