from django.shortcuts import render, redirect
from django.views.generic import View
from api.forms import AIChatForm
from api.models import AIResponse
from api.openai_client import OpenAIClient
from django.contrib.auth.decorators import login_required
import  json
from .utils import decode_escapes
from dataclasses import asdict
from langchain_ai.langchain_client import LangChainAIClient


class HomePageViewByOpenAI(View):
    def get(self, request):
        form = AIChatForm(initial={"user": request.user})
        responses = AIResponse.objects.filter(user=request.user).order_by('-date')[:5]
       
        content = {
            "form" : form,
            "responses" : responses,
        }
        
        return render(request,"homepage/home.html", context = content)
    
    
    def post(self, request):
        form = AIChatForm(request.POST)
        if form.is_valid():
            prompt = form.cleaned_data["prompt"]
            client = OpenAIClient()
            response = client.create_chat_completion(user_ms = prompt, user=request.user)
            response_save = AIResponse.objects.create(prompt=prompt, user = request.user, openai_answer  = response, role = request.user.skill, client = "OpenAI")
            response_save.save()
            form = AIChatForm(initial={"user": request.user})
            responses = AIResponse.objects.filter(user=request.user).order_by('-date')[:5 ]
        
            content = {
            "form" : form,
            "responses" : responses,
            "last": response,
            }
            return render(request,"homepage/home.html", context = content)
            
            
class HomePageViewByLangChain(View):
    def get(self, request):
        form = AIChatForm(initial={"user": request.user})
        responses = AIResponse.objects.filter(user=request.user).order_by('-date')[:5]
       
        content = {
            "form" : form,
            "responses" : responses,
        }
        
        return render(request,"homepage/home.html", context = content)
    
    
    def post(self, request):
        form = AIChatForm(request.POST)
        if form.is_valid():
            prompt = form.cleaned_data["prompt"]
            client = LangChainAIClient(request.user)
            response = client.start_chatting(question= prompt)
            response_save = AIResponse.objects.create(prompt=prompt, user = request.user, openai_answer  = response, role = request.user.skill, client = "LangChain")
            response_save.save()
            form = AIChatForm(initial={"user": request.user})
            responses = AIResponse.objects.filter(user=request.user).order_by('-date')[:5 ]
        
            content = {
            "form" : form,
            "responses" : responses,
            "last": response,
            }
            return render(request,"homepage/home.html", context = content)