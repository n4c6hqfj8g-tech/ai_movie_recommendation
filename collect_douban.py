from collectors.douban_collector import collect_douban_movies


if __name__ == "__main__":
    collect_douban_movies(
        save_path="data/movies.csv",
        target_count=250
    )