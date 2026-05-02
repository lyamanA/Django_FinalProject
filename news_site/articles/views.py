from django.shortcuts import render, get_object_or_404
from .models import Article, Vote
from django.shortcuts import redirect
from .forms import ArticleForm
from django.contrib.auth.decorators import login_required

def index(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'articles/index.html', {'articles': articles})

def detail(request, id):
    article = get_object_or_404(Article, id=id)
    return render(request, 'articles/detail.html', {'article': article})


@login_required
def like(request, id):
    article = get_object_or_404(Article, id=id)
    vote, created = Vote.objects.get_or_create(
        user=request.user, article=article,
        defaults={'vote': 'like'}
    )
    if not created:
        if vote.vote == 'like':
            # уже лайкал — снимаем лайк
            vote.delete()
            article.likes -= 1
        else:
            # был дизлайк — меняем на лайк
            vote.vote = 'like'
            vote.save()
            article.likes += 1
            article.dislikes -= 1
    else:
        article.likes += 1
    article.save()
    return redirect('detail', id=id)

@login_required
def dislike(request, id):
    article = get_object_or_404(Article, id=id)
    vote, created = Vote.objects.get_or_create(
        user=request.user, article=article,
        defaults={'vote': 'dislike'}
    )
    if not created:
        if vote.vote == 'dislike':
            # уже дизлайкал — снимаем
            vote.delete()
            article.dislikes -= 1
        else:
            # был лайк — меняем на дизлайк
            vote.vote = 'dislike'
            vote.save()
            article.dislikes += 1
            article.likes -= 1
    else:
        article.dislikes += 1
    article.save()
    return redirect('detail', id=id)

@login_required
def create_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.save()
            return redirect('index')
    else:
        form = ArticleForm()

    return render(request, 'articles/create.html', {'form': form})