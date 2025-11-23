from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def features(request):
    return render(request, 'features.html')
def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')


from django.shortcuts import render
from django.core.files.storage import FileSystemStorage

def upload_image(request):
    if request.method == "POST":
        image = request.FILES["cropImage"]
        fs = FileSystemStorage()
        filename = fs.save(image.name, image)
        image_url = fs.url(filename)

        # AI model logic can be added here
        result = "Your crop analysis result will appear here."

        return render(request, "upload.html", {
            "image_url": image_url,
            "result": result
        })

    return render(request, "upload.html")


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout


# --- Signup Backend ---
def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Account created successfully! Login now.")
        return redirect("login")

    return render(request, "signup.html")


# --- Login Backend ---
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("index")   # Redirect after login
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")


# --- Logout Backend ---
def logout_view(request):
    logout(request)
    return redirect("login")
