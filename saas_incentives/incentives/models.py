from django.db import models
from django.contrib.auth.models import User


class Organization(models.Model):
    name = models.CharField(max_length=255, unique=True)
    domain = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='users')
    role = models.CharField(max_length=50, default='member')

    def __str__(self) -> str:
        return f"{self.user.username} ({self.organization.name})"


class Plan(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='plans')
    name = models.CharField(max_length=100)
    monthly_quota = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('organization', 'name')

    def __str__(self) -> str:
        return f"{self.name} - {self.organization.name}"


class IncentiveProgram(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='programs')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('organization', 'name')

    def __str__(self) -> str:
        return f"{self.name} - {self.organization.name}"


class Reward(models.Model):
    program = models.ForeignKey(IncentiveProgram, on_delete=models.CASCADE, related_name='rewards')
    name = models.CharField(max_length=200)
    points_cost = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('program', 'name')

    def __str__(self) -> str:
        return f"{self.name} ({self.points_cost} pts)"


class EarningEvent(models.Model):
    program = models.ForeignKey(IncentiveProgram, on_delete=models.CASCADE, related_name='earning_events')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='earning_events')
    points = models.IntegerField()
    metadata = models.JSONField(default=dict, blank=True)
    occurred_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.user.username} +{self.points} in {self.program.name}"


class Payout(models.Model):
    program = models.ForeignKey(IncentiveProgram, on_delete=models.CASCADE, related_name='payouts')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payouts')
    reward = models.ForeignKey(Reward, on_delete=models.PROTECT, related_name='payouts')
    points_spent = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.user.username} redeemed {self.reward.name} ({self.points_spent} pts)"
