from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.db.utils import IntegrityError
from django.contrib.auth import authenticate,logout,login
from .models import Product

# Create your views here.
def home(request):
    context={}
    products=Product.objects.all()
    context["products"]=products
    return render(request,"home.html", context)
   
def about(request):
    return render(request,"about.html")

def contact(request):
    return render(request,"contact.html")

def register(request):
    context = {}
    if request.method != "POST":
        return render(request, "register.html")  # show the form on GET

    nm = request.POST.get("username", "").strip()
    em = request.POST.get("email", "").strip()
    p = request.POST.get("password")
    cp = request.POST.get("cpassword")

    if not nm or not em or not p or not cp:
        context["error"] = "All fields are required !!"
    elif p != cp:
        context["error"] = "Password and Confirm Password does not match!!"
    elif len(p) < 8:
        context["error"] = "Password must contain at least 8 characters!!"
    elif User.objects.filter(email__iexact=em).exists():
        context["error"] = "Email already exists."
    else:
        try:
            User.objects.create_user(username=nm, email=em, password=p)  # already saves
            return redirect("login")
        except IntegrityError:
            context["error"] = "Username already exists."

    return render(request, "register.html", context)


def ulogin(request):
    context={}
    if request.method=="POST":
        nm=request.POST.get("username") # Use .get() and lowercase for 'username'
        p=request.POST.get("password")  # Use .get() and lowercase for 'password'

        if not nm or not p:
            context["error"]="All fields are required !!"
            return render(request,"login.html",context)
        else:
            u = authenticate(username=nm, password=p) # Correct arguments
            if u is not None: # Use 'is not None' for checking None
                login(request,u)
                return redirect('home') # Assuming 'home' is the name of your home URL pattern
            else:
                context['error']="Username and password not matched"
                return render(request,'login.html',context)
    else:
        return render(request,"login.html", context)

def ulogout(request):
    logout(request)
    return redirect('home')
