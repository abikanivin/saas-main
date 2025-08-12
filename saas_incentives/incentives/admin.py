from django.contrib import admin
from .models import Organization, UserProfile, Plan, IncentiveProgram, Reward, EarningEvent, Payout


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("name", "domain", "created_at")
    search_fields = ("name", "domain")


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "organization", "role")
    list_filter = ("organization", "role")
    search_fields = ("user__username",)


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "monthly_quota", "created_at")
    list_filter = ("organization",)


@admin.register(IncentiveProgram)
class IncentiveProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "is_active", "created_at")
    list_filter = ("organization", "is_active")
    search_fields = ("name",)


@admin.register(Reward)
class RewardAdmin(admin.ModelAdmin):
    list_display = ("name", "program", "points_cost", "is_active")
    list_filter = ("program", "is_active")


@admin.register(EarningEvent)
class EarningEventAdmin(admin.ModelAdmin):
    list_display = ("program", "user", "points", "occurred_at", "created_at")
    list_filter = ("program", "user")


@admin.register(Payout)
class PayoutAdmin(admin.ModelAdmin):
    list_display = ("program", "user", "reward", "points_spent", "created_at")
    list_filter = ("program", "user", "reward")
