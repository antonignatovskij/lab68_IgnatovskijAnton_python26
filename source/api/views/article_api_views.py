from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from api.serializers import ArticleSerializer
from api.utils import get_random_user
from webapp.models import Article


# Create your views here.

class ArticleMultipleView(APIView):
    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = ArticleSerializer(articles, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = ArticleSerializer(data=request.data)

        if serializer.is_valid():
            author = get_random_user()
            if author is None:
                return Response(
                    {'author': ['В базе нет пользователей, которых можно назначить автором.']},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            serializer.save(author=author)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ArticleSingleView(APIView):
    def get(self, request, *args, **kwargs):
        article = get_object_or_404(Article, id=kwargs['article_id'])
        return Response(ArticleSerializer(article).data)

    def put(self, request, *args, **kwargs):
        article = get_object_or_404(Article, id=kwargs['article_id'])
        serializer = ArticleSerializer(instance=article, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, *args, **kwargs):
        article = get_object_or_404(Article, id=kwargs['article_id'])
        article_pk = article.pk
        article.delete()
        return Response({'article_pk': article_pk}, status=status.HTTP_204_NO_CONTENT)
