from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
import logging

logger = logging.getLogger(__name__)


def home_view(request):
    """
    Simple view that returns an HttpResponse
    """
    logger.info(f">>>>>>>>>>>>>>>>>>>>>")    
    logger.info("break bere")
    print(">>>>><<<<<<<")
    return HttpResponse("<h1>Hello from Django!</h1><p>This is a basic HttpResponse.</p>")
