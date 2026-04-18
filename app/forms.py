from django.contrib.auth.forms import AuthenticationForm


class SGEAuthenticationForm(AuthenticationForm):
    error_messages = {
        'invalid_login': 'Usuário ou senha incorretos. Verifique suas credenciais e tente novamente.',
        'inactive': 'Esta conta está desativada.',
    }
