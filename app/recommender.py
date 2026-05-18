import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:
    def __init__(self, data_path="data/movies.csv"):
        self.data_path = data_path
        self.movies_df = pd.DataFrame()
        self.similarity_matrix = None

        self.load_data()
        self.build_model()

    def load_data(self):
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"未找到电影数据文件：{self.data_path}")

        self.movies_df = pd.read_csv(self.data_path)

        required_columns = [
            "title", "genre", "director", "actors",
            "year", "country", "rating", "description", "poster_url"
        ]

        for col in required_columns:
            if col not in self.movies_df.columns:
                self.movies_df[col] = ""

        self.movies_df = self.movies_df.fillna("")
        self.movies_df = self.movies_df.drop_duplicates(subset=["title"])
        self.movies_df = self.movies_df.reset_index(drop=True)

        # 没有封面时，使用默认封面
        self.movies_df["poster_url"] = self.movies_df["poster_url"].apply(
            lambda x: x if str(x).startswith("http") else "/static/images/default_poster.png"
        )

    def build_features(self):
        self.movies_df["features"] = (
            self.movies_df["title"].astype(str) + " " +
            self.movies_df["genre"].astype(str) + " " +
            self.movies_df["director"].astype(str) + " " +
            self.movies_df["actors"].astype(str) + " " +
            self.movies_df["country"].astype(str) + " " +
            self.movies_df["year"].astype(str) + " " +
            self.movies_df["description"].astype(str)
        )

    def build_model(self):
        self.build_features()

        vectorizer = TfidfVectorizer(
            token_pattern=r"(?u)\b\w+\b",
            lowercase=False
        )

        tfidf_matrix = vectorizer.fit_transform(self.movies_df["features"])
        self.similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

    def get_all_movies(self, limit=None):
        df = self.movies_df.copy()

        if limit:
            df = df.head(limit)

        return df.to_dict(orient="records")

    def get_hot_movies(self, top_n=12):
        df = self.movies_df.copy()
        df["rating_num"] = pd.to_numeric(df["rating"], errors="coerce").fillna(0)
        df = df.sort_values(by="rating_num", ascending=False)

        return df.head(top_n).to_dict(orient="records")

    def search_movies(self, keyword):
        if not keyword:
            return self.get_all_movies()

        keyword = keyword.strip()

        result_df = self.movies_df[
            self.movies_df["title"].str.contains(keyword, case=False, na=False) |
            self.movies_df["genre"].str.contains(keyword, case=False, na=False) |
            self.movies_df["director"].str.contains(keyword, case=False, na=False) |
            self.movies_df["actors"].str.contains(keyword, case=False, na=False)
        ]

        return result_df.to_dict(orient="records")

    def get_movie_by_title(self, title):
        result_df = self.movies_df[self.movies_df["title"] == title]

        if result_df.empty:
            return None

        return result_df.iloc[0].to_dict()

    def recommend_by_title(self, title, top_n=8):
        movie_df = self.movies_df[self.movies_df["title"] == title]

        if movie_df.empty:
            return []

        movie_index = movie_df.index[0]

        similarity_scores = list(enumerate(self.similarity_matrix[movie_index]))

        similarity_scores = sorted(
            similarity_scores,
            key=lambda x: x[1],
            reverse=True
        )

        recommend_indices = [
            index for index, score in similarity_scores[1:top_n + 1]
        ]

        return self.movies_df.iloc[recommend_indices].to_dict(orient="records")

    def recommend_by_keyword(self, keyword, top_n=8):
        if not keyword:
            return []

        result_df = self.movies_df[
            self.movies_df["features"].str.contains(keyword, case=False, na=False)
        ]

        return result_df.head(top_n).to_dict(orient="records")

    def get_statistics(self):
        """
        获取系统统计信息
        """

        # 电影总数
        total_movies = len(self.movies_df)

        # 类型统计
        genre_set = set()

        for genres in self.movies_df["genre"]:
            for genre in str(genres).replace("/", " ").split():
                if genre.strip():
                    genre_set.add(genre.strip())

        total_genres = len(genre_set)

        # 评分处理
        rating_series = pd.to_numeric(
            self.movies_df["rating"],
            errors="coerce"
        ).fillna(0)

        # 平均评分
        avg_rating = round(rating_series.mean(), 1)

        # 最高评分
        max_rating = round(rating_series.max(), 1)

        return {
            "total_movies": total_movies,
            "total_genres": total_genres,
            "avg_rating": avg_rating,
            "max_rating": max_rating
        }

    def recommend_by_preference(self, genres=None, actors=None, directors=None, top_n=12):
        """
        根据用户偏好推荐电影
        兼容多种调用方式：
        1. recommend_by_preference("动作 科幻")
        2. recommend_by_preference(["动作", "科幻"])
        3. recommend_by_preference(genres, actors, directors)
        """

        preference_parts = []

        for item in [genres, actors, directors]:
            if not item:
                continue

            if isinstance(item, list):
                preference_parts.extend(item)
            else:
                preference_parts.append(str(item))

        preference_text = " ".join(preference_parts).strip()

        if not preference_text:
            return self.get_hot_movies(top_n=top_n)

        all_features = list(self.movies_df["features"]) + [preference_text]

        vectorizer = TfidfVectorizer(
            token_pattern=r"(?u)\b\w+\b",
            lowercase=False
        )

        tfidf_matrix = vectorizer.fit_transform(all_features)

        preference_vector = tfidf_matrix[-1]
        movie_vectors = tfidf_matrix[:-1]

        similarity_scores = cosine_similarity(
            preference_vector,
            movie_vectors
        )[0]

        ranked_indices = similarity_scores.argsort()[::-1]
        result_indices = ranked_indices[:top_n]

        return self.movies_df.iloc[result_indices].to_dict(orient="records")