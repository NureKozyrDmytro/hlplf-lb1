from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .models import Article


class ArticleListView(ListView):
    model = Article
    context_object_name = "articles"
    template_name = "articles/article_list.html"


class ArticleDetailView(DetailView):
    model = Article
    template_name = "articles/article_detail.html"


class ArticleCreateView(LoginRequiredMixin, CreateView):
    model = Article
    fields = ["title", "text", "publication_date"]
    template_name = "articles/article_form.html"


class ArticleUpdateView(LoginRequiredMixin, UpdateView):
    model = Article
    fields = ["title", "text", "publication_date"]
    template_name = "articles/article_form.html"


class ArticleDeleteView(LoginRequiredMixin, DeleteView):
    model = Article
    success_url = reverse_lazy("article_list")
    template_name = "articles/article_confirm_delete.html"


class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("article_list")
    template_name = "registration/signup.html"

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

# Create your views here.
