from django.shortcuts import render
from django.views import View
# Create your views here.

class LoginPage(View):
    def get(self,request):
        return render(request, "login.html")
class SendReplyPage(View):
    def get(self,request):
        return render(request, "sendreplay.html")
class ViewComplaintPage(View):
    def get(self,request):
        return render(request, "viewcomplaint_reply.html")
class ViewFeedbackPage(View):
    def get(self,request):
        return render(request, "viewfeedback.html")
class ViewUserPage(View):
    def get(self,request):
        return render(request, "viewusers.html")
