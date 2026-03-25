from django.shortcuts import render
from django.http import HttpResponse



# 여기에 View 함수를 작성합니다
# View함수 작성 규칙
# 반드시 request(사용자가 보낸 요청정보를 담은 객체)를 첫번째 매개변수로 받아야 하고,
# 반드시 응답을(return)을 돌려줘야 한다.
# 예 : 게시글 목록 보기, 게시글 작성 등

def acounts(request) :
  return HttpResponse("계정입니다")


   