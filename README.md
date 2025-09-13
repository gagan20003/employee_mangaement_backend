# Django REST Framework MongoDB Assessment

A comprehensive Django REST Framework API built with MongoDB integration for employee management system. This project demonstrates CRUD operations, advanced filtering, search functionality, and statistical analysis.

## 🚀 Features Implemented

### Core Features
- ✅ **Complete CRUD Operations** - Create, Read, Update, Delete employees
- ✅ **MongoDB Integration** - Using Djongo for seamless MongoDB operations
- ✅ **Pagination** - Page-based pagination with customizable page sizes
- ✅ **Advanced Filtering** - Filter employees by department
- ✅ **Skill-based Search** - Search employees by specific skills
- ✅ **Statistical Analysis** - Calculate average salary by department

### Technical Features
- ✅ **Django REST Framework** - RESTful API architecture
- ✅ **ModelViewSet** - Automatic CRUD endpoint generation
- ✅ **Custom Serializers** - Data serialization and validation
- ✅ **Query Parameters** - Flexible filtering and search
- ✅ **JSONField Support** - Array-based skills storage
- ✅ **Custom Lookup Fields** - Employee ID-based lookups
- ✅ **Partial Updates** - PATCH support for partial updates

## 📋 API Endpoints

### Base URL
```
http://localhost:8000
```

### 1. Employee Management (CRUD Operations)

#### List All Employees
- **Endpoint:** `GET /employees/`
- **Description:** Retrieve all employees with pagination and optional department filtering
- **Query Parameters:**
  - `page` (optional): Page number for pagination
  - `page_size` (optional): Number of employees per page (default: 10)
  - `department` (optional): Filter by department name (case-insensitive)

**Example Request:**
```bash
curl "http://localhost:8000/employees/?page=1&page_size=5&department=Engineering"
```

**Example Response:**
```json
{
    "count": 25,
    "next": "http://localhost:8000/employees/?page=2",
    "previous": null,
    "message": "Successfully retrieved 5 employees",
    "results": [
        {
            "employee_id": "EMP001",
            "name": "John Doe",
            "department": "Engineering",
            "salary": 75000,
            "joining_date": "2023-01-15",
            "skills": ["Python", "Django", "MongoDB"]
        }
    ]
}
```

#### Create New Employee
- **Endpoint:** `POST /employees/`
- **Description:** Create a new employee record
- **Content-Type:** `application/json`

**Example Request:**
```bash
curl -X POST "http://localhost:8000/employees/" \
  -H "Content-Type: application/json" \
  -d '{
    "employee_id": "EMP001",
    "name": "John Doe",
    "department": "Engineering",
    "salary": 75000,
    "joining_date": "2023-01-15",
    "skills": ["Python", "Django", "MongoDB"]
  }'
```

**Example Response:**
```json
{
    "message": "Employee 'John Doe' created successfully",
    "data": {
        "employee_id": "EMP001",
        "name": "John Doe",
        "department": "Engineering",
        "salary": 75000,
        "joining_date": "2023-01-15",
        "skills": ["Python", "Django", "MongoDB"]
    }
}
```

#### Get Specific Employee
- **Endpoint:** `GET /employees/{employee_id}/`
- **Description:** Retrieve a specific employee by employee_id

**Example Request:**
```bash
curl "http://localhost:8000/employees/EMP001/"
```

**Example Response:**
```json
{
    "message": "Successfully retrieved employee 'John Doe'",
    "data": {
        "employee_id": "EMP001",
        "name": "John Doe",
        "department": "Engineering",
        "salary": 75000,
        "joining_date": "2023-01-15",
        "skills": ["Python", "Django", "MongoDB"]
    }
}
```

#### Update Employee
- **Endpoint:** `PUT /employees/{employee_id}/` or `PATCH /employees/{employee_id}/`
- **Description:** Update employee information (PUT for full update, PATCH for partial update)

**Example Request (PATCH):**
```bash
curl -X PATCH "http://localhost:8000/employees/EMP001/" \
  -H "Content-Type: application/json" \
  -d '{
    "salary": 80000,
    "skills": ["Python", "Django", "MongoDB", "React"]
  }'
```

**Example Response:**
```json
{
    "message": "Employee 'John Doe' updated successfully",
    "data": {
        "employee_id": "EMP001",
        "name": "John Doe",
        "department": "Engineering",
        "salary": 80000,
        "joining_date": "2023-01-15",
        "skills": ["Python", "Django", "MongoDB", "React"]
    }
}
```

#### Delete Employee
- **Endpoint:** `DELETE /employees/{employee_id}/`
- **Description:** Delete an employee record

**Example Request:**
```bash
curl -X DELETE "http://localhost:8000/employees/EMP001/"
```

**Example Response:**
```json
{
    "message": "Employee 'John Doe' has been successfully deleted."
}
```

### 2. Other Features

#### Average Salary by Department
- **Endpoint:** `GET /employees/avg-salary/`
- **Description:** Calculate and return average salary for each department

**Example Request:**
```bash
curl "http://localhost:8000/employees/avg-salary/"
```

**Example Response:**
```json
{
    "message": "Successfully calculated average salary for 3 departments",
    "data": [
        {
            "department": "Engineering",
            "avg_salary": 85000.0
        },
        {
            "department": "Human Resources",
            "avg_salary": 60000.0
        },
        {
            "department": "Marketing",
            "avg_salary": 55000.0
        }
    ]
}
```

