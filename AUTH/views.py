from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Client
# from django.contrib.auth.hashers import make_password

def inscription(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        ville = request.POST.get('ville')
        quartier = request.POST.get('quartier')
        rue = request.POST.get('rue')
        password = request.POST.get('password')
      

        if Client.objects.filter(email=email).exists():
            messages.error(request, "Cet email est déjà utilisé.")
            return render(request, "couverture/inscription.html")
        
        
        user= User.objects.create_user(
            email=email,
            username=fullname,
            password=password,
        )
  
        client=Client.objects.create(
            user=user,
            email=email,
            phone=phone,
            ville=ville,
            quartier=quartier,
            rue=rue,
            password=password,
            username=fullname,
        )
        
        messages.success(request, "Inscription réussie ! Vous pouvez maintenant vous connecter.")
        return redirect('connexion')

    return render(request, "couverture/inscription.html")



def connexion(request):

    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password')

        if not email or not password:
            messages.error(request, "Veuillez entrer l'email et le mot de passe.")
            return render(request, "couverture/connexion.html")

        # Authentification (Django utilisera USERNAME_FIELD = 'email')
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Connexion réussie !")

            if user.email == "ulrichwandji2003@gmail.com":
                return redirect('dashboard')
            else:
                return redirect('dashboard_client')
        else:
            messages.error(request, "Email ou mot de passe incorrect.")
            return render(request, "couverture/connexion.html")

        
    return render(request, "couverture/connexion.html")


def logout_user(request):
    logout(request)
    return render(request,'couverture/couverture.html')