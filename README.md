# PayoutPartner 
This project generates invoice data for freelancers and creates a monthly income report showing total income,GST,customer-wise income,and a visualization.

## Part 1 – Data Generation
I generated 1000 realistic invoice records for three freelancers:
- Plumber
- Electrician
- Carpenter
Each freelancer works on projects for construction companies and invoices weekly.

### Fields I Used
- Invoice ID-Unique invoice identifier
- Invoice Date-Enables reporting
- Freelancer ID-Unique freelancer identifier
- Freelancer Name-Identifying the freelancer
- Trade-Freelancer's profession sepecification
- Company Name-customer identification
- Project ID-unique identifier for project
- Project Name-project description
- Hours Worked
- Hourly Rate-Rate charged per hour
- Subtotal-Income before GST
- GST Amount-Tax collected on invoice
- Total Amount-Final invoice value

---

## Part 2 – Monthly Income Report
The notebook generates a monthly report for one freelancer(Arjun Sharma).
Metrics included:
- Total Income
- Total GST
- Total Invoice Amount
- Income by Customer
- Income Visualization Chart

---

## Part 3 – Short Answers

### If the freelancer needed an annual report instead of monthly, what would you add or change?
For an annual report,I would include data for the entire year instead of a single month. Along with total yearly income and GST,I would also add a month-wise income trend so that the freelancer can see which months are more profitable.Also, I would show the top customers for the year.

### What did you do to make it easy to understand?
I focused on showing the most important information first,such as total income,GST,and customer-wise income.I used clear labels and a chart to make the report easier to read. In a real application,I would present this information in a dashboard instead of a notebook so that freelancers can understand it as they don't have any technical knowledge.

### What would you improve with more time?
If I had more time,I would build an interactive dashboard where users can select different freelancers and months.I would also add features such as exporting the report as a PDF,estimating the tax,and more detailed customer analysis.

## How to Run

1. Generate the dataset:
```bash
python data_generate.py
```
This will create:
```text
data/invoices.csv
```

2. Start Jupyter Notebook:
```bash
jupyter notebook
```

3. Open:
```text
report.ipynb
```

4. Run all cells to generate the monthly income report.
