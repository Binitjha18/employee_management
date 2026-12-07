from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Department, Employee
from .serializers import DepartmentSerializer, EmployeeSerializer

from rest_framework.permissions import AllowAny
from .auth_serializers import UserRegistrationSerializer


from rest_framework.permissions import IsAuthenticated
from .auth_serializers import UserProfileSerializer

from .permissions import IsAdminOrReadOnly

class DepartmentListCreateAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    # GET: Retrieve all departments
    def get(self, request):

        departments = Department.objects.all()

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # POST: Create a department
    def post(self, request):

        serializer = DepartmentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class DepartmentDetailAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]

    def get_object(self, pk):
        try:
            return Department.objects.get(pk=pk)
        except Department.DoesNotExist:
            return None

    # GET department by ID
    def get(self, request, pk):
        department = self.get_object(pk)

        if department is None:
            return Response(
                {"error": "Department not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = DepartmentSerializer(department)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PUT - Update department
    def put(self, request, pk):
        department = self.get_object(pk)

        if department is None:
            return Response(
                {"error": "Department not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = DepartmentSerializer(
            department,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "message": "Department updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE department
    def delete(self, request, pk):
        department = self.get_object(pk)

        if department is None:
            return Response(
                {"error": "Department not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        department.delete()

        return Response(
            {"message": "Department deleted successfully"},
            status=status.HTTP_200_OK
        )
class EmployeeListCreateAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    # GET - Fetch all employees
    def get(self, request):
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # POST - Create employee
    def post(self, request):
        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "message": "Employee created successfully",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class EmployeeDetailAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    def get_object(self, pk):
        try:
            return Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return None

    # GET - Fetch employee by ID
    def get(self, request, pk):
        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(employee)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # PUT - Update employee
    def put(self, request, pk):
        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "message": "Employee updated successfully",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE - Delete employee
    def delete(self, request, pk):
        employee = self.get_object(pk)

        if employee is None:
            return Response(
                {"error": "Employee not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        employee.delete()

        return Response(
            {"message": "Employee deleted successfully"},
            status=status.HTTP_200_OK
        )



class UserRegistrationAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserRegistrationSerializer(
            data=request.data
        )

        if serializer.is_valid():
            user = serializer.save()

            return Response(
                {
                    "message": "User registered successfully",
                    "data": {
                        "id": user.id,
                        "username": user.username,
                        "email": user.email
                    }
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



class UserProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = UserProfileSerializer(request.user)

        return Response(
            {
                "message": "User profile fetched successfully",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )