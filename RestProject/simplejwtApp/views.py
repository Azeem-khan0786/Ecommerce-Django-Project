
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from simplejwtApp.serializers import UserSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.authentication import SessionAuthentication


class HomeView(APIView):
    authentication_classes =[JWTAuthentication] # if not in DEFAULT_AUTHENTICATION_CLASSES in settings.py
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        user =request.user
        user_serializer = UserSerializer(user)
        data = {
            'message': 'Hello, World!',
            'user': user_serializer.data
        }
        return Response(data)
    

class HelloSessionView(APIView):

    permission_classes =[IsAuthenticated]
    authentication_classes =[SessionAuthentication]
    def get(self,request):
        return Response({
            "messages": f'Hello, {request.user.username}!'
        })
