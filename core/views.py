# from django.shortcuts import render , redirect 
# from django.contrib.auth.decorators import login_required
# from rest_framework.response import Response
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import IsAuthenticated
# from rest_framework.pagination import PageNumberPagination
# from rest_framework import generics
# from django.shortcuts import get_object_or_404
# from django_filters.rest_framework import DjangoFilterBackend
# from rest_framework import status
# from django.db.models import Q
# from django.http import JsonResponse


# from .models import Event, RSVP
# from .serializers import EventSerializer, RSVPSerializer
# from reviews.models import Review
# from reviews.serializers import ReviewSerializer

# # def home(request):
# #     return render(request, "core/index.html")


# def front_events(request):
#     return render(request, "events.html")

# def front_login(request):
#     return render(request, "login.html")

# @login_required
# def front_create_event(request):
#     if request.method == "POST":
#         title = request.POST.get("title")
#         location = request.POST.get("location")
#         description = request.POST.get("description")
#         start_time = request.POST.get("start_time")
#         end_time = request.POST.get("end_time")
#         is_public = request.POST.get("is_public") == "true"

#         Event.objects.create(
#             title=title,
#             location=location,
#             description=description,
#             start_time=start_time,
#             end_time=end_time,
#             is_public=is_public,
#             organizer=request.user   # Auto assigned
#         )

#         return redirect("/")  # Event list page

#     return render(request, "create_event.html")

# def event_detail_page(request, event_id):
#     return render(request, "event_detail.html", {"event_id": event_id})

# def events_list_page(request):
#     return render(request, "events_list.html")

# def perform_create(self, serializer):
#     serializer.save(organizer=self.request.user)

# def event_detail(request, event_id):
#     event = get_object_or_404(Event, id=event_id)
#     return render(request, "event_detail.html", {"event_id": event_id, "event": event})

# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import IsAuthenticated
# from django.views.decorators.csrf import csrf_exempt
# from rest_framework.response import Response
# from rest_framework import generics, filters
# from .models import Event
# from .serializers import EventSerializer

# class EventListCreateView(generics.ListCreateAPIView):
#     queryset = Event.objects.all()
#     serializer_class = EventSerializer
#     filter_backends = [filters.SearchFilter]
#     search_fields = ['title', 'location']
# @csrf_exempt
# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def events(request):
#     if request.method == 'GET':
#         events = Event.objects.all().values()
#         return Response(events)

#     if request.method == 'POST':
#         Event.objects.create(
#             title=request.data['title'],
#             location=request.data['location'],
#             description=request.data.get('description', '')
#         )
#         return Response({"message": "Event Created"})

# # ---------------- Event Pagination ----------------
# class EventPagination(PageNumberPagination):
#     page_size = 5
#     page_size_query_param = 'page_size'
#     max_page_size = 50

# @api_view(["GET"])
# @permission_classes([IsAuthenticated])
# def rsvp_stats(request, event_id):
#     event = get_object_or_404(Event, id=event_id)

#     going = RSVP.objects.filter(event=event, status="Going").count()
#     maybe = RSVP.objects.filter(event=event, status="Maybe").count()
#     notgoing = RSVP.objects.filter(event=event, status="Not Going").count()

#     return Response({
#         "going": going,
#         "maybe": maybe,
#         "not_going": notgoing
#     })

# # ---------------- Event List / Create ----------------
# @api_view(["GET", "POST"])
# @permission_classes([IsAuthenticated])
# def event_list_create(request):
#     if request.method == "GET":
#         # sab public events + user ko invite kiye gaye private events
#         events = Event.objects.filter(
#         Q(is_public=True) | Q(invited_users=request.user)
#         ).distinct()

#         paginator = EventPagination()
#         result_page = paginator.paginate_queryset(events, request)
#         serializer = EventSerializer(result_page, many=True)
#         return paginator.get_paginated_response(serializer.data)

#     if request.method == "POST":
#         serializer = EventSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(organizer=request.user)
#             return Response(serializer.data, status=201)
#         return Response(serializer.errors, status=400)

# # ---------------- Event Detail ----------------
# @api_view(["GET"])
# @permission_classes([IsAuthenticated])
# def event_detail(request, event_id):
#     event = get_object_or_404(Event, id=event_id)
#     serializer = EventSerializer(event)
#     return Response(serializer.data)


# # ---------------- Event Update ----------------
# # @api_view(["PUT"])
# # @permission_classes([IsAuthenticated])
# # def event_update(request, event_id):
# #     event = get_object_or_404(Event, id=event_id)

# #     if event.organizer != request.user:
# #         return Response({"detail": "Only organizer can update/delete this event"}, status=403)

# #     serializer = EventSerializer(event, data=request.data)
# #     if serializer.is_valid():
# #         serializer.save()
# #         return Response(serializer.data)
# #     return Response(serializer.errors, status=400)
# def event_update(request, event_id):
#     event = get_object_or_404(Event, id=event_id)

#     if request.method == "POST":
#         form = EventForm(request.POST, instance=event)
#         if form.is_valid():
#             form.save()
#             return redirect("home")
#     else:
#         form = EventForm(instance=event)

#     return render(request, "update_event.html", {"form": form})


# # ---------------- Event Delete ----------------
# # @api_view(["DELETE"])
# # @permission_classes([IsAuthenticated])
# # def event_delete(request, event_id):
# #     event = get_object_or_404(Event, id=event_id)

