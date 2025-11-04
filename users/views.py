from django.shortcuts import render
from users.forms import RegistrationForm, LoginForm
from django.views import View

class RegistrationView(View):
    def get(self, request):
        form = RegistrationForm()
        return render(request, 'register.html', {'form': form})

    def post(self, request):
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'login.html')
        context = {'form': form}

        return render(request, 'register.html', context)


class LoginView(View):
    def get(self, request):
        form = LoginForm()
        context = {'form': form}
        return render(request, 'login.html', context)
    
