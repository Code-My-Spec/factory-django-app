from django.http import HttpResponse


class Up:
    """Answers the deploy health check at /up before the host is checked, so a proxy can ask by any name."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path == "/up":
            return HttpResponse("ok")
        return self.get_response(request)
