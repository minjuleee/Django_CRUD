from django.db import models

# Create your models here.
# 번호: id (기본키, pk)
# 이름: name
# 생일: birthday
# 전화번호: phone
# 주소: address
# 친구 사진: photo

class Friend(models.Model):

    id = models.AutoField(
        primary_key=True,
        verbose_name='번호'
    )

    name = models.CharField(
        max_length=50,
        verbose_name='이름'
    )

    birthday = models.DateField(
        verbose_name='생일'
    )

    phone = models.CharField(
        max_length=20,
        unique=True,
        verbose_name='전화번호'
    )

    address = models.CharField(
        max_length=255,
        verbose_name='주소'
    )

    photo = models.ImageField(
        upload_to='images/',
        blank=True,
        null=True,
        verbose_name='친구 사진'
    )

    def __str__(self):
        return self.name