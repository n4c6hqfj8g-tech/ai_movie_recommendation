from flask import Flask, render_template, request, redirect, url_for
from app.recommender import MovieRecommender

def create_app():
    app = Flask(__name__)

    recommender = MovieRecommender(data_path="data/movies.csv")

    @app.route("/")
    def index():
        keyword = request.args.get("keyword", "").strip()

        if keyword:
            movies = recommender.search_movies(keyword)
        else:
            movies = recommender.get_hot_movies(top_n=24)

        statistics = recommender.get_statistics()

        return render_template(
            "index.html",
            movies=movies,
            keyword=keyword,
            statistics=statistics
        )

    @app.route("/movie/<title>")
    def movie_detail(title):
        movie = recommender.get_movie_by_title(title)

        if movie is None:
            return redirect(url_for("index"))

        recommended_movies = recommender.recommend_by_title(title, top_n=8)

        return render_template(
            "detail.html",
            movie=movie,
            recommended_movies=recommended_movies
        )

    @app.route("/recommend", methods=["GET", "POST"])
    def recommend():
        keyword = ""

        if request.method == "POST":
            keyword = request.form.get("keyword", "").strip()
        else:
            keyword = request.args.get("keyword", "").strip()

        movies = recommender.recommend_by_keyword(keyword, top_n=12)
        statistics = recommender.get_statistics()

        return render_template(
            "index.html",
            movies=movies,
            keyword=keyword,
            statistics=statistics
        )

    return app