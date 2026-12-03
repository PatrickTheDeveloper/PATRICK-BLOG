from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.shortcuts import render,redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post, Comment
from .forms import PostForm, CommentForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

def home(request):
    posts = Post.objects.all().order_by('-created_at')[:3]
    return render(request, 'patrickblog/home.html', {'posts': posts})

class PostListView(ListView):
    model = Post
    template_name = 'patrickblog/post_list.html'
    context_object_name = 'posts'
    ordering = ['-created_at']
    paginate_by = 5

    # code for search button
    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get('q')
        category = self.request.GET.get('category')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(content__icontains=query) |
                Q(author__username__icontains=query) |
                Q(category__name__icontains=query)
            )
        if category:
            queryset = queryset.filter(category__name__iexact=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        context['selected_category'] = self.request.GET.get('category', '')
        from .models import Category
        context['categories'] = Category.objects.all()
        return context

class PostDetailView(DetailView):
    model = Post
    template_name = 'patrickblog/post_detail.html'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        context['comments'] = self.object.comments.all().order_by('-created_at')
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid() and request.user.is_authenticated:
            comment = form.save(commit=False)
            comment.post = self.object
            comment.author = request.user
            comment.save()
            return redirect('post_detail', pk=self.object.pk)
        context = self.get_context_data()
        context['comment_form'] = form
        return self.render_to_response(context)
    

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'patrickblog/post_form.html'
    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Post created successfully!')
        return super().form_valid(form)
    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'patrickblog/post_form.html'
    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Post updated successfully!')
        return super().form_valid(form)
    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author
    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'patrickblog/delete_post.html'
    context_object_name = 'post'
    success_url = reverse_lazy('my_posts')
    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

class MyPostsListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = 'patrickblog/my_posts.html'
    context_object_name = 'posts'
    ordering = ['-created_at']
    def get_queryset(self):
        queryset = Post.objects.filter(author=self.request.user)
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | Q(content__icontains=query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context

# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
# from django.contrib import messages
# from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
# from django.urls import reverse_lazy
# from .models import Post
# from .forms import PostForm

# # HOME - Keep as Function, it's simple
# def home(request):
#     posts = Post.objects.all().order_by('-created_at')[:3]
#     return render(request, 'patrickblog/home.html', {'posts': posts})

# # 1. LIST - Was: def post_list
# class PostListView(ListView):
#     model = Post
#     template_name = 'patrickblog/post_list.html'  # <app>/<template>.html
#     context_object_name = 'posts'  # In template, we will loop {% for post in posts %}
#     ordering = ['-created_at']  # Newest first
#     paginate_by = 5  # BONUS: Show 5 per page, Django does pagination for you!

# class MyPostListView(LoginRequiredMixin,ListView):
#     model = Post
#     template_name = 'patrickblog/my_post.html'  # <app>/<template>.html
#     context_object_name = 'posts'  # In template, we will loop {% for post in posts %}
#     ordering = ['-created_at']  # Newest first
#     paginate_by = 5  # BONUS: Show 5 per page, Django does pagination for you!
#     def get_queryset(self):
#             posts = Post.objects.filter(author=self.user).order_by('-created_at')
#             return render(self, 'patrickblog/my_posts.html', {'posts': posts})
# # 2. DETAIL - Was: def post_detail
# class PostDetailView(DetailView):
#     model = Post
#     template_name = 'patrickblog/post_detail.html'
#     context_object_name = 'post'  # In template, {{ post.title }}
#     template_name = 'patrickblog/detail.html'

# # 3. CREATE - Was: def create_post
# class PostCreateView(LoginRequiredMixin, CreateView):
#     model = Post
#     form_class = PostForm
#     template_name = 'patrickblog/post_form.html'
    # After create, where to go? We use get_success_url

    def form_valid(self, form):
        # This runs BEFORE saving. Set author to logged in user.
        form.instance.author = self.request.user
        messages.success(self.request, 'Post created successfully!')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})

# 4. UPDATE - Was: def update_post
class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'patrickblog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Post updated successfully!')
        return super().form_valid(form)

    def test_func(self):
        # This is the "Only owner can edit" check. Was: if post.author != request.user
        post = self.get_object()
        return self.request.user == post.author

    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})

# 5. DELETE - Was: def delete_post
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'patrickblog/delete_post.html'
    context_object_name = 'post'
    success_url = reverse_lazy('my_posts')  # After delete, go to My Posts

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

# 6. MY POSTS - Keep as Function for now
@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'patrickblog/my_posts.html', {'posts': posts})

class CommentDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Comment
    template_name = 'patrickblog/delete_comment.html'

    def get_success_url(self):
        return reverse_lazy('post_detail', kwargs={'pk': self.object.post.pk})

    def test_func(self):
        comment = self.get_object()
        return self.request.user == comment.author 

def signup(request):
        if request.method == 'POST':
            form = UserCreationForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('login')
        else:
            form = UserCreationForm()
        return render(request, 'patrickblog/signup.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')
# from django.shortcuts import render, get_object_or_404, redirect
# from django.contrib.auth.decorators import login_required
# from django.http import HttpResponseForbidden
# from django.contrib import messages
# from django.contrib.auth.forms import UserCreationForm
# from .models import Post
# from .forms import PostForm

# def signup(request):
#     if request.method == 'POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('login')
#     else:
#         form = UserCreationForm()
#     return render(request, 'patrickblog/signup.html', {'form': form})

