from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Review
from .serializers import ReviewSerializer
from core.models import Event

@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def review_list_create(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == "GET":
        reviews = Review.objects.filter(event=event)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    if request.method == "POST":
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user, event=event)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
