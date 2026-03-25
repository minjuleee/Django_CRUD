from django import forms
from .models import Friend


class FriendForm(forms.ModelForm):

    class Meta:
        model = Friend
        fields = ['photo', 'name', 'birthday', 'phone', 'address']

        # 한국어 라벨 설정
        labels = {
            'photo': '사진',
            'name': '이름',
            'birthday': '생일',
            'phone': '전화번호',
            'address': '주소',
        }

        # 각 필드마다 위젯 설정
        widgets = {

            # 이름: 한 줄 텍스트 입력칸
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '이름을 입력하세요',
            }),

            # 생일: 날짜 선택
            'birthday': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),

            # 전화번호: 한 줄 텍스트 입력칸
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '전화번호를 입력하세요',
            }),

            # 주소: 여러 줄 입력칸
            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': '주소를 입력하세요',
                'rows': 3,
            }),

            # 사진: 파일 업로드 입력칸
            'photo': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
        }