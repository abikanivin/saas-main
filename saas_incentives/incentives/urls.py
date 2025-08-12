from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrganizationViewSet, PlanViewSet, IncentiveProgramViewSet, RewardViewSet, EarningEventViewSet, PayoutViewSet

router = DefaultRouter()
router.register(r'organizations', OrganizationViewSet)
router.register(r'plans', PlanViewSet)
router.register(r'programs', IncentiveProgramViewSet)
router.register(r'rewards', RewardViewSet)
router.register(r'earning-events', EarningEventViewSet)
router.register(r'payouts', PayoutViewSet)

urlpatterns = [
    path('', include(router.urls)),
]