# GlobalTech Customer Management System

---

## Project Overview

This project builds a basic business management system for **GlobalTech Solutions**. It demonstrates how Python dictionaries can be used to organize and manage data such as:
- Customers
- Services and pricing
- Projects
- Budgets and financial summaries

The program also performs calculations, analysis, and generates reports based on the stored data.

---

## Key Features

### Customer Management
- Stores customer details (company, contact, email, phone)
- Allows lookup of specific customers
- Updates customer information
- Validates customer data structure

---

### Services and Pricing
- Defines service categories with hourly rates
- Categorizes services into pricing tiers (Basic, Standard, Premium)
- Applies rate adjustments (e.g., 10% increase)

---

### Project Management
- Assigns projects to customers
- Tracks:
  - Project name
  - Service type
  - Hours worked
  - Budget
- Calculates project costs based on hourly rates

---

### Data Analysis

#### Service Usage
- Counts how often each service is used across all projects

#### Financial Analysis
- Total, minimum, and maximum project hours
- Customer-level budget summaries
- Average and total spending per customer

#### Customer Insights
- Identifies active customers (those with projects)
- Generates budget summaries using dictionary comprehensions

---

### Reporting

The program prints:
- Customer lists and details
- Project cost calculations
- Service usage statistics
- Financial summaries
- Customer budget reports
- Project status summaries

---

### Advanced Features

- Dictionary comprehensions for:
  - Adjusted service rates
  - Filtering active customers
  - Budget calculations
  - Service pricing tiers

- Functions for:
  - Customer validation
  - Budget analysis
  - Service recommendations

---

### Service Recommendation System
- Suggests new services for customers based on what they haven’t used yet

---

## Technologies Used

- **Python**
- Core concepts:
  - Dictionaries
  - Loops
  - Functions
  - Conditionals
  - List & dictionary comprehensions

---

## How to Run

### 1. Run the Script
```bash
python your_script_name.py
