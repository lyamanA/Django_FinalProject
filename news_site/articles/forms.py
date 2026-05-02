from django import forms
from .models import Article, Category


class ArticleForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label="— Без категории —"
    )

    class Meta:
        model = Article
        fields = ['title', 'category', 'content', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Заголовок *'}),
            'content': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 14, 'placeholder': 'Начните писать...'}),
        }