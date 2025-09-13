from rest_framework import viewsets, generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Avg
from django.core.exceptions import ObjectDoesNotExist

from .models import Employee
from .serializers import EmployeeSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for core CRUD operations on Employees.
    """
    serializer_class = EmployeeSerializer
    # Use 'employee_id' for URL lookups instead of the default pk (_id)
    lookup_field = 'employee_id'

    def get_queryset(self):
        """
        Optionally filters by department from a query parameter,
        and sorts by joining_date (newest first).
        """
        queryset = Employee.objects.all().order_by('-joining_date')
        department = self.request.query_params.get('department')
        if department is not None:
            # Using iexact for case-insensitive matching
            queryset = queryset.filter(department__iexact=department)
        return queryset

    def list(self, request, *args, **kwargs):
        """
        Override list to add success message with count.
        """
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            paginated_response = self.get_paginated_response(serializer.data)
            # Add custom message to paginated response
            paginated_response.data['message'] = f"Successfully retrieved {len(serializer.data)} employees"
            return paginated_response

        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'message': f"Successfully retrieved {len(serializer.data)} employees",
            'data': serializer.data
        }, status=status.HTTP_200_OK)

    def retrieve(self, request, *args, **kwargs):
        """
        Override retrieve to add success message.
        """
        try:
            instance = self.get_object()
            serializer = self.get_serializer(instance)
            return Response({
                'message': f"Successfully retrieved employee '{instance.name}'",
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        except ObjectDoesNotExist:
            return Response({
                'message': f"Employee with ID '{kwargs.get('pk')}' not found",
                'error': 'Employee not found'
            }, status=status.HTTP_404_NOT_FOUND)

    def create(self, request, *args, **kwargs):
        """
        Override create to add success message.
        """
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            instance = serializer.save()
            return Response({
                'message': f"Employee '{instance.name}' created successfully",
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'message': 'Failed to create employee',
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, *args, **kwargs):
        """
        Override the default update to make PUT requests partial and add success message.
        """
        try:
            instance = self.get_object()
            kwargs['partial'] = True
            serializer = self.get_serializer(instance, data=request.data, partial=kwargs.get('partial', False))
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': f"Employee '{instance.name}' updated successfully",
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'message': f"Failed to update employee '{instance.name}'",
                    'errors': serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST)
        except ObjectDoesNotExist:
            return Response({
                'message': f"Employee with ID '{kwargs.get('pk')}' not found",
                'error': 'Employee not found'
            }, status=status.HTTP_404_NOT_FOUND)

    def destroy(self, request, *args, **kwargs):
        """
        Override the default destroy to return a success message.
        """
        try:
            instance = self.get_object()
            employee_name = instance.name
            self.perform_destroy(instance)
            return Response(
                {"message": f"Employee '{employee_name}' has been successfully deleted."},
                status=status.HTTP_200_OK
            )
        except ObjectDoesNotExist:
            return Response({
                'message': f"Employee with ID '{kwargs.get('pk')}' not found",
                'error': 'Employee not found'
            }, status=status.HTTP_404_NOT_FOUND)

class AverageSalaryByDepartmentView(APIView):
    """
    Calculates and returns the average salary for each department.
    """
    def get(self, request):
        # Use Django's ORM aggregation, which Djongo translates to a MongoDB pipeline
        try:
            data = Employee.objects.values('department').annotate(
                avg_salary=Avg('salary')
            ).order_by('department')
            
            if data:
                return Response({
                    'message': f"Successfully calculated average salary for {len(data)} departments",
                    'data': list(data)
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'message': 'No employees found to calculate average salary',
                    'data': []
                }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'message': 'Error calculating average salary',
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class EmployeeSearchView(generics.ListAPIView):
    """
    Searches for employees by a specific skill.
    """
    serializer_class = EmployeeSerializer

    def get_queryset(self):
        """
        Filters employees where the 'skills' array contains the provided skill.
        """
        skill = self.request.query_params.get('skill')
        if skill:
            # icontains works for finding an element in a JSONField array
            return Employee.objects.filter(skills__icontains=skill)
        # Return an empty list if no skill parameter is provided
        return Employee.objects.none()

    def list(self, request, *args, **kwargs):
        """
        Override list to add success message for search results.
        """
        skill = request.query_params.get('skill')
        if not skill:
            return Response({
                'message': 'Please provide a skill parameter to search for employees',
                'error': 'Missing skill parameter',
                'data': []
            }, status=status.HTTP_400_BAD_REQUEST)
        
        queryset = self.filter_queryset(self.get_queryset())
        serializer = self.get_serializer(queryset, many=True)
        
        if queryset.exists():
            return Response({
                'message': f"Found {len(serializer.data)} employees with skill '{skill}'",
                'search_skill': skill,
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'message': f"No employees found with skill '{skill}'",
                'search_skill': skill,
                'data': []
            }, status=status.HTTP_200_OK)