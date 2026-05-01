
# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - customer MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
services = {
    "Server Optimization": 150,
    "Coding": 175,
    "Cybersecurity": 220,
    "Cloud Migration": 200,
    "Technical Support": 100
}


# TODO 2: Create customer dictionaries
# Each customer should have: company_name, contact_person, email, phone
# Create at least 4 customer dictionaries
# Example: customer1 = {"company_name": "ABC Corp", "contact_person": "John Smith", ...}
customer1 = {
    "company_name": "CBB Tech",
    "contact_person": "Johnny AppleSeed",
    "email": "john@CBB.com",
    "phone": "123-4567"
}

customer2 = {
    "company_name": "Daves Mild Steak",
    "contact_person": "Dave Steaksyum",
    "email": "dave@gmail.com",
    "phone": "789-1234"
}

customer3 = {
    "company_name": "StPattysLepruchans",
    "contact_person": "Lewis Hamilton",
    "email": "hamilton@shorty.com",
    "phone": "555-3333"
}

customer4 = {
    "company_name": "Skyline Ventures",
    "contact_person": "Emily Davis",
    "email": "emily@skyline.com",
    "phone": "471-7471"
}

# TODO 3: Create a master customers dictionary
# Store in variable: customers
# Use customer IDs as keys and customer dictionaries as values
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}


# TODO 4: Display all customers
print("\nAll customers:")
print("-" * 60)

for customer in customers.values():
    print("Company:", customer["company_name"])
    print("Contact:", customer["contact_person"])
    print("Email:", customer["email"])
    print("Phone:", customer["phone"])
    print()

# TODO 5: Look up specific customers
# Use dictionary access to:
# - Get and display customer C002's information (store in c002_info)
# - Get and display customer C003's contact person (store in c003_contact)
# - Try to get customer C999 (doesn't exist) using .get() with a default message (store in c999_info)
print("\n\ncustomer Lookups:")
print("-" * 60)

contact = customers["C001"] ["contact_person"]
missing_customer = customers.get("C999", "customer not found")
print(contact, missing_customer)

# Add your code here

# TODO 6: Update customer information
# - Change customer C001's phone number
# - Add a new field "industry" to customer C002
# - Display the updated customer information
print("\n\nUpdating customer Information:")
print("-" * 60)

customers["C001"] ["phone"] = "718-3094"
customers["C002"] ["industry"] = "analytics"

# TODO 7: Create project dictionaries for each customer
# Each project: {"name": "Project Name", "service": "Service Type", "hours": X, "budget": Y}
print("\n\nProject Information:")
print("-" * 60)

projects = {
    "C001": [
        {"name": "Broadcasting improvements", "service": "Server Optimization", "hours": 120, "budget": 18000},
        {"name": "Network Audit", "service": "Cybersecurity", "hours": 40, "budget": 9000}
    ],
    "C002": [
        {"name": "E-Commerce Redesign", "service": "Coding", "hours": 80, "budget": 12000},
    ],
    "C003": [
        {"name": "Risk Analytics Platform", "service": "Cloud Migration", "hours": 100, "budget": 17500},
    ],
    "C004": [
        {"name": "Hardware Upgrades", "service": "Technical Support", "hours": 110, "budget": 17600},
    ]
}


# TODO 8: Calculate project costs
# For each project, calculate: cost = hourly_rate * hours
# Display each project with its calculated cost

print("\n\nProject Cost Calculations:")
print("-" * 60)

for plist in projects.values():
    for p in plist:
        rate = services[p["service"]]
        p["cost"] = rate * p["hours"]
        print(p["name"], "->", p["cost"])
        

# TODO 9: customer statistics using dictionary methods

print("\n\ncustomer Statistics:")
print("-" * 60)

print(list(customers.keys()))
print(list(customers.values()))
print(list(services.items()))

# TODO 10: Service usage analysis

print("\n\nService Usage Analysis:")
print("-" * 60)

service_counts = {}

for plist in projects.values():
    for project in plist:
        service = project["service"]
        service_counts[service] = service_counts.get(service, 0) + 1

print(service_counts)

# TODO 11: Financial aggregations

print("\n\nFinancial Summary:")
print("-" * 60)

project_hours = [p["hours"] for plist in projects.values() for p in plist]
print("Total hours:", sum(project_hours))
print("Min hours:", min(project_hours))
print("Max hours:", max(project_hours))

# TODO 12: customer summary report
# For each customer, show:
# - customer details
# - Number of projects
# - Total hours
# - Total budget

print("\n\ncustomer Summary Report:")
print("-" * 60)

for cid, plist in projects.items():
    total_budget = sum(p["budget"] for p in plist)
    print (f"{cid} total budget: ${total_budget}")


# TODO 13: Create rate adjustments using dictionary comprehension

print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)

updated_rates = {k: v * 1.1 for k, v in services.items()}
print(updated_rates)


# TODO 14: Filter customers using dictionary comprehension

print("\n\nActive customers (with projects):")
print("-" * 60)

active_customers = {cid: customers[cid] for cid in projects if cid in customers}
print(active_customers)

# TODO 15: Create project summaries using dictionary comprehension

print("\n\ncustomer Budget Totals:")
print("-" * 60)

customer_budgets = {cid: sum(p["budget"] for p in plist) for cid, plist in projects.items()}
print(customer_budgets)

# TODO 16: Service pricing tiers using dictionary comprehension

print("\n\nService Pricing Tiers:")
print("-" * 60)

service_tiers = {
    service: "Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic"
    for service, rate in services.items()
}
print(service_tiers)

# TODO 17: customer validation function

print("\n\ncustomer Validation:")
print("-" * 60)

def validate_customer(customer):
    required = {"company_name", "contact_person", "email", "phone"}
    return required.issubset(customer.keys())

for cid, cdata in customers.items():
    print(cid, validate_customer(cdata))


# TODO 18: Project status tracking with loops and conditionals

print("\n\nProject Status Summary:")
print("-" * 60)

status_counts = {"active": 0, "completed": 0, "pending": 0}

for plist in projects.values():
    for project in plist:
        project["status"] = "active"
        status_counts[project["status"]] += 1
        
print(status_counts)

# TODO 19: Budget analysis function with aggregation

def analyze_customer_budgets(projects_dict):
    result = {}

    for cid, plist in projects_dict.items():
        count = len(plist)
        total = sum(p["budget"] for p in plist)
        avg = total / count if count > 0 else 0

        result[cid] = {
            "total": total,
            "average": avg,
            "count": count
        }

    return result

print("\n\nDetailed Budget Analysis:")
print("-" * 60)
print(analyze_customer_budgets(projects))


# TODO 20: Service recommendation system

print("\n\nService Recommendations:")
print("-" * 60)
def recommend_services(customer_id, customers, projects, services):

    used_services = []

    # find services the customer already used
    if customer_id in projects:
        for project in projects[customer_id]:
            used_services.append(project["service"])

    recommendations = []

    # recommend services they haven't used
    for service in services:
        if service not in used_services:
            recommendations.append(service)

    return recommendations

for cid in customers:
    rec = recommend_services(cid, customers, projects, services)
    print(cid, "recommended services:", rec) 