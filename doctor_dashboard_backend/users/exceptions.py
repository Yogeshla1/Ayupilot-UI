from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        response.data['status_code'] = response.status_code
        if 'detail' not in response.data:
            response.data['detail'] = str(exc)
    else:
        # Handle non-DRF exceptions if needed
        return Response({
            'detail': str(exc),
            'status_code': 500
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return response
