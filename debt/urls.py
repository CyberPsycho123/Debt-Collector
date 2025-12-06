from django.urls import path
from . import views
urlpatterns = [
    path('',views.welcome,name="home"),
    path('add/',views.add,name="add"),
    path('logout/',views.logedout,name="logout"),
    path('login/',views.loged,name="login"),
    path('sign/',views.register,name="register"),
    path('debt/',views.debt,name="debt"),
    path("debtto/",views.debtto,name="debtto"),
    path("welcome/",views.home,name="welcome"),
    path("welcome/debter-<int:id>/",views.debter,name="debter"),
    path("debteriowes/debter-<int:id>/",views.debter_iowes,name="debter2"),
    path("debterowesme/debter-<int:id>/",views.debter_owesme,name="debter3"),
    path("submit-payment/", views.submit_payment, name="submit_payment")
]