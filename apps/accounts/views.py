from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

    def get_success_url(self):
        user = self.request.user

        if user.role == 'sales':
            return reverse_lazy('dashboard:sales')
        elif user.role == 'production':
            return reverse_lazy('dashboard:production')
        elif user.role == 'rnd':
            return reverse_lazy('dashboard:rnd')
        else:
            return reverse_lazy('dashboard:manager')