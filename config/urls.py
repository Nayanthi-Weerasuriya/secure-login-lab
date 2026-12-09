"""
URL configuration for config project.

from allauth.mfa.adapter import get_adapter
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import include, path


@login_required(login_url="account_login")
def dashboard(request):
    if not get_adapter().is_mfa_enabled(request.user, types=["totp"]):
        return redirect("mfa_index")
    return HttpResponse("<h1>Private dashboard</h1><p>You are signed in.</p>")


urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("accounts/", include("allauth.urls")),
]The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('accounts/',include("allauth.urls")),
]
