from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Organization, UserProfile, Plan, IncentiveProgram, Reward, EarningEvent, Payout


class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ['id', 'name', 'domain', 'created_at']
        read_only_fields = ['id', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class UserProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'organization', 'role']
        read_only_fields = ['id']


class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = ['id', 'organization', 'name', 'monthly_quota', 'created_at']
        read_only_fields = ['id', 'created_at']


class IncentiveProgramSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncentiveProgram
        fields = ['id', 'organization', 'name', 'description', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']


class RewardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reward
        fields = ['id', 'program', 'name', 'points_cost', 'is_active']
        read_only_fields = ['id']


class EarningEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = EarningEvent
        fields = ['id', 'program', 'user', 'points', 'metadata', 'occurred_at', 'created_at']
        read_only_fields = ['id', 'created_at']


class PayoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payout
        fields = ['id', 'program', 'user', 'reward', 'points_spent', 'created_at']
        read_only_fields = ['id', 'created_at']