# #     if event.organizer != request.user:
# #         return Response({"detail": "Only organizer can update/delete this event"}, status=403)

# #     event.delete()
# #     return Response({"detail": "Event deleted successfully"}, status=200)
# def delete_event(request, event_id):
#     event = get_object_or_404(Event, id=event_id)
#     event.delete()
#     return JsonResponse({"message": "Deleted"}, status=200)


# # ---------------- Event Reviews ----------------
# @api_view(["GET"])
# @permission_classes([IsAuthenticated])
# def event_reviews(request, event_id):
#     event = get_object_or_404(Event, id=event_id)
#     reviews = Review.objects.filter(event=event)
#     serializer = ReviewSerializer(reviews, many=True)
#     return Response(serializer.data)


# # ---------------- RSVP Create ----------------
# @api_view(["POST"])
# @permission_classes([IsAuthenticated])
# def rsvp_create(request, event_id):
#     event = get_object_or_404(Event, id=event_id)
    
#     serializer = RSVPSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save(user=request.user, event=event)
#         return Response(serializer.data, status=201)
    
#     return Response(serializer.errors, status=400)

# # Event List/Create

# @api_view(["GET", "POST"])
# @permission_classes([IsAuthenticated])
# def event_list_create(request):
#     if request.method == "GET":
#         title = request.GET.get("title", "")
#         location = request.GET.get("location", "")
        
#         events = Event.objects.filter(
#             Q(title__icontains=title) & Q(location__icontains=location)
#         ).distinct()

#         paginator = EventPagination()
#         result_page = paginator.paginate_queryset(events, request)
#         serializer = EventSerializer(result_page, many=True)
#         return paginator.get_paginated_response(serializer.data)

#     elif request.method == "POST":
#         serializer = EventSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save(organizer=request.user)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# # ---------------- RSVP Update ----------------
# @api_view(["PATCH"])
# @permission_classes([IsAuthenticated])
# def rsvp_update(request, event_id, user_id):
#     rsvp = get_object_or_404(RSVP, event_id=event_id, user_id=user_id)
#     serializer = RSVPSerializer(rsvp, data=request.data, partial=True)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors, status=400)


# # ---------------- Event List View with Filtering ----------------
# class EventListView(generics.ListAPIView):
#     serializer_class = EventSerializer
#     permission_classes = [IsAuthenticated]
#     queryset = Event.objects.all()
#     filter_backends = [DjangoFilterBackend]
#     filterset_fields = ['title', 'location', 'organizer__username']  # filter by these

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Q

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import generics, filters, status
from rest_framework.pagination import PageNumberPagination
from django.views.decorators.csrf import csrf_exempt

from .models import Event, RSVP
from .serializers import EventSerializer, RSVPSerializer
from reviews.models import Review
from reviews.serializers import ReviewSerializer
from .forms import EventForm  # Make sure you have this form for update


# -------------------- Frontend Views --------------------

def front_login(request):
    return render(request, "login.html")

def events_list_page(request):
    return render(request, "events_list.html")

@login_required
def front_create_event(request):
    if request.method == "POST":
        title = request.POST.get("title")
        location = request.POST.get("location")
        description = request.POST.get("description")
        start_time = request.POST.get("start_time")
        end_time = request.POST.get("end_time")
        is_public = request.POST.get("is_public") == "true"

        Event.objects.create(
            title=title,
            location=location,
            description=description,
            start_time=start_time,
            end_time=end_time,
            is_public=is_public,
            organizer=request.user
        )
        return redirect("events_list")

    return render(request, "create_event.html")

def event_detail_page(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, "event_detail.html", {
        "event_id": event.id,
        "title": event.title,
        "location": event.location,
        "description": event.description
    })


# -------------------- API / Backend Views --------------------

class EventPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 50


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def event_list_create(request):
    """List events with filtering or create a new event"""
    if request.method == "GET":
        title = request.GET.get("title", "")
        location = request.GET.get("location", "")

        events = Event.objects.filter(
            Q(title__icontains=title) & Q(location__icontains=location)
        ).distinct()

        paginator = EventPagination()
        result_page = paginator.paginate_queryset(events, request)
        serializer = EventSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    elif request.method == "POST":
        serializer = EventSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(organizer=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    serializer = EventSerializer(event)
    return Response(serializer.data)


@login_required
def event_update(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == "POST":
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect("events_list")
    else:
        form = EventForm(instance=event)

    return render(request, "update_event.html", {"form": form})


@login_required
def event_delete(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    event.delete()
    return JsonResponse({"message": "Deleted"}, status=200)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def event_reviews(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    reviews = Review.objects.filter(event=event)
    serializer = ReviewSerializer(reviews, many=True)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def rsvp_create(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    serializer = RSVPSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user, event=event)
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)


@api_view(["PATCH"])
@permission_classes([IsAuthenticated])
def rsvp_update(request, event_id, user_id):
    rsvp = get_object_or_404(RSVP, event_id=event_id, user_id=user_id)
    serializer = RSVPSerializer(rsvp, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def rsvp_stats(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    going = RSVP.objects.filter(event=event, status="Going").count()
    maybe = RSVP.objects.filter(event=event, status="Maybe").count()
    notgoing = RSVP.objects.filter(event=event, status="Not Going").count()
    return Response({
        "going": going,
        "maybe": maybe,
        "not_going": notgoing
    })


# -------------------- Class-based View --------------------

class EventListView(generics.ListAPIView):
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]
    queryset = Event.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['title', 'location', 'organizer__username']
