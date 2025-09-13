from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet, AverageSalaryByDepartmentView, EmployeeSearchView

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')

# The API URLs are now determined automatically by the router.
urlpatterns = [
    # Custom endpoints before router URLs
    path('employees/avg-salary/', AverageSalaryByDepartmentView.as_view(), name='avg-salary-by-department'),
    path('employees/search/', EmployeeSearchView.as_view(), name='employee-skill-search'),
    # Router URLs come after custom endpoints
    path('', include(router.urls)),
]