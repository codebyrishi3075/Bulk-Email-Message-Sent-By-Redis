from django.shortcuts import render, redirect
import os
import csv
import io
from django.conf import settings
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.core.files.storage import FileSystemStorage
from .models import UploadCSV
from .tasks import sent_bulk_email
from celery.result import AsyncResult


def upload_csv(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        file = request.FILES.get('csv_file')

        if not file:
            return JsonResponse({
                'error': 'No Files For Uploading'
            }, status=400)
        
        decode_files = file.read().decode('utf-8').splitlines()
        reader = csv.DictReader(decode_files)

        UploadCSV.objects.all().delete()

        for row in reader:
            try:
                email = row['Email'].strip()
                name = row['Name'].strip() if 'Name' in row else 'User'

                # Avoide Duplicates Insert Email
                if email and not UploadCSV.objects.filter(email=email).exists():
                    UploadCSV.objects.create(
                        name=name,
                        email=email
                    )
            except (KeyError, AttributeError):
                continue
        return redirect('send_message')
    return render(request, 'csv/upload_csv.html')

def sent_message(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        message = request.POST.get('message')
        task = sent_bulk_email.delay(message)
        return JsonResponse({
            'status': 'Email Is Being Sent!',
            'task_id': task.id
        }, status=200)
    elif request.method == 'GET':
        return render(request, 'csv/sent_message.html')
    return JsonResponse({'error': 'Method not allowed'}, status=405)
    
def task_status(request: HttpRequest, task_id: str) -> HttpResponse:
    result = AsyncResult(task_id)
    response_data = {
        'Status': result.status
    }
    if result.ready():
        if result.successful():
            response_data['result'] = result.result
        else:
            response_data['result'] = str(result.result)
    return JsonResponse(response_data)