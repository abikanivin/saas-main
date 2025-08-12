from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Organization, Plan, IncentiveProgram, Reward, EarningEvent, Payout
from .serializers import OrganizationSerializer, PlanSerializer, IncentiveProgramSerializer, RewardSerializer, EarningEventSerializer, PayoutSerializer


# Create your views here.


class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
    permission_classes = [permissions.AllowAny]


class PlanViewSet(viewsets.ModelViewSet):
    queryset = Plan.objects.all()
    serializer_class = PlanSerializer
    permission_classes = [permissions.AllowAny]


class IncentiveProgramViewSet(viewsets.ModelViewSet):
    queryset = IncentiveProgram.objects.all()
    serializer_class = IncentiveProgramSerializer
    permission_classes = [permissions.AllowAny]


class RewardViewSet(viewsets.ModelViewSet):
    queryset = Reward.objects.all()
    serializer_class = RewardSerializer
    permission_classes = [permissions.AllowAny]


class EarningEventViewSet(viewsets.ModelViewSet):
    queryset = EarningEvent.objects.all()
    serializer_class = EarningEventSerializer
    permission_classes = [permissions.AllowAny]


class PayoutViewSet(viewsets.ModelViewSet):
    queryset = Payout.objects.all()
    serializer_class = PayoutSerializer
    permission_classes = [permissions.AllowAny]
