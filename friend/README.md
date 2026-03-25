# 📒 Friend Address Book (Django)

## 📌 프로젝트 개요

본 프로젝트는 Django 기반으로 구현한 **친구 주소록 관리 웹 애플리케이션**이다.
사용자는 친구 정보를 등록, 조회, 수정, 삭제(CRUD)할 수 있으며,
모든 데이터 처리 과정에서 **PRG(Post/Redirect/Get) 패턴**을 적용하였다.

---

## 🛠 사용 기술

* Backend: Django
* Frontend: HTML5, CSS, Bootstrap, jQuery
* Database: MariaDB

---

## 📁 프로젝트 구조

```
django-blog/
│
├── mysite/
│   ├── settings.py
│   ├── urls.py
│
├── friend/
│   ├── migrations/
│   ├── templates/
│   │   └── friend/
│   │       ├── friend_list.html
│   │       ├── friend_detail.html
│   │       ├── friend_form.html
│   │       └── friend_edit.html
│   │
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
│
└── manage.py
```

---

## 📌 주요 기능

### 1. 친구 목록 조회

* URL: `/friend/`
* 전체 친구 목록을 테이블 형태로 출력
* 이름 클릭 시 상세 페이지로 이동

---

### 2. 친구 등록

* URL: `/friend/add`
* 입력 항목:

  * 이름
  * 생일
  * 전화번호 (중복 불가)
  * 주소
  * 사진
* POST 방식으로 처리
* 등록 후 목록 페이지로 redirect

---

### 3. 친구 상세 조회

* URL: `/friend/<int:pk>/`
* 출력 항목:

  * 친구 번호
  * 이름
  * 사진
  * 전화번호
  * 생일
  * 주소

---

### 4. 친구 수정

* URL: `/friend/edit/<int:pk>/`
* 수정 가능 항목:

  * 이름
  * 전화번호
  * 주소
  * 사진
* POST 방식 처리
* 수정 후 상세 페이지로 redirect

---

### 5. 친구 삭제

* URL: `/friend/remove/<int:pk>/`
* POST 방식으로 삭제 처리
* 삭제 시 이미지 파일도 함께 삭제
* 삭제 후 목록 페이지로 redirect

---

## 🔄 PRG 패턴 적용

본 프로젝트는 데이터 변경 작업(등록/수정/삭제) 이후 반드시 redirect를 수행하여
브라우저 새로고침 시 중복 요청이 발생하지 않도록 설계하였다.

예시:

```python
return redirect('friend_list')
```

---

## 🗂 모델 설계

```python
class Friend(models.Model):
    name = models.CharField(max_length=50)
    birthday = models.DateField()
    phone = models.CharField(max_length=20, unique=True)
    address = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='friend/', blank=True, null=True)
```

---

## 🔗 URL 패턴

| 기능 | URL                              |
| --  | -------------------------------- |
| 목록 | /friend/                         |
| 등록 | /friend/add                      |
| 상세 | /friend/[int:pk](int:pk)/        |
| 수정 | /friend/edit/[int:pk](int:pk)/   |
| 삭제 | /friend/remove/[int:pk](int:pk)/ |

---

## 💡 특징

* Django MTV 패턴 기반 구조
* Bootstrap을 활용한 UI 구성
* 이미지 업로드 및 파일 삭제 처리
* 전화번호 중복 방지 (unique 설정)
* URL reverse (`{% url %}`) 사용으로 유지보수 용이

---

## 🚀 실행 방법

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 📌 결과

본 프로젝트를 통해 Django의 CRUD 구현, URL 설계, Form 처리,
파일 업로드 및 PRG 패턴에 대한 이해를 향상시킬 수 있었다.