#### Search Employees by Skill
- **Endpoint:** `GET /employees/search/?skill={skill_name}`
- **Description:** Search for employees who have a specific skill
- **Query Parameters:**
  - `skill` (required): The skill to search for

**Example Request:**
```bash
curl "http://localhost:8000/employees/search/?skill=Python"
```

**Example Response:**
```json
{
    "message": "Found 3 employees with skill 'Python'",
    "search_skill": "Python",
    "data": [
        {
            "employee_id": "EMP001",
            "name": "John Doe",
            "department": "Engineering",
            "salary": 75000,
            "joining_date": "2023-01-15",
            "skills": ["Python", "Django", "MongoDB"]
        }
    ]
}
```

## 📊 Data Model

### Employee Model
```python
class Employee(models.Model):
    employee_id = models.CharField(max_length=20, unique=True, primary_key=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    salary = models.IntegerField()
    joining_date = models.DateField()
    skills = models.JSONField()  # Array of skills
```

### Field Descriptions
- **employee_id**: Unique identifier for the employee (Primary Key)
- **name**: Full name of the employee
- **department**: Department where the employee works
- **salary**: Annual salary of the employee
- **joining_date**: Date when the employee joined the company
- **skills**: Array of skills possessed by the employee

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- MongoDB 4.0+
- pip (Python package manager)

### Installation Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd drf_mongo_assessment
```

2. **Create virtual environment**
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure MongoDB**
   - Ensure MongoDB is running on `localhost:27017`
   - The database name is `assessment_db`

5. **Run migrations**
```bash
python manage.py migrate
```

6. **Start the development server**
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

## 📝 Requirements

```
Django==3.2.25
djangorestframework==3.14.0
djongo==1.3.6
pymongo==3.12.3
```

## 🧪 Testing the API

### Using cURL

#### Test All CRUD Operations
```bash
# 1. Create an employee
curl -X POST "http://localhost:8000/employees/" \
  -H "Content-Type: application/json" \
  -d '{
    "employee_id": "EMP001",
    "name": "John Doe",
    "department": "Engineering",
    "salary": 75000,
    "joining_date": "2023-01-15",
    "skills": ["Python", "Django", "MongoDB"]
  }'

# 2. List all employees
curl "http://localhost:8000/employees/"

# 3. Get specific employee
curl "http://localhost:8000/employees/EMP001/"

# 4. Update employee
curl -X PATCH "http://localhost:8000/employees/EMP001/" \
  -H "Content-Type: application/json" \
  -d '{"salary": 80000}'

# 5. Search by skill
curl "http://localhost:8000/employees/search/?skill=Python"

# 6. Get average salary by department
curl "http://localhost:8000/employees/avg-salary/"

# 7. Delete employee
curl -X DELETE "http://localhost:8000/employees/EMP001/"
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
MONGODB_HOST=localhost
MONGODB_PORT=27017
MONGODB_NAME=assessment_db
```

### Database Configuration
The project uses Djongo to connect to MongoDB:
```python
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'assessment_db',
        'ENFORCE_SCHEMA': False,
        'CLIENT': {
            'host': 'mongodb://localhost:27017/',
        }
    }
}
```

## 📈 API Response Codes

| Code | Description | Usage |
|------|-------------|-------|
| 200 | OK | Successful GET, PUT, PATCH, DELETE |
| 201 | Created | Successful POST (employee creation) |
| 400 | Bad Request | Validation errors, missing parameters |
| 404 | Not Found | Employee not found, invalid ID |
| 500 | Internal Server Error | Server-side errors |

## 🚨 Error Handling

The API provides comprehensive error handling with meaningful messages:

### Validation Errors (400)
```json
{
    "message": "Failed to create employee",
    "errors": {
        "employee_id": ["This field is required."],
        "salary": ["Ensure this value is greater than or equal to 0."]
    }
}
```

### Not Found Errors (404)
```json
{
    "message": "Employee with ID 'EMP999' not found",
    "error": "Employee not found"
}
```

### Missing Parameters (400)
```json
{
    "message": "Please provide a skill parameter to search for employees",
    "error": "Missing skill parameter",
    "data": []
}
```

## 🎯 Key Features Explained

### 1. Pagination
- **Default page size**: 10 employees per page
- **Customizable**: Use `page_size` parameter
- **Navigation**: `next` and `previous` URLs provided
- **Count**: Total number of employees available

### 2. Filtering
- **Department filtering**: Case-insensitive department search
- **Query parameter**: `?department=Engineering`
- **Combined with pagination**: Works with page parameters

### 3. Search Functionality
- **Skill-based search**: Find employees by specific skills
- **Case-insensitive**: Partial skill matching
- **Array search**: Searches within JSON array field
- **Required parameter**: Must provide `skill` parameter

### 4. Statistical Analysis
- **Average salary calculation**: Per department analysis
- **MongoDB aggregation**: Uses Django ORM with MongoDB
- **Ordered results**: Sorted by department name
- **Empty data handling**: Graceful handling of no data

### 5. Data Validation
- **Required fields**: All fields except skills are required
- **Data types**: Proper validation for each field type
- **Unique constraints**: Employee ID must be unique
- **Date validation**: Proper date format validation

