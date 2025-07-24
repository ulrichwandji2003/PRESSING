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
        print(fullname, email, password)
  
        Client.objects.create(
            fullname=fullname,
            email=email,
            phone=phone,
            ville=ville,
            quartier=quartier,
            rue=rue,
            password=password # Hachage du mot de passe
        )
        User.objects.create_user(
            username=fullname,
            email=email,
            password=password
        )
        messages.success(request, "Inscription réussie ! Vous pouvez maintenant vous connecter.")
        return redirect('connexion')

    return render(request, "couverture/inscription.html")



def connexion(request):

    if request.method == 'POST':

        # user.backend = 'django.contrib.auth.backends.ModelBackend'
        email = request.POST.get('email') # Utilisez .get() pour éviter KeyError
        password = request.POST.get('password')

        if not email or not password:
            messages.error(request, "Veuillez entrer l'email et le mot de passe.")
            return render(request, "couverture/connexion.html")

        try:
            # Récupérer l'utilisateur par email
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Email ou mot de passe incorrect.")
            return render(request, "couverture/connexion.html")

        # Vérifier le mot de passe directement
        if user.check_password(password):
            login(request, user, backend='django.contrib.auth.backends.ModelBackend') # Connecte l'utilisateur
            messages.success(request, "Connexion réussie !")

            # Logique de redirection après connexion
            if user.email == "ulrichwandji2003@gmail.com":
                return redirect('dashboard') # Redirige vers le tableau de bord admin
            else:
                return redirect('dashboard_client') # Redirige vers le tableau de bord client
        else:
            messages.error(request, "Email ou mot de passe incorrect.")
            # return redirect('dashboard')
        
    return render(request, "couverture/connexion.html")


def logout_user(request):
    logout(request)
    return render(request,'couverture/couverture.html')