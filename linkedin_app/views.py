from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404, render
from django.db.models import Q
from .models import User, Post, Comment, Like, Connection
from .serializers import (UserSerializer, PostSerializer, CommentSerializer, ConnectionSerializer, ProfileSerializer)


# User Views
class UserListView(generics.ListAPIView):
    serializer_class = UserSerializer

    def get_queryset(self):
        user = self.request.user

        # Get all accepted connections (both directions)
        connected_users = Connection.objects.filter(
            Q(from_user=user) | Q(to_user=user),
            status='accepted'
        ).values_list('from_user', 'to_user')

        # Flatten user IDs and exclude self
        connected_user_ids = set()
        for from_id, to_id in connected_users:
            connected_user_ids.update([from_id, to_id])
        connected_user_ids.discard(user.id)

        # Return users who are not connected and not self
        return User.objects.exclude(id__in=connected_user_ids).exclude(id=user.id)


class UserDetailView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer


# Post Views
class PostListCreateView(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        # Show posts from user and their connections
        user = self.request.user
        connected_users = Connection.objects.filter(
            Q(from_user=user, status='accepted') |
            Q(to_user=user, status='accepted')
        ).values_list('from_user', 'to_user')

        connection_ids = set()
        for from_user, to_user in connected_users:
            connection_ids.add(from_user if from_user != user.id else to_user)
        connection_ids.add(user.id)

        return Post.objects.filter(author__id__in=connection_ids).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)



# Like Views
@api_view(['POST'])
def toggle_like_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)

    if not created:
        like.delete()
        return Response({'liked': False, 'likes_count': post.likes.count()})
    return Response({'liked': True, 'likes_count': post.likes.count()})


# Comment Views
@api_view(['GET', 'POST'])
def post_comments_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'GET':
        comments = Comment.objects.filter(post=post).order_by('-created_at')
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = CommentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(author=request.user, post=post)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Connection Views
@api_view(['POST'])
def send_connection_request(request, user_id):
    to_user = get_object_or_404(User, id=user_id)

    if to_user == request.user:
        return Response({'error': 'Cannot connect to yourself'},
                        status=status.HTTP_400_BAD_REQUEST)

    connection, created = Connection.objects.get_or_create(
        from_user=request.user,
        to_user=to_user
    )

    if created:
        return Response({'message': 'Connection request sent'})
    return Response({'message': 'Connection request already exists'})


@api_view(['POST'])
def respond_connection_request(request, connection_id):
    connection = get_object_or_404(Connection, id=connection_id, to_user=request.user)
    action = request.data.get('action')

    if action == 'accept':
        connection.status = 'accepted'
        connection.save()
        return Response({'message': 'Connection accepted'})
    elif action == 'decline':
        connection.status = 'declined'
        connection.save()
        return Response({'message': 'Connection declined'})

    return Response({'error': 'Invalid action'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def my_connections_view(request):
    connections = Connection.objects.filter(
        Q(from_user=request.user, status='accepted') |
        Q(to_user=request.user, status='accepted')
    )
    serializer = ConnectionSerializer(connections, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def connection_requests_view(request):
    requests = Connection.objects.filter(to_user=request.user, status='pending')
    serializer = ConnectionSerializer(requests, many=True)
    return Response(serializer.data)
