# AI智能电影推荐系统 —— 完整项目生成 Prompt
你现在是一名资深 Python 全栈开发工程师，请帮我开发一个：
# 《基于 Flask 的 AI 智能电影推荐系统》
项目要求：
适合作为“大专人工智能专业毕业设计”。
要求：
* 项目完整
* 可运行
* 页面美观
* 功能完善
* 适合毕业答辩
* 难度适中
* 使用 Python 技术栈
* 不使用复杂前端框架 vue。HTML CSS JS
---
# 一、技术栈要求
后端：
* Python
* Flask

前端：
* HTML
* CSS
* JavaScript

AI推荐算法：1、机器学习。
2、深度学习 : 模型、数据集、打标签、训练、推理(权重部署)
* TF-IDF
* 余弦相似度

数据处理：

* pandas
* scikit-learn

数据采集：

* requests
* BeautifulSoup4

环境：
* Conda 虚拟环境
* pip 安装依赖

---

# 二、项目功能要求

## 1、首页功能

首页需要展示：

* 热门电影
* 高评分电影
* 推荐电影

页面风格要求：

* 深色科技风
* 卡片式布局
* 响应式设计
* 页面美观

---

## 2、电影搜索功能

支持：

* 根据电影名称搜索
* 根据导演搜索
* 根据演员搜索
* 根据电影类型搜索

要求支持模糊查询。

---

## 3、电影详情页

点击电影后进入详情页。

展示：

* 电影名称
* 电影封面
* 导演
* 主演
* 类型
* 国家
* 年份
* 评分
* 简介

---

## 4、AI智能推荐（核心）

要求实现：

### 基于内容的推荐算法

技术：

* TF-IDF
* cosine_similarity

推荐逻辑：

根据：

* 类型
* 导演
* 演员
* 描述信息

推荐相似电影。

---

## 5、用户偏好推荐

支持：

用户输入：

* 动作
* 科幻
* 周星驰
* 成龙

等关键词。

系统自动推荐相关电影。

---

# 三、数据采集要求（重要）

需要实现：

## 豆瓣电影数据采集模块

采集网址：

```text
https://www.douban.com/doulist/3936288/?sort=time
```

要求：

至少采集 250 条电影数据。

采集字段：

* title
* genre
* director
* actors
* year
* country
* rating
* description
* poster_url

保存为：

```text
data/movies.csv
```

要求：

* 自动翻页
* 自动去重
* 防止空值报错
* 加随机延时
* 使用 User-Agent

---

# 四、项目目录结构要求

必须生成如下结构：

```text
ai_movie_recommendation/
│
├── app.py
├── run.py
├── collect_douban.py
│
├── collectors/
│   └── douban_collector.py
│
├── recommender/
│   └── recommendation.py
│
├── data/
│   └── movies.csv
│
├── templates/
│   ├── index.html
│   └── detail.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── requirements.txt
```

---

# 五、后端要求

## 1、使用 Flask 工厂模式

要求：

```python
def create_app():
```

形式。

---

## 2、app.py 需要实现：

### 首页路由

```python
@app.route("/")
```

### 详情页路由

```python
@app.route("/movie/<title>")
```

### 搜索推荐路由

```python
@app.route("/recommend")
```

---

## 3、推荐系统类

需要封装：

```python
class MovieRecommender:
```

并实现：

```python
get_all_movies()
search_movies()
get_movie_by_title()
recommend_by_title()
recommend_by_preference()
get_hot_movies()
get_statistics()
```

---

# 六、统计信息要求

首页需要展示：

* 电影总数
* 平均评分
* 最高评分

必须实现：

```python
get_statistics()
```

返回：

```python
{
    "total_movies": xxx,
    "avg_rating": xxx,
    "max_rating": xxx
}
```

---

# 七、电影封面要求

电影封面字段：

```python
poster_url
```

如果没有封面：

自动使用：

```text
/static/images/default_poster.png
```

前端统一使用：

```html
<img src="{{ movie.poster_url }}">
```

---

# 八、页面要求

首页必须包含：

* 顶部导航栏
* 搜索框
* 统计卡片
* 电影卡片列表

电影卡片需要：

* 封面
* 标题
* 评分
* 类型

详情页需要：

* 大封面
* 电影详细信息
* 推荐电影列表

要求：

* 页面现代化
* 深色科技风
* hover 动画
* 圆角阴影
* 美观

---

# 九、运行要求

生成：

## Conda 环境创建命令

```bash
conda create -n movie_ai python=3.10
```

## 安装依赖

```bash
pip install flask pandas scikit-learn numpy requests beautifulsoup4 lxml
```

## 数据采集运行命令

```bash
python collect_douban.py
```

## 启动 Flask

```bash
python run.py
```

浏览器访问：

```text
http://127.0.0.1:5000
```

---

# 十、代码要求

要求：

* 所有代码带中文注释
* 代码规范
* 不允许全部写在一个文件
* 模块化开发
* 适合学生阅读

---

# 十一、毕业答辩要求

代码中需要体现：

* AI推荐算法
* 数据采集
* Flask前后端
* 数据处理
* 推荐逻辑

保证适合作为：

《人工智能专业毕业设计》

---

# 十二、生成要求（非常重要）

请直接生成：

* 完整代码
* 所有文件内容
* HTML页面
* CSS样式
* Flask代码
* 推荐算法代码
* 爬虫代码
* requirements.txt
* README运行说明

不要只给思路。

必须保证：

* 可以直接运行
* 不报错
* 页面完整
* 数据完整
* 推荐功能正常
* 至少 250 条电影数据