# def login_view(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = AuthenticationForm()
#     return render(request, 'patrickblog/login.html', {'form': form})

# def all_posts(request):
#     posts = Post.objects.all().order_by('-created_at')
#     return render(request, 'patrickblog/all_posts.html', {'posts': posts})

# def post_detail(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     return render(request, 'patrickblog/post_detail.html', {'post': post})

# @login_required
# def my_posts(request):
#     posts = Post.objects.filter(author=request.user).order_by('-created_at')
#     return render(request, 'patrickblog/my_posts.html', {'posts': posts})

# @login_required
# def create_post(request):
#     if request.method == 'POST':
#         form = PostForm(request.POST)
#         if form.is_valid():
#             post = form.save(commit=False)
#             post.author = request.user
#             post.save()
#             messages.success(request, 'Post created successfully!')
#             return redirect('my_posts')
#     else:
#         form = PostForm()
#     return render(request, 'patrickblog/create_post.html', {'form': form})

# @login_required
# def edit_post(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     if post.author != request.user:
#         return HttpResponseForbidden("You cannot edit another person's post!")
#     if request.method == 'POST':
#         form = PostForm(request.POST, instance=post)
#         if form.is_valid():
#             form.save()
#             messages.success(request, 'Post updated successfully!')
#             return redirect('my_posts')
#     else:
#         form = PostForm(instance=post)
#     return render(request, 'patrickblog/edit_post.html', {'form': form, 'post': post})

# @login_required
# def delete_post(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     if post.author != request.user:
#         return HttpResponseForbidden("You cannot delete another person's post!")
#     if request.method == 'POST':
#         post.delete()
#         messages.success(request, 'Post deleted successfully!')
#         return redirect('my_posts')
#     return render(request, 'patrickblog/delete_post.html', {'post': post})


# from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# from django.shortcuts import render, get_object_or_404, redirect
# from django.contrib.auth.decorators import login_required
# from django.http import HttpResponseForbidden
# from .models import Post
# from .forms import PostForm
# from django.contrib.auth import login, logout, authenticate

# def all_posts(request):
#     # PUBLIC: Everybody can see, no login needed
#     posts = Post.objects.all().order_by('-created_at')
#     return render(request, 'patrickblog/all_posts.html', {'posts': posts})

# @login_required
# def my_posts(request):
#     # PRIVATE: Only MY posts
#     # filter(author=request.user) = "Give me posts where author is me"
#     posts = Post.objects.filter(author=request.user).order_by('-created_at')
#     return render(request, 'patrickblog/my_posts.html', {'posts': posts})

# @login_required
# def create_post(request):
#     if request.method == 'POST':
#         form = PostForm(request.POST)
#         if form.is_valid():
#             post = form.save(commit=False)
#             # MAGIC LINE: Set owner to whoever is logged in now
#             post.author = request.user
#             post.save()
#             return redirect('my_posts')
#     else:
#         form = PostForm()
#     return render(request, 'patrickblog/create_post.html', {'form': form})

# @login_required
# def edit_post(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     # OWNER CHECK: If you are not the owner, stop you here
#     if post.author != request.user:
#         return HttpResponseForbidden("You cannot edit another person's post!")

#     if request.method == 'POST':
#         form = PostForm(request.POST, instance=post)
#         if form.is_valid():
#             form.save()
#             return redirect('my_posts')
#     else:
#         form = PostForm(instance=post)
#     return render(request, 'patrickblog/edit_post.html', {'form': form, 'post': post})

# @login_required
# def delete_post(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     # OWNER CHECK AGAIN
#     if post.author != request.user:
#         return HttpResponseForbidden("You cannot delete another person's post!")

#     if request.method == 'POST':
#         post.delete()
#         return redirect('my_posts')
#     return render(request, 'patrickblog/delete_post.html', {'post': post})

# def signup_view(request):
#     if request.method == 'POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = UserCreationForm()
#     return render(request, 'patrickblog/signup.html', {'form': form})

# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
# from django.contrib.auth import login, logout, authenticate
# from django.contrib.auth.decorators import login_required
# from .models import Post, Category

# def home(request):
#     categories = Category.objects.all()
#     posts = Post.objects.all().order_by('-created_at')
#     return render(request, 'patrickblog/home.html', {'posts': posts, 'categories': categories})

# def post_detail(request, id):
#     post = get_object_or_404(Post, id=id)
#     return render(request, 'patrickblog/detail.html', {'post': post})

# def signup_view(request):
#     if request.method == 'POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = UserCreationForm()
#     return render(request, 'patrickblog/signup.html', {'form': form})

# def login_view(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             login(request, user)
#             return redirect('home')
#     else:
#         form = AuthenticationForm()
#     return render(request, 'patrickblog/login.html', {'form': form})

# def logout_view(request):
#     logout(request)
#     return redirect('login')



# from django.shortcuts import render
# from .models import Post

# def home(request):
#     posts = Post.objects.all().order_by('-created_at') 
#     return render(request, 'patrickblog/home.html', {'posts': posts})

# from django.shortcuts import render, get_object_or_404
# from .models import Post

# def home(request):
#     posts = Post.objects.all().order_by('-created_at')
#     return render(request, 'patrickblog/home.html', {'posts': posts})

# def post_detail(request, id):
#     post = get_object_or_404(Post, id=id)
#     return render(request, 'patrickblog/detail.html', {'post': post})