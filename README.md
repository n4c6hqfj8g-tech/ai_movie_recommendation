# AI智能电影推荐系统

## 1. 项目简介
本项目是一个适合大专人工智能专业毕业设计的智能电影推荐系统。系统使用 Python + Flask 开发，采用 TF-IDF 文本特征提取和余弦相似度算法，实现电影检索、兴趣推荐、相似电影推荐、接口展示等功能。

## 2. 技术栈
- Python 3.10
- Flask
- Pandas
- Scikit-learn
- HTML + CSS + JavaScript
- Conda 虚拟环境

## 3. 功能模块
1. 首页数据展示
2. 电影库浏览
3. 电影关键词搜索
4. 根据用户兴趣智能推荐
5. 根据电影详情推荐相似电影
6. 推荐算法说明页面
7. JSON 推荐接口

## 4. 推荐算法说明
系统将电影名称、类型、导演、演员、简介等字段合并为文本特征，使用 TF-IDF 算法提取关键词权重，然后使用余弦相似度计算用户偏好与电影内容之间的相似程度。最后结合电影评分和热度生成综合推荐结果。

综合得分 = 相似度 * 70% + 评分 * 20% + 热度 * 10%

## 5. 安装与运行

### 第一步：创建 Conda 环境
```bash
conda env create -f environment.yml
```

### 第二步：激活环境
```bash
conda activate ai_movie_recommendation
```

### 第三步：启动项目
```bash
python run.py
```

### 第四步：访问系统
浏览器打开：
```text
http://127.0.0.1:5000
```

## 6. 接口示例
```text
http://127.0.0.1:5000/api/recommend?genres=科幻&keyword=冒险&min_rating=7
```

## 7. 项目结构
```text
ai_movie_recommendation/
├── app/
│   ├── static/
│   │   ├── css/style.css
│   │   └── js/main.js
│   ├── templates/
│   ├── __init__.py
│   ├── recommender.py
│   └── routes.py
├── data/movies.csv
├── environment.yml
├── requirements.txt
├── run.py
└── README.md
```

## 8. 答辩可讲创新点
1. 使用文本特征提取算法实现电影内容建模。
2. 使用余弦相似度完成用户兴趣匹配。
3. 推荐结果不是简单排序，而是综合考虑相似度、评分和热度。
4. 系统具有完整 Web 功能和接口功能，便于后续扩展。
5. 前后端结构清晰，部署简单，适合教学和毕业设计演示。

## 9. 后续扩展方向
- 增加用户登录与收藏功能
- 使用 MySQL 保存电影与用户数据
- 增加爬虫采集电影数据
- 增加用户评分后的协同过滤算法
- 增加后台管理功能

# 公司:需要什么样牛马？ 会干活的，听懂人话的，便宜
# 简历：计算机专业相关：1、技术栈，2、项目经历，3、实习经历
# 造航母，拧螺丝
# 