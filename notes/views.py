from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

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


@require_http_methods(["GET", "POST"])
def edit(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if text:
            note.text = text
            note.save()
            return redirect("index")
        return render(request, "notes/edit.html", {"note": note, "error": "Text is required."})
    return render(request, "notes/edit.html", {"note": note})
