from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template.loader import render_to_string

from .models import Post

from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    posts = Post.objects.select_related("author").order_by("-created_at")
    return render(request, "home.html", {"posts": posts})


def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post.likes += 1
    post.save()

    html = render_to_string(
        "partials/like_button.html",
        {"post": post},
        request=request
    )
    return HttpResponse(html)

from django.contrib.auth.decorators import login_required

@login_required
def create_post(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")

        Post.objects.create(
            author=request.user,
            title=title,
            content=content
        )

        posts = Post.objects.select_related("author").order_by("-created_at")
        return render(request, "partials/post_list.html", {"posts": posts})

    return render(request, "partials/create_post_modal.html")
from .models import Comment
from django.contrib.auth.decorators import login_required


@login_required
def load_comments(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.select_related("author").order_by("created_at")
    return render(request, "partials/comments.html", {
        "post": post,
        "comments": comments
    })


@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    text = request.POST.get("text")

    if text:
        Comment.objects.create(
            post=post,
            author=request.user,
            text=text
        )

    comments = post.comments.select_related("author").order_by("created_at")
    return render(request, "partials/comments.html", {
        "post": post,
        "comments": comments
    })


