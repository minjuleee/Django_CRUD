# 📝 Django CRUD Project

Django 기반의 기본 CRUD(Create, Read, Update, Delete) 기능을 구현한 웹 애플리케이션입니다.

---

## 🚀 프로젝트 소개

이 프로젝트는 Django를 활용하여 게시판(board)과 친구(friend) 관리 기능을 구현한 웹 서비스입니다.
사용자는 게시글을 생성, 조회, 수정, 삭제할 수 있으며 친구 정보를 관리할 수 있습니다.

---

## 🎯 프로젝트 목적

Django의 MVT 패턴을 이해하고 CRUD 기능 구현을 통해 웹 개발 기본기를 학습하기 위함.

---

## 🛠 기술 스택

* Python 3.x
* Django
* HTML / CSS (Bootstrap)
* SQLite

---

## 📂 프로젝트 구조

```
django-blog/
│
├── board/              # 게시판 앱
│   ├── models.py       # 게시글 모델
│   ├── views.py        # 게시글 로직
│   ├── urls.py
│   ├── templates/
│
├── friend/             # 친구 관리 앱
│   ├── models.py       # 친구 정보 모델
│   ├── views.py        # 친구 CRUD 로직
│   ├── urls.py
│   ├── templates/
│
├── mysite/             # 프로젝트 설정
│   ├── settings.py
│   ├── urls.py
│
├── db.sqlite3
├── manage.py
└── README.md
```

---

## ⚙️ 실행 방법

### 1. 가상환경 생성 및 활성화

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. 패키지 설치

```bash
pip install django
```

### 3. 마이그레이션

```bash
python manage.py migrate
```

### 4. 서버 실행

```bash
python manage.py runserver
```

### 5. 접속

```
http://127.0.0.1:8000/
```

---

## ✨ 주요 기능

### 📌 Board (게시판)

* 게시글 목록 조회
* 게시글 상세 보기
* 게시글 작성
* 게시글 수정
* 게시글 삭제

### 📌 Friend (친구 관리)

* 친구 목록 조회
* 친구 정보 등록
* 친구 정보 수정
* 친구 삭제

---

## 📌 URL 구조

### Board

| 기능 | URL                |
| -- | ------------------ |
| 목록 | /board/            |
| 상세 | `/board/<id>/`     |
| 작성 | /board/create      |
| 수정 | /board/<id>/edit   |
| 삭제 | /board/<id>/delete |

### Friend

| 기능 | URL                 |
| -- | ------------------- |
| 목록 | /friend/            |
| 상세 | `/friend/<id>/`       |
| 추가 | /friend/add         |
| 수정 | /friend/<id>/edit   |
| 삭제 | /friend/<id>/remove |

---

## ⚠️ 주의사항

* DEBUG=True는 개발 환경에서만 사용
* 배포 시 환경변수(.env) 사용 권장
* 파일 업로드 시 삭제 로직 확인 필요

---

## 📈 향후 개선

* 로그인 / 회원가입 기능 추가
* 댓글 기능 추가
* REST API 확장
* Docker 배포

---

## 👩‍💻 Author

* minju
