from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import (
    LoginUserView,
    RegisterUserView,
    UserProfileView,
    PostView,
    MyPostView,
    PostDetailView,
    CreatePostView,
    CreatePostCategoryView,
    PostCategoriesView,
    UpdatePostCategoryView,
    UpdatePostView,
    DeletePostView,
)

# logout_user, change_password, reset_password, forgot_password, 

urlpatterns = [
    # prebuilt class views
    # path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    # path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("", PostView.as_view(), name="homepage"),
    path("login/", LoginUserView.as_view(), name="login_view"),
    path("register/", RegisterUserView.as_view(), name="register_user"),
    path("profile/", UserProfileView.as_view(), name="profile_view"),
    # path("logout/", logout_user, name="logout_user"),
    # path("change_password/", change_password, name="change_password"),
    # path("forgot_password/", forgot_password, name="forgot_password"),
    # path("reset-password/<uidb64>/<token>/", reset_password, name="reset_password"),
    path("get_all_posts/", PostView.as_view(), name="posts"),
    path("get_myposts/", MyPostView.as_view(), name="myposts"),
    path("get_post_details/<slug:slug>/", PostDetailView.as_view(), name="post_details"),
    path("create_post_category/", CreatePostCategoryView.as_view(), name="create_post_category"),
    path("update_post_category/<slug:slug>/", UpdatePostCategoryView.as_view(), name="update_post_category"),
    path("get_post_categories/", PostCategoriesView.as_view(), name="post_categories"),
    path("create_post/", CreatePostView.as_view(), name="create_post"),
    path("update_post/<slug:slug>/", UpdatePostView.as_view(), name="update_post"),
    path("delete_post/<slug:slug>/", DeletePostView.as_view(), name="delete_post"),
]
