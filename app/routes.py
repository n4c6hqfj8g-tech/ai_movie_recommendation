"""
Flask 路由模块
负责页面跳转和接口数据返回。
"""
from flask import Blueprint, render_template, request, jsonify
from .recommender import MovieRecommender

bp = Blueprint("main", __name__)
recommender = MovieRecommender()


@bp.route("/")
def index():
    """首页：展示系统概况和热门电影。"""
    movies = recommender.get_all_movies()[:8]
    stats = recommender.get_statistics()
    return render_template("index.html", movies=movies, stats=stats)


@bp.route("/movies")
def movies():
    """电影库页面：展示所有电影，可搜索。"""
    keyword = request.args.get("keyword", "").strip()
    if keyword:
        movie_list = recommender.search_movies(keyword)
    else:
        movie_list = recommender.get_all_movies()
    return render_template("movies.html", movies=movie_list, keyword=keyword)


@bp.route("/recommend", methods=["GET", "POST"])
def recommend():
    """智能推荐页面：支持按兴趣推荐。"""
    results = []
    form_data = {"genres": "", "keyword": "", "min_rating": "0"}
    if request.method == "POST":
        genres = request.form.get("genres", "")
        keyword = request.form.get("keyword", "")
        min_rating = request.form.get("min_rating", 0)
        form_data = {"genres": genres, "keyword": keyword, "min_rating": min_rating}
        results = recommender.recommend_by_preference(genres, keyword, min_rating)
    return render_template("recommend.html", results=results, form_data=form_data)


@bp.route("/movie/<int:movie_id>")
def movie_detail(movie_id):
    """电影详情页面：展示电影信息和相似电影推荐。"""
    movie = recommender.get_movie_by_id(movie_id)
    if movie is None:
        return "电影不存在", 404
    similar_movies = recommender.recommend_by_movie(movie_id)
    return render_template("detail.html", movie=movie, similar_movies=similar_movies)


@bp.route("/about")
def about():
    """项目说明页面：用于毕业设计答辩展示。"""
    return render_template("about.html")


@bp.route("/api/recommend")
def api_recommend():
    """推荐接口：可用于前后端分离或答辩接口演示。"""
    genres = request.args.get("genres", "")
    keyword = request.args.get("keyword", "")
    min_rating = request.args.get("min_rating", 0)
    data = recommender.recommend_by_preference(genres, keyword, min_rating)
    return jsonify({"code": 200, "message": "success", "data": data})
