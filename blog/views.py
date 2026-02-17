
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404
from .models import Post, Comment
from .serializers import PostSerializer, CommentSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

class IsAuthorOrReadOnly(permissions.BasePermission):
	def has_object_permission(self, request, view, obj):
		if request.method in permissions.SAFE_METHODS:
			return True
		return obj.author == request.user

class PostListCreateView(generics.ListCreateAPIView):
	queryset = Post.objects.filter(is_published=True)
	serializer_class = PostSerializer
	permission_classes = [permissions.IsAuthenticatedOrReadOnly]

	def get_queryset(self):
		if self.request.user.is_authenticated:
			# авторизованный видит свои черновики
			return Post.objects.filter(
				(models.Q(is_published=True)) |
				(models.Q(author=self.request.user))
			).distinct()
		return Post.objects.filter(is_published=True)

	def perform_create(self, serializer):
		serializer.save(author=self.request.user)

class PostRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
	queryset = Post.objects.all()
	serializer_class = PostSerializer
	permission_classes = [IsAuthorOrReadOnly]

class CommentListCreateView(generics.ListCreateAPIView):
	serializer_class = CommentSerializer
	permission_classes = [permissions.IsAuthenticatedOrReadOnly]

	def get_queryset(self):
		post_id = self.kwargs['post_id']
		return Comment.objects.filter(post_id=post_id)

	def perform_create(self, serializer):
		post = get_object_or_404(Post, pk=self.kwargs['post_id'])
		serializer.save(author=self.request.user, post=post)
