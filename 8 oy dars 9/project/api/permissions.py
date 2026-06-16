from rest_framework.permissions import BasePermission , SAFE_METHODS
from rest_framework.request import Request
from django.http.request import HttpRequest 

class MyIsAuthenticatedorReadOnly(BasePermission):
    def has_permission(self, request : HttpRequest, view):
        if request.method in SAFE_METHODS :
            return True
        
        return request.user.is_authenticated
    
class MyIsOwner(BasePermission):

    def has_object_permission(self, request : HttpRequest, view, obj):
        if request.method in SAFE_METHODS :
            return True
        
        return obj.owner == request.user 