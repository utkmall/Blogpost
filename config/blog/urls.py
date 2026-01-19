from django.urls import path
from .views import home, like_post, create_post,load_comments, add_comment

urlpatterns = [
    path("", home, name="home"),
    path("posts/<int:post_id>/like/", like_post, name="like-post"),
    path("posts/create/", create_post, name="create-post"),
    path("posts/<int:post_id>/comments/", load_comments, name="load-comments"),
    path("posts/<int:post_id>/comments/add/", add_comment, name="add-comment"),

]

