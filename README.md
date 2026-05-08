#  FastAPI 기반 격언 관리 및 분석 시스템

##  프로젝트 소개

본 프로젝트는 `quotes.toscrape.com` 웹사이트에서 격언 데이터를 수집하고,  
SQLite 데이터베이스에 저장한 뒤 FastAPI와 Gradio를 활용하여  
CRUD 기능 및 데이터 분석 기능을 제공하는 웹 시스템입니다.

사용자는 웹 UI를 통해 격언 데이터를 조회하고 추가할 수 있으며,  
작가별 격언 개수 분석 그래프를 실시간으로 확인할 수 있습니다.

---

##  사용 기술

- Python
- FastAPI
- Gradio
- SQLite3
- SQLAlchemy
- BeautifulSoup4
- Pandas
- Matplotlib
- ngrok

---

##  주요 기능

### 데이터 수집 (Crawling)
- quotes.toscrape.com 에서 격언 수집
- SQLite 데이터베이스 저장

###  CRUD API
- Create
- Read
- Update
- Delete

###  Swagger API 문서
- `/docs` 자동 지원

###  데이터 분석
- 작가별 격언 빈도수 시각화
- Pandas + Matplotlib 사용

###  웹 UI
- Gradio 기반 사용자 인터페이스 제공

---

##  서비스 주소

###  Gradio UI
```bash
https://evasion-procurer-askew.ngrok-free.dev/ui
```

###  Swagger API 문서
```bash
https://evasion-procurer-askew.ngrok-free.dev/docs
```

---

##  실행 방법

```bash
pip install -r requirements.txt
```

```bash
py main.py
```

---

##  프로젝트 구조

```text
project/
│
├── main.py
├── database.py
├── crawler.py
├── quotes.db
├── requirements.txt
└── README.md
```

---

##  개발자

Kyungbok University  
Big Data Department  
FastAPI Midterm Project
