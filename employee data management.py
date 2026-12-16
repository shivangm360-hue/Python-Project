{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "ec8cb047-dd48-4772-ac87-b757058c04a6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Employee ID: 101\n",
      "Employee Name: Ravi Kumar\n",
      "Department: Backend\n",
      "Job Title: Python Developer\n",
      "Salary: 30000\n",
      "Employment Status: Active\n"
     ]
    }
   ],
   "source": [
    "employee_id = 101\n",
    "employee_name = \"Ravi Kumar\"\n",
    "department = \"Backend\"\n",
    "job_title = \"Python Developer\"\n",
    "salary = 30000\n",
    "employment_status = \"Active\"\n",
    "\n",
    "print(\"Employee ID:\", employee_id)\n",
    "print(\"Employee Name:\", employee_name)\n",
    "print(\"Department:\", department)\n",
    "print(\"Job Title:\", job_title)\n",
    "print(\"Salary:\", salary)\n",
    "print(\"Employment Status:\", employment_status)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "549cca67-2be2-4786-93a5-e27cfc99abf4",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Employee List: ['Ravi', 'Priya', 'Kiran', 'Nissi']\n",
      "First Employee: Ravi\n",
      "Total Employees: 4\n"
     ]
    }
   ],
   "source": [
    "employees = [\"Ravi\", \"Priya\", \"Kiran\", \"Nissi\"]\n",
    "\n",
    "print(\"Employee List:\", employees)\n",
    "print(\"First Employee:\", employees[0])\n",
    "print(\"Total Employees:\", len(employees))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "eed6ddd7-e8ff-476a-9b3a-8cffa185bba5",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Available Departments: ['HR', 'Backend', 'Finance', 'Testing']\n",
      "Total Departments: 4\n"
     ]
    }
   ],
   "source": [
    "departments = [\"HR\", \"Backend\", \"Finance\", \"Testing\"]\n",
    "\n",
    "print(\"Available Departments:\", departments)\n",
    "print(\"Total Departments:\", len(departments))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "33263233-26ac-4233-8ead-47347b8942f8",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Employee ID: 101\n",
      "Name: Ravi Kumar\n",
      "Department: Backend\n",
      "Job Title: Python Developer\n",
      "Salary: 30000\n",
      "Status: Active\n"
     ]
    }
   ],
   "source": [
    "employee = {\n",
    "    \"employee_id\": 101,\n",
    "    \"name\": \"Ravi Kumar\",\n",
    "    \"department\": \"Backend\",\n",
    "    \"job_title\": \"Python Developer\",\n",
    "    \"salary\": 30000,\n",
    "    \"status\": \"Active\"\n",
    "}\n",
    "\n",
    "print(\"Employee ID:\", employee[\"employee_id\"])\n",
    "print(\"Name:\", employee[\"name\"])\n",
    "print(\"Department:\", employee[\"department\"])\n",
    "print(\"Job Title:\", employee[\"job_title\"])\n",
    "print(\"Salary:\", employee[\"salary\"])\n",
    "print(\"Status:\", employee[\"status\"])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "40137794-9ff0-4539-9435-9d5fd1d55ef1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "SMART HR EMPLOYEE RECORDS\n",
      "-------------------------\n",
      "Total Employees: 3\n",
      "First Employee: Ravi\n",
      "Second Employee: Priya\n",
      "Third Employee: Kiran\n"
     ]
    }
   ],
   "source": [
    "employees = [\n",
    "    {\n",
    "        \"id\": 101,\n",
    "        \"name\": \"Ravi\",\n",
    "        \"department\": \"Backend\",\n",
    "        \"salary\": 30000\n",
    "    },\n",
    "    {\n",
    "        \"id\": 102,\n",
    "        \"name\": \"Priya\",\n",
    "        \"department\": \"HR\",\n",
    "        \"salary\": 25000\n",
    "    },\n",
    "    {\n",
    "        \"id\": 103,\n",
    "        \"name\": \"Kiran\",\n",
    "        \"department\": \"Testing\",\n",
    "        \"salary\": 28000\n",
    "    }\n",
    "]\n",
    "\n",
    "print(\"SMART HR EMPLOYEE RECORDS\")\n",
    "print(\"-------------------------\")\n",
    "\n",
    "print(\"Total Employees:\", len(employees))\n",
    "print(\"First Employee:\", employees[0][\"name\"])\n",
    "print(\"Second Employee:\", employees[1][\"name\"])\n",
    "print(\"Third Employee:\", employees[2][\"name\"])"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "ece8a893-0536-411b-82d9-9ece057017b1",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.14"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
