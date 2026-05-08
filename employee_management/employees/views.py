from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


from .models import Employee
from .serializers import EmployeeSerializer
# Create your views here.

# to add employee
@api_view(['POST'])
def add_employee(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

# to fetch employee by id
@api_view(['GET'])
def get_employee(request, id):
    try:
        employee = Employee.objects.get(id=id)
    except Employee.DoesNotExist:
        return Response(
            {'error':'Employee not found'},status=404
        )    
    serializer=EmployeeSerializer(employee)
    return Response(serializer.data)


# to fetch the active employee
@api_view(['GET'])
def get_active_employee(request):
        employees=Employee.objects.filter(status='ACTIVE')
        if not employees:
            return Response(
                {'message': 'No active employees '},
                status=404
            )
        serializer=EmployeeSerializer(employees, many=True)  #many serializer expects many objects not just one
        return Response(serializer.data)


# update empployee
@api_view(['PUT'])
def update_employee(request, id):
    try:
        employee = Employee.objects.get(id=id)
    except Employee.DoesNotExist:
        return Response(
            {'error':'Employee not found'},status=404
        )
    serializer = EmployeeSerializer(
        employee,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)

# delete employee
@api_view(['DELETE'])
def delete_employee(request, id):
    try:
        employee=Employee.objects.get(id=id)
    except Employee.DoesNotExist:
        return Response(
            {'error':'Employee not found'},status=404
        )
    if employee.status=='INACTIVE':
        return Response({'message': 'Employee is already INACTIVE'},status=400)
    employee.status = 'INACTIVE'
    employee.save()

    return Response({
        'message':'Employee marked as INACTIVE'
    })  