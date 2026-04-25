from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Category, Comment
from .forms import PostForm


def index(request):
    return render(request, 'index.html')


def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    categories = Category.objects.all()

    cat_id = request.GET.get('category')
    if cat_id:
        posts = posts.filter(category_id=cat_id)

    return render(request, 'post_list.html', {
        'posts': posts,
        'categories': categories
    })


def add_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'add_post.html', {'form': form})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all() # related_name='comments' арқылы аламыз

    if request.method == 'POST':
        author = request.POST.get('author')
        text = request.POST.get('text')
        if author and text:
            Comment.objects.create(post=post, author=author, text=text)
            return redirect('post_detail', pk=post.pk)

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments
    })