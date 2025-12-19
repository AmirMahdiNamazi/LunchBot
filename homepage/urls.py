from django.urls import path
from .views import HomePageViewByOpenAI, HomePageViewByLangChain

urlpatterns = [
    path("", HomePageViewByOpenAI.as_view(), name="home"),
    path("lc/", HomePageViewByLangChain.as_view(), name="home_langchain")
]
