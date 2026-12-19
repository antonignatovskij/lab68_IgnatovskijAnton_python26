from django.urls import path
from api.views import (
    ArticleMultipleView,
    ArticleSingleView,
    CommentMultipleView,
    CommentSingleView,
)


urlpatterns = [
    path('article/', ArticleMultipleView.as_view(), name='articles_multiple'),
    path('article/<int:article_id>/', ArticleSingleView.as_view(), name='article_single'),
    path('article/<int:article_id>/comment/', CommentMultipleView.as_view(), name='comment_multiple'),
    path('article/<int:article_id>/comment/<int:comment_id>/', CommentSingleView.as_view(), name='comment_single'),
    # path('article/add/', ArticleCreateView.as_view(), name='article_create'),
    # path('article/<int:pk>/', ArticleView.as_view(), name='article_view'),
    # path('article/<int:pk>/update/', ArticleUpdateView.as_view(), name='article_update'),
    # path('article/<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),
    # path('article/<int:pk>/comment/add/', CommentCreateView.as_view(), name='comment_create'),
    # path("comment/<int:pk>/update/", CommentUpdateView.as_view(), name="comment_update"),
    # path("comment/<int:pk>/delete/", CommentDeleteView.as_view(), name="comment_delete"),
    # path('article/<int:pk>/like/add/', LikeView.as_view(), name='like_add'),
    # path('article/<int:pk>/like/delete/', LikeView.as_view(), name='like_delete'),
    # path('comment/<int:pk>/like/delete/', CommentLikeView.as_view(), name='comment_like_delete'),
    # path('comment/<int:pk>/like/add/', CommentLikeView.as_view(), name='comment_like_add'),
]
