from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from django.http import JsonResponse
import json
from django.contrib.auth.models import User

from .serializers import RegisterSerializer

from rest_framework.views import APIView


def home_overview(request):
    return JsonResponse(
        {
            "message": "Welcome to the Techbloxy",
        }
    )


# Class based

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
                "status": True,
                "message": "Login successful",
                "data": {"id": user.id, "username": user.username, "email": user.email},
                "tokens": {
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                },
            }
        )


# Function based

@api_view(["POST"])
def login_user(request):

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
            "status": True,
            "message": "Login successful",
            "data": {
                "user_id": user.id,
                "username": user.username,
                "email": user.email,
            },
            "tokens": {"refresh": str(refresh), "access": str(refresh.access_token)},
        },
        status=status.HTTP_200_OK,
    )


@api_view(["POST"])
def register_user(request):

    serializer = RegisterSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save()

        return Response(
            {"action": "success", "message": "User registered successfully"},
            status=status.HTTP_201_CREATED,
        )

    return Response(serializer.errors, status=400)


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
#         {"status": "failed", "message": "Failed to create user"}, status=400
#     )
