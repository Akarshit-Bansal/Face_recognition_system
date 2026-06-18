from base64 import b64decode
import io
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .forms import FaceDataForm
from .models import FaceData
from .utils import get_face_encoding, get_face_encoding_file, compare_faces, is_face_recognition_available
from django.views.decorators.csrf import csrf_exempt



def register_face(request):
    result = ''
    if request.method == 'POST':
        form = FaceDataForm(request.POST, request.FILES)
        if form.is_valid():
            face = form.save()
            result = f'Registered "{face.name}" as a known face.'
        else:
            result = 'Please fix the form errors and try again.'
    else:
        form = FaceDataForm()
    return render(request, 'face_app/register.html', {
        'form': form,
        'result': result,
        'known_face_count': FaceData.objects.count(),
    })


def live_recognition(request):
    return render(request, 'face_app/live_recognition.html', {
        'known_face_count': FaceData.objects.count(),
        'face_recognition_available': is_face_recognition_available(),
    })



@csrf_exempt
def recognize_live_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    if not is_face_recognition_available():
        return JsonResponse({'error': 'Face recognition engine unavailable'}, status=503)

    image_data = request.POST.get('image_data')
    if not image_data:
        return JsonResponse({'error': 'No image data provided'}, status=400)

    header, encoded = image_data.split(',', 1)
    image_bytes = b64decode(encoded)

    known_faces = FaceData.objects.all()
    uploaded_encoding = get_face_encoding_file(io.BytesIO(image_bytes))
    if uploaded_encoding is None:
        return JsonResponse({'result': 'No face detected.'})

    for known in known_faces:
        known_encoding = get_face_encoding(known.image.path)
        if compare_faces(known_encoding, uploaded_encoding):
            return JsonResponse({'result': f'Matched with: {known.name}'})

    return JsonResponse({'result': 'No match found.'})
