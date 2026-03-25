from django.urls import path
# . 은 현재 폴더를 의미한다. board/views.py 파일을 가져와라 라는 의미
from . import views

# app_name = 'friend'

urlpatterns = [
  path('', views.friend_list, name='friend_list'),                     # 친구목록
  path('friend/add', views.friend_add, name='friend_add'),             # 친구등록
  path('<int:pk>/', views.friend_detail, name='friend_detail'),        # 친구상세
  path('edit/<int:pk>/', views.friend_edit, name='friend_edit'),       # 친구수정
  path('remove/<int:pk>/', views.friend_remove, name='friend_remove'), # 친구삭제  
]
