from rest_framework import status
from rest_framework.generics import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from api.serializers import CommentSerializer
from api.utils import get_random_user
from webapp.models import Article, Comment


class CommentMultipleView(APIView):
    def get(self, request, *args, **kwargs):
        article = get_object_or_404(Article, id=kwargs.get('article_id'))
        serializer = CommentSerializer(article.comments.all(), many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs['article_id'])
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(article=article, author=get_random_user())
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CommentSingleView(APIView):
    def get(self, request, *args, **kwargs):
        comment = get_object_or_404(
            Comment, pk=kwargs['comment_id'], article_id=kwargs['article_id']
        )
        serializer = CommentSerializer(comment)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, *args, **kwargs):
        comment = get_object_or_404(
            Comment, pk=kwargs['comment_id'], article_id=kwargs['article_id']
        )
        serializer = CommentSerializer(comment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, *args, **kwargs):
        article = get_object_or_404(Article, id=kwargs.get('article_id'))
        comment = get_object_or_404(Comment, id=kwargs.get('comment_id'))
        comment_pk = comment.pk
        comment.delete()
        return Response({'comment_pk': comment_pk}, status=status.HTTP_204_NO_CONTENT)





