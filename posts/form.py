from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model =Post
        exclude = ['author']
      #  fields = ['title', 'content','active', 'image']
     #   fields = '__all__'

