from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import PostListView, PostDetailView, PostCreateView, PostUpdateView, PostDeleteView, MyPostsListView,CommentDeleteView


urlpatterns = [
    path('', views.home, name='home'),
    path('posts/', PostListView.as_view(), name='post_list'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('create/', PostCreateView.as_view(), name='create_post'),
    path('post/<int:pk>/edit/', PostUpdateView.as_view(), name='update_post'),
    path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='delete_post'),
    path('my-posts/', MyPostsListView.as_view(), name='my_posts'),
    path('comment/<int:pk>/delete/', CommentDeleteView.as_view(), name='comment_delete'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='patrickblog/login.html'), name='login'),
    # path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('logout/', views.logout_view, name='logout'),
]

# from django.urls import path
# from . import views
# from .views import PostListView,MyPostListView, PostDetailView, PostCreateView, PostUpdateView, PostDeleteView

# urlpatterns = [
#     path('', views.home, name='home'),
#     path('posts/', PostListView.as_view(), name='all_posts'),
#     path('posts/', MyPostListView.as_view(), name='my_posts'),
#     path('post/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
#     path('create/', PostCreateView.as_view(), name='create_post'),
#     path('post/<int:pk>/edit/', PostUpdateView.as_view(), name='edit_post'),
#     path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='delete_post'),
#     # path('my-posts/', views.my_posts, name='my_posts'),
# ]
# from django.urls import path
# from . import views

# urlpatterns = [
#     path('signup/', views.signup, name='signup'),
#     path('', views.all_posts, name='all_posts'),
#     path('post/<int:pk>/', views.post_detail, name='post_detail'),
#     path('my-posts/', views.my_posts, name='my_posts'),
#     path('create/', views.create_post, name='create_post'),
#     path('edit/<int:pk>/', views.edit_post, name='edit_post'),
#     path('delete/<int:pk>/', views.delete_post, name='delete_post'),
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.all_posts, name='home'),
#     path('my-posts/', views.my_posts, name='my_posts'),
#     path('create/', views.create_post, name='create_post'),
#     path('edit/<int:pk>/', views.edit_post, name='edit_post'),
#     path('delete/<int:pk>/', views.delete_post, name='delete_post'),
#     path('signup/', views.signup_view, name='signup'),
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name='home'),
#     path('post/<int:id>/', views.post_detail, name='post_detail'),
#     path('signup/', views.signup_view, name='signup'),
#     path('login/', views.login_view, name='login'),
#     path('logout/', views.logout_view, name='logout'),
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name='home'),
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name='home'),
#     path('post/<int:id>/', views.post_detail, name='post_detail'),
# ]