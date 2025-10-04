from django import forms
from .models import Tweet
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User 

class tweetform(forms.ModelForm):
    class Meta:   # MUST be capital M
        model = Tweet
        fields = ['text', 'photo']

class UserRegistrationform(UserCreationForm):
    email=forms.EmailField()
    class Meta:
        model=User
        fields=('username','email','password1','password2')
    


    

    
