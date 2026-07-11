from django.shortcuts import render
from django.conf import settings
from google import genai
from .models import Note

def home(request):
    return render(request, "home.html")

def assignment(request):
    result = ""
    error = ""

    if request.method == "POST":
        topic = request.POST.get("topic")

        if not topic:
            error = "Please enter a topic."
        else:
            try:
                # 👇(APi Call)
                client = genai.Client(api_key=settings.GEMINI_API_KEY)
                
                prompt = {topic}

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                response_text = response.text if hasattr(response, "text") else "No response generated"

                result = response_text

            except Exception as e:
                print("ERROR:", e)
                error = error = str(e)

    return render(request, "assignment.html", {
        "result": result,
        "error": error
    })




def notes(request):

    if request.method == "POST":
        title = request.POST.get("title")
        subject = request.POST.get("subject")
        file = request.FILES.get("file")

        if title and subject and file:
            Note.objects.create(
                title=title,
                subject=subject,
                file=file
            )

    subject_query = request.GET.get('subject')

    if subject_query:
        notes_list = Note.objects.filter(subject__icontains=subject_query)
    else:
        notes_list = Note.objects.all().order_by('-uploaded_at')

    subjects = Note.objects.values_list('subject', flat=True).distinct()

    return render(request, 'notes.html', {
        'notes': notes_list,
        'subjects': subjects
    })