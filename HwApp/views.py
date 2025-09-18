from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from HwApp.models import *
# Create your views here.

class LoginPage(View):
    def get(self,request):
        return render(request, "login.html")
    def post(self,request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            obj=LoginTable.objects.get(Username=username,Password=password)
            request.session['user_id']= obj.id
            if obj.Usertype == 'admin':
                return HttpResponse('''<script>alert('Login Successfully');window.location='/AdminDash' </script>''') 
        except:
                return HttpResponse('''<script>alert('Login Successfully');window.location='/AdminDash' </script>''') 

                           
class SendReplyPage(View):
    def get(self,request):
        return render(request, "sendreplay.html")
    
class ViewComplaintPage(View):
    def get(self,request):
        obj = ComplaintTable.objects.all()
        return render(request, "viewcomplaint_reply.html", {'val': obj})
    
class ViewFeedbackPage(View):
    def get(self,request):
        obj =FeedbackTable.objects.all()
        return render(request, "viewfeedback.html",{'val': obj})
    
class ViewUserPage(View):
    def get(self,request):
        obj = UserTable.objects.all()
        return render(request, "viewusers.html",{'val': obj})
    
class DeleteUser(View):
    def get(self,request, id):
        obj = LoginTable.objects.get(id=id)
        obj.delete()
        return redirect('ViewUser')
    
class BlockUser(View):
    def get(self,request,id):
        obj = LoginTable.objects.get(id=id)
        obj.Usertype  = "Blocked"
        obj.save()
        return HttpResponse('''<script>alert('blocked');window.location='/AdminDash' </script>''') 
    
class UnblockUser(View):
    def get(self,request, id):
        obj = LoginTable.objects.get(id=id)
        obj.Usertype  = "user"
        obj.save()
        return HttpResponse('''<script>alert('unblocked');window.location='/AdminDash' </script>''') 
    
class AdminDashPage(View):
    def get(self,request):
        return render(request, "dash.html")