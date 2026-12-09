from django.contrib import admin
from django.urls import path
from .views import home, landing, login_view, signup, verify, logout_view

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
]