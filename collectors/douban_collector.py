import time
import random
import requests
import pandas as pd
from bs4 import BeautifulSoup


def collect_douban_movies(save_path="data/movies.csv", target_count=250):
    """
    爬取豆瓣片单电影数据
    目标：至少采集 target_count 条电影数据
    """

    base_url = "https://www.douban.com/doulist/3936288/"
    movies = []

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36",
        "Referer": "https://www.douban.com/"
    }

    # 豆瓣片单分页规则：start=0, 25, 50, 75...
    for start in range(0, 500, 25):
        if len(movies) >= target_count:
            break

        url = f"{base_url}?start={start}&sort=time&playable=0&sub_type="
        print(f"正在采集：{url}")

        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.encoding = "utf-8"

            if response.status_code != 200:
                print("请求失败，状态码：", response.status_code)
                break

            soup = BeautifulSoup(response.text, "lxml")

            items = soup.select(".doulist-item")

            if not items:
                print("没有解析到电影，可能被豆瓣限制访问")
                break

            for item in items:
                title_tag = item.select_one(".title a")
                abstract_tag = item.select_one(".abstract")
                rating_tag = item.select_one(".rating_nums")

                if not title_tag:
                    continue

                title = title_tag.get_text(strip=True)

                rating = rating_tag.get_text(strip=True) if rating_tag else "暂无评分"

                abstract_text = abstract_tag.get_text("\n", strip=True) if abstract_tag else ""

                director = ""
                actors = ""
                year = ""
                country = ""
                genre = ""

                for line in abstract_text.split("\n"):
                    if line.startswith("导演"):
                        director = line.replace("导演:", "").strip()
                    elif line.startswith("主演"):
                        actors = line.replace("主演:", "").strip()
                    elif line.startswith("年份"):
                        year = line.replace("年份:", "").strip()
                    elif line.startswith("制片国家/地区"):
                        country = line.replace("制片国家/地区:", "").strip()
                    elif line.startswith("类型"):
                        genre = line.replace("类型:", "").strip()

                description = f"{director} {actors} {year} {country} {genre}"

                movies.append({
                    "title": title,
                    "genre": genre,
                    "director": director,
                    "actors": actors,
                    "year": year,
                    "country": country,
                    "rating": rating,
                    "description": description
                })

            print(f"当前已采集 {len(movies)} 条")

            time.sleep(random.uniform(1, 3))

        except Exception as e:
            print("采集异常：", e)
            break

    df = pd.DataFrame(movies)

    # 去重
    df = df.drop_duplicates(subset=["title"])

    # 只保留前 target_count 条
    df = df.head(target_count)

    df.to_csv(save_path, index=False, encoding="utf-8-sig")

    print(f"采集完成，共保存 {len(df)} 条电影数据")
    print(f"保存路径：{save_path}")


if __name__ == "__main__":
    collect_douban_movies()