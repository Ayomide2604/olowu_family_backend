from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    path(
        "api/auth/login/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),

    path(
        "api/auth/token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),

    path(
        "api/auth/",
        include("accounts.urls"),
    ),
     path(
        "api/",
        include("tasks.urls"),
    ),
    path(
    "api/birthdays/",
    include("birthdays.urls"),
    
),

 path(
        "api/events/",
        include("events.urls")
    ),
    
    path(
        "api/shopping/",
        include("shopping.urls")
    ),

    path(
    "api/dashboard/",
    include("dashboard.urls")
),
]