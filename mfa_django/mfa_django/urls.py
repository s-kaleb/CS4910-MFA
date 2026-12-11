from django.contrib import admin
from django.urls import path
from .views import (
    home,
    landing,
    login_view,
    signup,
    verify,
    logout_view,
    setup_authenticator,
    confirm_authenticator,
    authenticator_login,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    # landing page for new users and users who are not logged in
    path('welcome/', landing, name='landing'),
    # login page for existing users
    path('login/', login_view, name='login'),
    # sign-up page for new users
    path('signup/', signup, name='signup'),
    # verfication page for users to enter the code they received via email (or terminal output)
    path('verify/', verify, name='verify'),
    # used to redirect a user to the langing page after loggging out
    path('logout/', logout_view, name='logout'),
    # setup page for the user to configure Google Authenticator
    path('authenticator/setup/', setup_authenticator, name='setup_authenticator'),
    # confirm the user's Google Authenticator setup by verifying a six-digit TOTP code
    path('authenticator/confirm/', confirm_authenticator, name='confirm_authenticator'),
    # login page for users to authenticate with Google Authenticator
    path('login/authenticator/', authenticator_login, name='authenticator_login'),
]