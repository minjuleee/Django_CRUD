from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
import datetime
from friend.models import Friend
from .forms import FriendForm
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
# from .models import FriendView
import os

# Create your views here.
def friend_list(request) : 
    friends = Friend.objects.all(); 
    context = {
        'friends' : friends  
    }  
    return render(request, 'friend/friend_list.html', context) 
  
def friend_detail(request, pk):
    friend = Friend.objects.filter(id=pk).first()
    # filter는 없으면 None 반환, get()은 없으면 예외발생(에러페이지)

    if friend is None:   # 친구 정보가 없으면...
        output = """
        <script>
            alert('존재하지 않는 친구입니다!');
            location.href='/friend/';
        </script>
        """
        return HttpResponse(output)

    # 친구 정보가 존재하면
    context = {
        'friend': friend
    }

    return render(request, 'friend/friend_detail.html', context)
    
def friend_add(request):
    if request.method == 'POST':
        form = FriendForm(request.POST, request.FILES)

        if form.is_valid():
            friend = form.save()
            return redirect('friend_list')

        else:   # GET
            # 전화번호 중복 에러 체크
            if 'phone' in form.errors:
                return render(request, 'friend/friend_form.html', {
                    'form': form,
                    'phone_error': '이미 있는 전화번호입니다.'
                })

    else:
        form = FriendForm()

    return render(request, 'friend/friend_form.html', {'form': form})

def friend_edit(request, pk) :
  friend = get_object_or_404(Friend, id=pk) 
  if request.method == 'POST' :
    form = FriendForm(request.POST, request.FILES, instance=friend) 
    if form.is_valid() :
      form.save()   
      return redirect('friend_detail', pk=friend.id) 
  else : 
    form = FriendForm(instance=friend)  
    
  return render(request, 'friend/friend_edit.html', {'form' : form, 'friend' : friend })

def friend_remove(request, pk) :
  friend = get_object_or_404(Friend, id=pk)
  
  if request.method == 'POST' :  # POST 요청인 경우에만 삭제 될 수 있도록
    if friend.photo :   # 첨부된 이미지가 있다면
      if os.path.isfile(friend.photo.path) :
        os.remove(friend.photo.path)

    friend.delete()   # DB에서 레코드 삭제
      
    return redirect('friend_list')