from rest_framework.permissions import BasePermission

class CustomPermisions(BasePermission):
    message = 'my custom message'
    def has_permission(self, request, view):
        print('okkkkkkk')
        if request.user.username.endswith('ok'):
            return True
        return False