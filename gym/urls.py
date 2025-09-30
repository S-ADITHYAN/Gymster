"""gym URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path
from django.contrib import admin
from django.urls import path
from . import views
from django.conf.urls import url
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('',views.index,name='index'),
    path('home',views.home,name='home'),
    path('uploadvedio',views.uploadvedio,name='uploadvedio'),
    path('viewallattendence1',views.viewallattendence1,name='viewallattendence1'),
    path('search',views.search,name='search'),
    path('reward',views.reward,name='reward'),
    path('addreward',views.addreward,name='addreward'),
    path('apply',views.apply,name='apply'),
    path('reports',views.reports,name='reports'),
    path('viewapply',views.viewapply,name='viewapply'),
    path('viewallattendence',views.viewallattendence,name='viewallattendence'),
    path('viwpay',views.viwpay,name='viwpay'),
    path('viewdietchart',views.viewdietchart,name='viewdietchart'),
    path('dasht',views.dasht,name='dasht'),
    path('addchart',views.addchart,name='addchart'),
    path('vusers',views.vusers,name='vusers'),
    path('formchart',views.formchart,name='formchart'),
    path('mprofile',views.mprofile,name='mprofile'),
    path('addvedio',views.addvedio,name='addvedio'),
    path('workoutshedule',views.workoutshedule,name='workoutshedule'),
    path('viewworkouts',views.viewworkouts,name='viewworkouts'),
    path('addshedule',views.addshedule,name='addshedule'),
    path('viewmproduct',views.viewmproduct,name='viewmproduct'),
    path('viewvedios',views.viewvedios,name='viewvedios'),
    path('markattendence',views.markattendence,name='markattendence'),
    path('viewattendence',views.viewattendence,name='viewattendence'),
    path('login',views.login,name='login'),
    path('formvedio',views.formvedio,name='formvedio'),
    path('addupvedio',views.addupvedio,name='addupvedio'),
    path('formmember',views.formmember,name='formmember'),
    path('feedbackk',views.feedbackk,name='feedbackk'),
    path('formtrainer',views.formtrainer,name='formtrainer'),
    path('trainerprofile',views.trainerprofile,name='trainerprofile'),
    path('addfeedback',views.addfeedback,name='addfeedback'),
    path('addlogin',views.addlogin,name='addlogin'),
    path('formproduct',views.formproduct,name='formproduct'),
    path('addproduct',views.addproduct,name='addproduct'),
    path('register',views.register,name='register'),
    path('book/addpayy',views.addpayy,name='addpayy'),
    path('addtrainer',views.addtrainer,name='addtrainer'),
    path('logout/',views.logout,name='logout'),
    path('dashtrainer',views.dashtrainer,name='dashtrainer'),
    path('adminviewfeedback',views.adminviewfeedback,name='adminviewfeedback'),
    path('approvemember/<int:id>',views.approvemember,name='approvemember'),
    path('rejectmember/<int:id>',views.rejectmember,name='rejectmember'),
    path('delblog/<int:id>',views.delblog,name='delblog'),
    path('addday/<str:id>',views.addday,name='addday'),
    path('editprofile/<int:id>',views.editprofile,name='editprofile'),
    path('editprofile/addediitprofile/<int:id>',views.addediitprofile,name='addediitprofile'),
    path('book/<int:id>',views.book,name='book'),
    path('edittrainer/<int:id>',views.edittrainer,name='edittrainer'),
    path('edittrainer/addedittrainer/<int:id>',views.addedittrainer,name='addedittrainer'),
    path('delproduct/<int:id>',views.delproduct,name='delproduct'),
    path('delvedio/<int:id>',views.delvedio,name='delvedio'),
    path('delvideo/<int:id>',views.delvideo,name='delvideo'),
    path('userregister',views.userregister,name='userregister'),
    path('formblog',views.formblog,name='formblog'),
    path('viewdiett',views.viewdiett,name='viewdiett'),
    path('dash',views.dash,name='dash'),
    path('addblog',views.addblog,name='addblog'),
    path('addusers',views.addusers,name='addusers'),
    path('addguest',views.addguest,name='addguest'),
    path('viewmember',views.viewmember,name='viewmember'),
    path('paymet',views.paymet,name='paymet'),
    path('payplan/<int:id>',views.payplan,name='payplan'),
    path('payplan/payymet',views.payymet,name='payymet'),
    path('upproduct/<int:id>',views.upproduct,name='upproduct'),
    path('upproduct/updproduct/<int:id>',views.updproduct,name='updproduct'),
    path('upproduct/dash2',views.dash2,name='dash2'),
    path('upproduct/logout2',views.logout2,name='logout2'),
    path('upgymfee',views.upgymfee,name='upgymfee'),
    path('updgymfee/<int:id>',views.updgymfee,name='updgymfee'),
    path('adfeedback',views.adfeedback,name='adfeedback'),
    path('rward',views.rward,name='rward'),
    path('deletediet/<str:cat>',views.deletediet,name='deletediet'),
    path('tviewusers',views.tviewusers,name='tviewusers'),
    path('adduser',views.adduser,name='adduser'),
    path('admin/', admin.site.urls),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

