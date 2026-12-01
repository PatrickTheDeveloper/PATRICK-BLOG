from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'category', 'image']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Write a comment...'}),
        }

# from django import forms
# from .models import Post

# class PostForm(forms.ModelForm):
#     class Meta:
#         model = Post
#         fields = ['title', 'content', 'category']

# from django import forms
# from .models import Post

# class PostForm(forms.ModelForm):
#     class Meta:
#         model = Post
#         fields = ['title', 'content', 'category']
#         widgets = {
#             'title': forms.TextInput(attrs={'placeholder': 'Enter post title...', 'style': 'width: 20%; padding: 8px;'}),
#             'content': forms.Textarea(attrs={'placeholder': 'Write your story here...', 'rows': 5, 'style': 'width: 30%; padding: 8px;'}),
#             'category': forms.TextInput(attrs={'placeholder': 'e.g. Tech, Sport, Life', 'style': 'width: 100%; padding: 8px;'}),
#         }

# from django import forms
# from .models import Post

# class PostForm(forms.ModelForm):
#     class Meta:
#         model = Post
#         fields = ['title', 'content', 'category']