from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import Note


def index(request):
    if request.method == "POST" and request.POST.get("text", "").strip():
        Note.objects.create(text=request.POST["text"].strip())
        return redirect("index")
    return render(request, "notes/index.html", {"notes": Note.objects.order_by("-created")})


@require_POST
def delete(request, pk):
    Note.objects.filter(pk=pk).delete()
    return redirect("index")
