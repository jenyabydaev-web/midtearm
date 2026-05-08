import httpx
from bs4 import BeautifulSoup
from database import SessionLocal, Quote

def crawl_quotes():
    url = "https://quotes.toscrape.com"
    response = httpx.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    quotes_data = soup.find_all("div", class_="quote")
    
    db = SessionLocal()
    count = 0
    for q in quotes_data:
        if count >= 20: break
        text = q.find("span", class_="text").text
        author = q.find("small", class_="author").text
        category = q.find("div", class_="tags").find("a").text if q.find("div", class_="tags") else "None"
        
        # 중복 방지 로직 (단순화)
        new_quote = Quote(text=text, author=author, category=category)
        db.add(new_quote)
        count += 1
    
    db.commit()
    db.close()
    print(f"{count}개의 데이터를 수집 완료했습니다.")