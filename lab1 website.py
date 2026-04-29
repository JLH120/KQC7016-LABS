import requests
from bs4 import BeautifulSoup

# 1. 目标网址
URL = "https://movie.douban.com/top250"

# 2. 伪装成真实的浏览器（解决豆瓣的反爬拦截）
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

# 3. 发送请求并解析
print("正在呼叫豆瓣服务器...")
page = requests.get(URL, headers=headers)

# 确保请求成功（如果打印 200 就是成功）
print(f"服务器状态码: {page.status_code}\n")

soup = BeautifulSoup(page.content, "html.parser")

# 4. 寻找数据容器（豆瓣的每部电影都装在 class="item" 的 div 里面）
# 你可以通过在网页上右键“检查”来验证这一点
movie_items = soup.find_all("div", class_="item")

print("========== 豆瓣电影 Top 250 (第一页) ==========")

# 5. 遍历每一部电影，提取具体信息
for movie in movie_items:
    # 提取电影名字 (class为title的span标签)
    # 注意：一部电影可能有多个title标签（中文名、英文名），我们找第一个就行
    title_element = movie.find("span", class_="title")
    title = title_element.text.strip()

    # 提取电影评分 (class为rating_num的span标签)
    rating_element = movie.find("span", class_="rating_num")
    rating = rating_element.text.strip()

    # 提取经典引言 (class为inq的span标签)
    # ⚠️ 注意：少数电影可能没有引言，为了防止报错，我们需要加个判断
    quote_element = movie.find("span", class_="inq")
    if quote_element:
        quote = quote_element.text.strip()
    else:
        quote = "（这部电影没有引言）"

    # 打印清洗后的干净数据
    print(f"🎬 电影：{title}")
    print(f"⭐ 评分：{rating}")
    print(f"💬 引言：{quote}")
    print("-" * 30)

print("抓取结束！")