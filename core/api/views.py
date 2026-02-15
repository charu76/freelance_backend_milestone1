from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User
from .serializers import UserSerializer


@api_view(['POST'])
def register(request):
    email = request.data.get('email')

    # Check if email already exists
    if User.objects.filter(email=email).exists():
        return Response(
            {"message": "User with this email already exists"},
            status=400
        )

    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "User registered successfully"},
            status=201
        )

    return Response(serializer.errors, status=400)


@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    if User.objects.filter(email=email, password=password).exists():
        return Response(
            {"message": "Login successful"},
            status=200
        )

    return Response(
        {"message": "Invalid email or password"},
        status=401
    )


