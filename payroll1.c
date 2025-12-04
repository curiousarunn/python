import csv

//  --- Constants for Calculation ---
TAX_RATE = 0.10  # 10% tax rate for simplicity
PF_RATE = 0.05   # 5% Provident Fund deduction
DATA_FILE = 'employee_payroll.csv'

//  --- Headers for the CSV file ---
FIELDNAMES = ['employee_id', 'name', 'department', 'salary', 'deductions', 'net_pay']