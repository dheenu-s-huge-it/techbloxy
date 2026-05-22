from django.contrib.auth import authenticate

from rest_framework.decorators import api_view
from rest_framework.decorators import permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from django.http import JsonResponse
import json
from django.contrib.auth.models import User

from .serializers import RegisterSerializer, PostSerializer, PostCategorySerializer

from rest_framework.views import APIView

from .models import BlogPost, PostCategories, PostDetails


class LoginUserView(APIView):

    def post(self, request):

        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if user is None:

            return Response(
                {"status": False, "message": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        refresh = RefreshToken.for_user(user)

        return Response(
            {
                "status": "success",
                "message": "Login successful",
                "data": {"id": user.id, "username": user.username, "email": user.email},
                "tokens": {
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                },
            }
        )


class RegisterUserView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"action": "success", "message": "User registered successfully"},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostView(APIView):

    def get(self, request):

        posts = (
            BlogPost.objects.all()
            .select_related("post_category", "post_author")
            .order_by("-post_created_at")
        )

        search_query = request.GET.get("search", "")
        category_id = request.GET.get("category", "")

        if search_query:
            posts = posts.filter(post_title__icontains=search_query)

        if category_id:
            posts = posts.filter(post_category_id=category_id)

        serializer = PostSerializer(posts, many=True)

        return Response(
            {
                "status": True,
                "message": "Posts fetched successfully",
                "data": serializer.data,
            }
        )


class PostDetailView(APIView):

    def get(self, request, slug):

        try:
            post = BlogPost.objects.select_related("post_category", "post_author").get(
                post_slug=slug
            )

        except BlogPost.DoesNotExist:

            return Response(
                {"status": False, "message": "Post not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = PostSerializer(post)

        return Response(
            {
                "status": True,
                "message": "Post fetched successfully",
                "data": serializer.data,
            }
        )


class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(
            {
                "status": "success",
                "message": "Profile Fetched successfully....",
                "data": {
                    "id": request.user.id,
                    "username": request.user.username,
                    "email": request.user.email,
                },
            }
        )


class MyPostView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        posts = (
            BlogPost.objects.filter(post_author=request.user)
            .select_related("post_category", "post_author")
            .order_by("-post_created_at")
        )

        search_query = request.GET.get("search", "")
        category_id = request.GET.get("category", "")

        if search_query:
            posts = posts.filter(post_title__icontains=search_query)

        if category_id:
            posts = posts.filter(post_category_id=category_id)

        serializer = PostSerializer(posts, many=True)

        return Response(
            {
                "status": True,
                "message": "My blogs fetched successfully",
                "data": serializer.data,
            }
        )


class CreatePostCategoryView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = PostCategorySerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "status": True,
                    "message": "Category created successfully",
                    "data": serializer.data,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(
            {"status": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class PostCategoriesView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        categories = PostCategories.objects.all()

        serializer = PostCategorySerializer(categories, many=True)

        return Response(
            {
                "status": True,
                "message": "Categories fetched successfully",
                "data": serializer.data,
            },
            status=status.HTTP_200_OK,
        )

        return Response(
            {"status": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class CreatePostView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = PostSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save(post_author=request.user)

            return Response(
                {
                    "status": True,
                    "message": "Post created successfully",
                    "data": serializer.data,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(
            {"status": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class UpdatePostView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request, slug):

        try:
            post = BlogPost.objects.get(post_slug=slug, post_author=request.user)

        except BlogPost.DoesNotExist:

            return Response(
                {"status": False, "message": "Post not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = PostSerializer(post, data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "status": True,
                    "message": "Post updated successfully",
                    "data": serializer.data,
                }
            )

        return Response(
            {"status": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class UpdatePostCategoryView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, slug):
        try:
            category = PostCategories.objects.get(category_slug=slug)

        except PostCategories.DoesNotExist:
            return Response(
                {"status": False, "message": "Category not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = PostCategorySerializer(category, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "status": True,
                    "message": "Category updated successfully",
                    "data": serializer.data,
                }
            )

        return Response(
            {"status": False, "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class DeletePostView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, slug):

        try:
            post = BlogPost.objects.get(post_slug=slug, post_author=request.user)

        except BlogPost.DoesNotExist:

            return Response(
                {"status": False, "message": "Post not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        post.delete()

        return Response({"status": True, "message": "Post deleted successfully"})


# @login_required
# @authentication_classes([TokenAuthentication])
# @permission_classes([IsAuthenticated])
# def change_password(request):
#     if request.method == "POST":
#         form = PasswordChangeForm(user=request.user, data=request.POST)

#         if form.is_valid():
#             user = form.save()

#             update_session_auth_hash(request, user)

#             return redirect("app:homepage")

#     else:
#         form = PasswordChangeForm(user=request.user)

#     return render(request, "registration/change_password.html", {"form": form})


# @authentication_classes([TokenAuthentication])
# @permission_classes([IsAuthenticated])
# def forgot_password(request):

#     if request.method == "POST":
#         form = ForgotPasswordForm(request.POST)

#         if form.is_valid():
#             email = form.cleaned_data["email"]

#             try:
#                 user = User.objects.get(email=email)

#                 uid = urlsafe_base64_encode(force_bytes(user.pk))

#                 token = default_token_generator.make_token(user)

#                 reset_url = request.build_absolute_uri(
#                     reverse(
#                         "app:reset_password", kwargs={"uidb64": uid, "token": token}
#                     )
#                 )

#                 send_mail(
#                     subject="Reset Your Password",
#                     message=f"""
# Click below link to reset password:

# {reset_url}
# """,
#                     from_email=None,
#                     recipient_list=[email],
#                 )

#                 return redirect("app:login_user")

#             except User.DoesNotExist:
#                 form.add_error("email", "No user found with this email")

#     else:
#         form = ForgotPasswordForm()

#     return render(request, "registration/forgot_password.html", {"form": form})


# @authentication_classes([TokenAuthentication])
# @permission_classes([IsAuthenticated])
# def reset_password(request, uidb64, token):

#     try:
#         uid = force_str(urlsafe_base64_decode(uidb64))

#         user = User.objects.get(pk=uid)

#     except (TypeError, ValueError, OverflowError, User.DoesNotExist):
#         user = None

#     if user is not None and default_token_generator.check_token(user, token):
#         if request.method == "POST":
#             form = ResetPasswordForm(request.POST)

#             if form.is_valid():
#                 new_password = form.cleaned_data["new_password"]

#                 user.set_password(new_password)

#                 user.save()

#                 return redirect("app:login_user")

#         else:
#             form = ResetPasswordForm()

#         return render(request, "registration/reset_password.html", {"form": form})

#     else:
#         return HttpResponse("Invalid or expired reset link")


# @login_required
# @authentication_classes([TokenAuthentication])
# @permission_classes([IsAuthenticated])
# def logout_user(request):
#     if request.method == "POST":
#         logout(request)
#         return redirect("app:login_user")
#     return redirect("app:homepage")


# @api_view(["POST"])
# def login_user(request):

#     username = request.data.get("username")
#     password = request.data.get("password")

#     user = authenticate(username=username, password=password)

#     if user is None:

#         return Response(
#             {"status": False, "message": "Invalid credentials"},
#             status=status.HTTP_401_UNAUTHORIZED,
#         )

#     refresh = RefreshToken.for_user(user)

#     return Response(
#         {
#             "status": "success",
#             "message": "Login successful",
#             "data": {
#                 "user_id": user.id,
#                 "username": user.username,
#                 "email": user.email,
#             },
#             "tokens": {"refresh": str(refresh), "access": str(refresh.access_token)},
#         },
#         status=status.HTTP_200_OK,
#     )


# @api_view(["POST"])
# def register_user(request):

#     serializer = RegisterSerializer(data=request.data)

#     if serializer.is_valid():

#         serializer.save()

#         return Response(
#             {"action": "success", "message": "User registered successfully"},
#             status=status.HTTP_201_CREATED,
#         )

#     return Response(serializer.errors, status=400)


# @api_view(["GET"])
# @permission_classes([IsAuthenticated])
# def profile_view(request):
#     return Response(
#         {
#             "status": "success",
#             "message": "Profile Fetched successfully....",
#             "data": {
#                 "id": request.user.id,
#                 "username": request.user.username,
#                 "email": request.user.email,
#             },
#         }
#     )


# def register_user(request):

#     if request.method == "POST":

#         body = json.loads(request.body)

#         username = body.get("username")
#         email = body.get("email")
#         password = body.get("password")

#         user = User.objects.create_user(
#             username=username, email=email, password=password
#         )

#         return JsonResponse(
#             {"status": "success", "message": "User created", "data": user}, status=201
#         )
#     return JsonResponse(
#         {"status": False, "message": "Failed to create user"}, status=400
#     )
