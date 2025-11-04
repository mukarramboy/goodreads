from django.utils.deprecation import MiddlewareMixin
import time

class SimpleMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # Example middleware logic
        request.client_ip = request.META.get('HTTP_AUTHORIZATION')
        print(f"{request.client_ip} accessed {request.path}")
        request.start_time = time.time()
    
    def process_response(self, request, response):
        duration = None
        if hasattr(request, "start_time"):
            duration = time.time() - request.start_time
        print(f"[{request.method}] {request.path} — {duration:.3f} сек")
        return response