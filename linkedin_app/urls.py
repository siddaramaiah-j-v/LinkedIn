from django.urls import path
from . import views


urlpatterns = [

    # Users
    path('users/', views.UserListView.as_view(), name='user-list'),
    path('users/<int:pk>/', views.UserDetailView.as_view(), name='user-detail'),

    # Posts
    path('posts/', views.PostListCreateView.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('posts/<int:post_id>/like/', views.toggle_like_view, name='toggle-like'),
    path('posts/<int:post_id>/comments/', views.post_comments_view, name='post-comments'),

    # Connections
    path('connections/send/<int:user_id>/', views.send_connection_request, name='send-connection'),
    path('connections/respond/<int:connection_id>/', views.respond_connection_request, name='respond-connection'),
    path('connections/my/', views.my_connections_view, name='my-connections'),
    path('connections/requests/', views.connection_requests_view, name='connection-requests'),
]