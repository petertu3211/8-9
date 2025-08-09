import requests
from bs4 import BeautifulSoup
import jieba
from collections import Counter
# 安裝所需套件: requests, beautifulsoup4, jieba
# 使用 pip 安裝:
# pip install requests beautifulsoup4 jieba
def get_hot_articles():
    url = 'https://www.ptt.cc/bbs/hotboards.html'
    res = requests.get(url)
    soup = BeautifulSoup(res.text, 'html.parser')
    boards = [a['href'] for a in soup.select('div.b-ent a.board')]
    articles = []
    for board_url in boards[:5]:  # 只取前5個熱門看板
        board_name = board_url.split('/')[-2]
        board_page = f'https://www.ptt.cc{board_url}index.html'
        r = requests.get(board_page)
        s = BeautifulSoup(r.text, 'html.parser')
        for div in s.select('div.r-ent'):
            title_tag = div.select_one('div.title a')
            if title_tag:
                article_url = 'https://www.ptt.cc' + title_tag['href']
                articles.append((board_name, article_url))
    return articles

def get_article_content(url):
    res = requests.get(url)
    soup = BeautifulSoup(res.text, 'html.parser')
    main_content = soup.select_one('#main-content')
    if main_content:
        # 移除推文
        for tag in main_content.select('div.push'):
            tag.decompose()
        text = main_content.get_text()
        return text
    return ''

def analyze_keywords(texts, top_n=20):
    words = []
    for text in texts:
        words += [w for w in jieba.cut(text) if len(w) > 1]
    counter = Counter(words)
    return counter.most_common(top_n)

if __name__ == '__main__':
    articles = get_hot_articles()
    contents = []
    for board, url in articles:
        print(f'Fetching: {url}')
        content = get_article_content(url)
        contents.append(content)
    keywords = analyze_keywords(contents)
    print('熱門關鍵字:')
    for word, freq in keywords:
        print(f'{word}: {freq}')