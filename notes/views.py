from django.shortcuts import render
from rest_framework import viewsets
from .models import Note
from .serializers import NoteSerializer

class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer



def note_list(request):
    response = requests.get("http://127.0.0.1:8000/api/notes/")
    notes = response.json()
    return render(request, "notes/list.html", {"notes": notes})
