import csv
import random
from datetime import date, timedelta

random.seed(42)

FREELANCERS = [
    {"id": "FL001", "name": "Arjun Sharma",   "trade": "Plumber",      "rate": 850},
    {"id": "FL002", "name": "Ravi Mehta",     "trade": "Electrician",  "rate": 950},
    {"id": "FL003", "name": "Suresh Rawat",   "trade": "Carpenter",    "rate": 780},
]

COMPANIES = [
    "Himalaya Constructions",
    "Dehradun Builders & Co",
    "Alpine Infrastructure Ltd",
    "Uttarakhand Projects Corp",
    "Shivalik Construction Group",
    "Ridgeline Developers",
]

PROJECT_TYPES = [
    "Residential Complex Phase",
    "Commercial Tower Block",
    "Office Park Fitout",
    "Highway Rest Stop",
    "School Renovation",
    "Hospital Wing Extension",
]

GST_RATE = 0.18
START_DATE = date(2021, 1, 1)
END_DATE   = date(2024, 12, 31)


# Function to generate a random date between two given dates
def random_date_between(start, end):
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))

# Generate projects for each freelancer-company pair
projects = []
proj_id = 1
for fl in FREELANCERS:
    for comp in COMPANIES:
        num_projects = random.randint(3, 5)
        for _ in range(num_projects):
            p_start = random_date_between(START_DATE, date(2024, 4, 1))
            duration_weeks = random.randint(10, 40)
            p_end = min(p_start + timedelta(weeks=duration_weeks), END_DATE)
            proj_name = f"{random.choice(PROJECT_TYPES)} {proj_id}"
            projects.append({
                "proj_id":   f"PRJ{proj_id:03d}",
                "proj_name": proj_name,
                "freelancer": fl,
                "company":   comp,
                "start":     p_start,
                "end":       p_end,
            })
            proj_id += 1

rows = []
inv_id = 1
# For each project, generate weekly invoices until the project end date
for proj in projects:
    current = proj["start"]
    while current <= proj["end"]:
        fl = proj["freelancer"]
        if random.random() < 0.12:
            current += timedelta(weeks=1)
            continue
        hours    = round(random.uniform(20, 48), 1)
        rate     = fl["rate"] + random.randint(-50, 100)
        subtotal = round(hours * rate, 2)
        gst_amt  = round(subtotal * GST_RATE, 2)
        total    = round(subtotal + gst_amt, 2)
        status   = random.choices(
            ["Paid", "Pending", "Overdue"],
            weights=[80, 15, 5]
        )[0]
        rows.append({
            "invoice_id":      f"INV{inv_id:04d}",
            "freelancer_id":   fl["id"],
            "freelancer_name": fl["name"],
            "trade":           fl["trade"],
            "company_name":    proj["company"],
            "project_id":      proj["proj_id"],
            "project_name":    proj["proj_name"],
            "invoice_date":    current.strftime("%Y-%m-%d"),
            "hours_worked":    hours,
            "hourly_rate":     rate,
            "subtotal":        subtotal,
            "gst_rate":        GST_RATE,
            "gst_amount":      gst_amt,
            "total_amount":    total,
            "payment_status":  status,
        })
        inv_id += 1
        current += timedelta(weeks=1)

# Shuffle and limit to 1000 records 
random.shuffle(rows)
rows = rows[:1000]
rows.sort(key=lambda r: r["invoice_date"])
for i, r in enumerate(rows, 1):
    r["invoice_id"] = f"INV{i:04d}"

# Write to CSV
fieldnames = list(rows[0].keys())
with open("data/invoices.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)
print(f"Generated {len(rows)} records → data/invoices.csv")
