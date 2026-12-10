#!/usr/bin/env python3
"""
Builds every page of the portfolio from the data in this file.

  How to use:   cd ~/portfolio  &&  python3 build.py

Edit the CONTENT section below (projects, experience, stats...), run the
command above, then refresh the browser. The output is plain HTML that
Netlify serves as-is.

Your email address is read from the file  contact-email.txt  (one line),
or from the PORTFOLIO_EMAIL environment variable. If neither exists, the
email links are simply left out and the contact form still works.
"""
import json, os, html
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://afeezlaguda.netlify.app"
CV_FILE = "cv/Afeez-Laguda-CV.pdf"            # drop your CV here and rebuild: the CV buttons appear automatically
HAS_CV = os.path.exists(os.path.join(ROOT, CV_FILE))
SHOW_TESTIMONIALS = False                     # switch on once you have real quotes (edit TESTIMONIALS below)
E = html.escape

def _email():
    v = os.environ.get("PORTFOLIO_EMAIL", "").strip()
    f = os.path.join(ROOT, "contact-email.txt")
    if not v and os.path.exists(f):
        with open(f, encoding="utf-8") as fh: v = fh.read().strip()
    return v

# =====================================================================
# CONTENT
# =====================================================================
ME = dict(
    name="Afeez Laguda", title="Data Engineer & Senior BI Developer",
    email=_email(), phone="+44 7488 445139", phone_href="+447488445139",
    linkedin="https://www.linkedin.com/in/afeez-laguda-7b2256150/",
    github="https://github.com/adeyemi-dev",
    instagram="https://www.instagram.com/dataexplainedsimply/",
    location="London, UK",
)

LOGO = {  # short name -> file in img/logos
    "databricks": "databricks-icon.svg", "spark": "spark-icon.svg", "pbi": "microsoft-power-bi.svg",
    "azure": "microsoft-azure.svg", "python": "python.svg", "salesforce": "salesforce.svg",
    "snowflake": "snowflake-icon.svg", "aws": "aws.svg", "airflow": "airflow-icon.svg", "dbt": "dbt-icon.svg",
    "kafka": "kafka-icon.svg", "pa": "microsoft-power-automate.svg", "sharepoint": "microsoft-sharepoint.svg",
    "teams": "microsoft-teams.svg", "netsuite": "oracle.svg", "hubspot": "hubspot.svg", "tableau": "tableau-icon.svg",
    "sqlserver": "sql-server.svg", "sql": "sql.svg", "api": "api.svg", "pendo": "events.svg", "yaypay": "invoice.svg",
    "git": "git-icon.svg", "github": "github-icon.svg", "jira": "jira.svg", "pandas": "pandas-icon.svg",
    "numpy": "numpy.svg", "sklearn": "scikit-learn.svg", "looker": "looker-icon.svg", "udemy": "udemy-icon.svg",
    "microsoft": "microsoft-icon.svg",
}
TECH_LOGO = {  # chip text -> logo (chips without a match just show text)
    "Databricks": "databricks", "Databricks on Azure": "databricks", "Delta Lake": "databricks", "Unity Catalog": "databricks",
    "PySpark": "spark", "Spark SQL": "spark", "Apache Spark": "spark", "Power BI": "pbi", "Power BI Paginated Reports": "pbi",
    "DAX": "pbi", "Power Query": "pbi", "Python": "python", "Salesforce": "salesforce", "Salesforce Composite API": "salesforce",
    "Salesforce (Apex, Visualforce)": "salesforce", "Snowflake": "snowflake", "SQL Server": "sqlserver", "SQL": "sql",
    "T-SQL": "sql", "SQL stored procedures": "sql", "Power Automate": "pa", "NetSuite": "netsuite", "HubSpot": "hubspot",
    "Tableau": "tableau", "Azure Data Factory": "azure", "Microsoft Azure": "azure", "REST APIs": "api", "OAuth 2.0": "api",
    "Pendo API": "pendo", "YayPay": "yaypay", "Git": "git", "GitHub": "github", "JIRA": "jira", "pandas": "pandas",
    "NumPy": "numpy", "scikit-learn": "sklearn", "Looker Studio": "looker", "Apache Airflow": "airflow", "dbt": "dbt",
    "Python ETL": "python", "AWS": "aws", "Snowflake SQL": "snowflake", "Databricks Workflows": "databricks",
    "Semantic models": "pbi", "Paginated reports": "pbi", "Deployment Pipelines": "pbi", "RLS / CLS": "pbi",
    "Reverse ETL": "salesforce", "Agile / Scrum": "jira", "CI/CD patterns": "github",
}
CATS = {"de": "Data Engineering", "bi": "Business Intelligence", "personal": "Personal & open-source", "early": "Earlier career"}
CLIENT = "Datagene"

# flow stages: (title, subtitle, [logo keys]); "L:bronze" / "L:silver" / "L:gold" draw a medallion-layer swatch
P = []
P.append(dict(
    slug="databricks-lakehouse", cat="de", featured=True,
    title="Databricks Lakehouse Architecture",
    short="Designed and built a governed Bronze/Silver/Gold lakehouse that unified five fragmented systems into one trusted source of truth.",
    role="Designer & Lead Engineer", client=CLIENT,
    tech=["Databricks on Azure", "Delta Lake", "PySpark", "Spark SQL", "Unity Catalog", "Medallion Architecture", "SCD Type 2", "Kimball modelling"],
    viz=dict(big="500K+", label="records unified from 5 source systems", logos=["databricks", "spark", "azure", "pbi"]),
    problem="The business ran on five disconnected systems (Salesforce, HubSpot, NetSuite, YayPay and Pendo), and most reporting lived in spreadsheets. There was no single, governed foundation for BI, reverse-ETL or management reporting, so different teams brought different numbers to the same meeting.",
    built="I designed and implemented the lakehouse end to end, from ingestion patterns to the semantic layer Power BI reads from.",
    points=[
        ("Bronze:", "append-only raw ingestion from every source, with lineage metadata so any number can be traced back to where it came from."),
        ("Silver:", "cleansed, de-duplicated and type-standardised data, with SCD Type 2 history on contracts, accounts and opportunities, and automated validation on every load."),
        ("Gold:", "Kimball star schemas with metric definitions signed off by the business, feeding the Power BI semantic layer."),
        ("Governance:", "Unity Catalog across all three layers, credentials in the Databricks Secrets vault, and Git-backed deployment."),
    ],
    impact=[("500K+", "records integrated across five systems"), ("2× daily", "processing of millions of Pendo behavioural events"),
            ("30+", "Power BI dashboards and reverse-ETL pipelines fed"), ("25+", "stakeholders now using it as the single source of truth")],
    flow=[("Source systems", "Salesforce, HubSpot, NetSuite, YayPay, Pendo", ["salesforce", "hubspot", "netsuite", "pendo"]),
          ("Bronze", "Raw, append-only, with lineage", ["L:bronze"]),
          ("Silver", "Cleansed, SCD Type 2, validated", ["L:silver"]),
          ("Gold", "Kimball star schemas", ["L:gold"]),
          ("Consumers", "Power BI, reverse-ETL, management reporting", ["pbi", "salesforce"])],
))
P.append(dict(
    slug="sql-server-to-databricks-migration", cat="de", featured=True,
    title="SQL Server → Databricks Migration & Reconciliation",
    short="Led a warehouse migration to the lakehouse and reconciled every table until both platforms returned identical numbers.",
    role="Lead Engineer", client=CLIENT,
    tech=["SQL Server", "Databricks", "PySpark", "Delta Lake"],
    viz=dict(big="0", label="reporting-layer incidents after migration", logos=["sqlserver", "databricks"]),
    problem="An existing SQL Server data warehouse had to move to the Databricks lakehouse, without changing a single number in any downstream report. In a migration, one silent discrepancy is enough to destroy trust in the whole platform.",
    built="I led the migration end to end and treated reconciliation as the main deliverable, not an afterthought.",
    points=[
        ("Source-to-target reconciliation", "on every migrated table: row counts, column-level aggregates (sums, averages, distinct counts), null distributions, referential integrity and sample record checks."),
        ("Iterated until identical:", "tables were only signed off once both platforms returned the same results."),
        ("Automated validation routines", "run after every incremental load, so drift is caught before anyone sees it."),
        ("Documented sign-off", "with business owners to resolve schema mismatches, data-type conversions and business-rule differences."),
    ],
    impact=[("0", "reporting-layer incidents after go-live"), ("100%", "of migrated tables reconciled source-to-target"),
            ("1", "reconciliation playbook, now the team's reference for platform work")],
    flow=[("SQL Server", "Legacy data warehouse", ["sqlserver"]), ("Migrate", "PySpark pipelines into Delta Lake", ["spark"]),
          ("Reconcile", "Counts, aggregates, nulls, keys, samples", ["sql"]), ("Databricks", "Signed-off lakehouse tables", ["databricks"])],
))
P.append(dict(
    slug="contract-health-score-pipeline", cat="de", featured=True,
    title="Contract Health Score Reverse-ETL",
    short="Sent modelled contract health scores from Databricks into Salesforce, cutting API calls per run from ~14,000 to ~70.",
    role="Lead Engineer", client=CLIENT,
    tech=["Databricks", "PySpark", "Salesforce Composite API", "OAuth 2.0", "Python"],
    viz=dict(big="14,000 → 70", label="Salesforce API calls per run (−99.5%)", logos=["databricks", "salesforce"]),
    problem="Sales and Customer Success needed contract health scores where they actually work, inside Salesforce, not in a separate BI tool. But a naive one-record-per-call sync would have burned through roughly 14,000 API calls every run, which isn't workable within Salesforce's API limits.",
    built="I built a reverse-ETL pipeline from Databricks into Salesforce and designed it around the API budget from day one.",
    points=[
        ("Batching:", "200 records per Composite API call instead of one call per record."),
        ("Change detection:", "only fields whose values actually changed are sent, so most runs move very little data."),
        ("Safety checks:", "data-readiness and record-count validation before every run, plus full audit logging."),
        ("Security:", "OAuth 2.0 authentication with credentials stored in the Databricks Secrets vault."),
    ],
    impact=[("~99.5%", "fewer API calls: about 14,000 down to about 70 per run"), ("13,983", "contracts scored in production"),
            ("10 / 10", "production runs succeeded with no manual intervention")],
    compare=dict(unit="API calls per run", before=("Naive sync", 14000, "~14,000"), after=("Optimised", 70, "~70"),
                 note="Batching 200 records per call and sending only changed fields."),
    flow=[("Databricks", "Modelled health scores", ["databricks"]), ("Validate", "Readiness and record-count checks", ["python"]),
          ("Batch + diff", "200 per call, changed fields only", ["api"]), ("Salesforce", "Scores on the contract record", ["salesforce"])],
))
P.append(dict(
    slug="salesforce-netsuite-yaypay-integration", cat="de", featured=True,
    title="Salesforce → NetSuite → YayPay Order Integration",
    short="Automated Sales Order creation across three systems, replacing a daily manual re-keying process.",
    role="Sole Engineer", client=CLIENT,
    tech=["Python", "REST APIs", "OAuth 2.0", "Salesforce", "NetSuite", "YayPay"],
    viz=dict(big="1,000+", label="Sales Orders automated with zero production failures", logos=["salesforce", "netsuite", "yaypay"]),
    problem="The operations team was manually re-keying every Sales Order from Salesforce into NetSuite and then YayPay. It was slow and error-prone, and it held up the order-to-cash cycle.",
    built="As the sole engineer, I built an end-to-end integration across all three systems.",
    points=[
        ("OAuth 2.0 authentication", "and REST-based record creation in each system."),
        ("Validation at every handoff,", "so a bad record stops at the boundary instead of travelling downstream."),
        ("Structured error handling and alerting,", "so failures are visible straight away rather than discovered at month end."),
    ],
    impact=[("1,000+", "Sales Orders automated"), ("0", "production failures since release"), ("Daily", "manual data-entry task removed")],
    flow=[("Salesforce", "Closed-won Sales Order", ["salesforce"]), ("Validate", "Checks at each handoff", ["python"]),
          ("NetSuite", "Order created via REST", ["netsuite"]), ("YayPay", "Receivables record created", ["yaypay"])],
))
P.append(dict(
    slug="pendo-behavioural-pipeline", cat="de",
    title="Pendo Behavioural Analytics Pipeline",
    short="High-volume ingestion of product engagement events into the lakehouse, twice a day.",
    role="Data Engineer", client=CLIENT,
    tech=["Databricks", "PySpark", "Pendo API", "Delta Lake"],
    viz=dict(big="Millions", label="of behavioural events processed twice daily", logos=["pendo", "databricks", "spark"]),
    problem="Product engagement signals were locked inside Pendo, a SaaS tool, so they couldn't be analysed alongside CRM, finance and contract data.",
    built="I built a high-volume ingestion pipeline that lands Pendo events in the Medallion architecture twice a day.",
    points=[("Twice-daily ingestion", "of millions of event records from the Pendo API into Bronze."),
            ("Modelled through Silver and Gold", "so engagement can be joined to accounts and contracts.")],
    impact=[("Millions", "of events processed twice daily"), ("2", "new uses: customer segmentation and executive engagement reporting")],
    flow=[("Pendo API", "Product engagement events", ["pendo"]), ("Bronze", "Raw events", ["L:bronze"]),
          ("Silver / Gold", "Modelled engagement", ["L:gold"]), ("Consumers", "Segmentation and exec reporting", ["pbi"])],
))
P.append(dict(
    slug="reporting-automation", cat="de", featured=True,
    title="Reporting Automation Platform",
    short="Self-initiated automation layer that cut manual reporting effort across the business by 60%.",
    role="Initiator / Builder", client=CLIENT,
    tech=["Power Automate", "Python ETL", "SQL stored procedures"],
    viz=dict(big="−60%", label="manual reporting effort across the business", logos=["pa", "python", "sql"]),
    problem="Manual reporting was eating analytical capacity across the business. Mornings went on copying, pasting and preparing data instead of analysing it.",
    built="Nobody asked for this. I spotted the problem, scoped it and shipped it myself.",
    points=[("Power Automate cloud flows", "to trigger and move work without anyone pressing a button."),
            ("Python ETL", "to collect and prepare the data automatically."),
            ("SQL stored procedures", "to apply consistent transformation logic in one place.")],
    impact=[("60%", "reduction in manual reporting effort across the business"), ("Self-started", "scoped and delivered on my own initiative")],
    compare=dict(unit="Relative manual reporting effort", before=("Before", 100, "100%"), after=("After", 40, "40%"),
                 note="Power Automate + Python ETL + SQL stored procedures working together."),
    flow=[("Trigger", "Power Automate cloud flow", ["pa"]), ("Extract & prep", "Python ETL", ["python"]),
          ("Transform", "SQL stored procedures", ["sql"]), ("Deliver", "Reports ready, no copy-paste", ["pbi"])],
))
P.append(dict(
    slug="unified-management-dashboard", cat="bi", featured=True,
    title="Unified Management Dashboard",
    short="Consolidated every operational, commercial and financial report into one Power BI source of truth for leadership.",
    role="Lead BI Developer", client=CLIENT,
    tech=["Power BI", "DAX", "Power Query", "Semantic model design"],
    viz=dict(big="1", label="source of truth for every weekly management meeting", logos=["pbi"]),
    problem="Leadership ran weekly management meetings off separate spreadsheets and dashboards that disagreed on the same KPIs. Every meeting had different numbers in it.",
    built="I built a single Power BI management dashboard and, more importantly, got the business to agree what each number means.",
    points=[("Consolidated", "every operational, commercial and financial report into one dashboard."),
            ("Agreed standard metric definitions", "with managers across Sales, Customer Success, Finance and Operations."),
            ("One semantic model:", "all downstream reports were routed through it, so consistency is enforced rather than hoped for.")],
    impact=[("1", "shared source of truth for leadership"), ("4", "functions aligned on metric definitions"),
            ("Weekly", "used for status reviews and operational decisions")],
    flow=[("Sources", "Ops, commercial and finance data", ["databricks"]), ("Agreed metrics", "Definitions signed off by 4 functions", ["sql"]),
          ("Semantic model", "One model behind every report", ["pbi"]), ("Management dashboard", "Weekly leadership meetings", ["pbi"])],
))
P.append(dict(
    slug="revenue-salesperson-report", cat="bi",
    title="Revenue & Salesperson Leading-Indicator Report",
    short="Early-warning report that shows sales risk before quarter-end: individual vs target, team vs target, pipeline health.",
    role="BI Developer", client=CLIENT,
    tech=["Power BI", "DAX", "SQL", "Semantic model design"],
    viz=dict(big="Weekly", label="pipeline review run straight from this report", logos=["pbi", "salesforce"]),
    problem="Sales leadership needed to spot risk early, such as salespeople tracking below target, stalling pipeline stages and thinning coverage, before quarter-end turned it into a problem.",
    built="I built a leading-indicator report and modelled the data behind it from scratch.",
    points=[("Tracks", "each salesperson against their target, each team against its target, and pipeline health at every funnel stage."),
            ("Modelled from scratch:", "salesperson/team hierarchy, month/quarter/YTD time handling, target-vs-actual measures, win rate and stage conversion.")],
    impact=[("Weekly", "pipeline review runs from this report"), ("Quarterly", "performance conversations use it as the reference")],
    flow=[("CRM data", "Opportunities and targets", ["salesforce"]), ("Model", "Hierarchy, time periods, targets", ["sql"]),
          ("DAX measures", "Win rate, conversion, coverage", ["pbi"]), ("Leading indicators", "Risk spotted early", ["pbi"])],
))
P.append(dict(
    slug="paginated-reports-salesforce", cat="bi",
    title="Power BI Paginated Reports in Salesforce",
    short="Embedded detailed Power BI reporting inside Salesforce for 50+ users, so nobody has to leave the CRM.",
    role="Senior BI Developer", client=CLIENT,
    tech=["Power BI Paginated Reports", "Salesforce (Apex, Visualforce)", "Embedded analytics"],
    viz=dict(big="~30%", label="faster reporting turnaround for 50+ CRM users", logos=["pbi", "salesforce"]),
    problem="Sales and Customer Success users wanted detailed operational reporting without leaving Salesforce, the tool they live in all day.",
    built="I embedded Power BI paginated reports directly inside Salesforce.",
    points=[("Embedded", "paginated reports in Salesforce using Apex and Visualforce."),
            ("Automated refresh,", "so the embedded reports are always current.")],
    impact=[("50+", "Salesforce users with embedded reporting"), ("~30%", "reduction in reporting turnaround")],
    flow=[("Power BI", "Paginated reports", ["pbi"]), ("Embed", "Apex + Visualforce", ["api"]), ("Salesforce", "Reports on the record page", ["salesforce"])],
))
P.append(dict(
    slug="power-bi-dashboard-estate", cat="bi", featured=True,
    title="30+ Production Power BI Dashboards",
    short="Own the BI estate end to end across Commercial, Finance, Marketing and Operations, with a 40% uplift in adoption.",
    role="Senior BI Developer / Owner", client=CLIENT,
    tech=["Power BI", "DAX", "Power Query", "Deployment Pipelines", "RLS / CLS"],
    viz=dict(big="+40%", label="active dashboard adoption across 30+ dashboards", logos=["pbi"]),
    problem="Commercial, Finance, Marketing and Operations needed self-serve reporting that people would actually use and trust. A dashboard nobody opens is just a cost.",
    built="I own 30+ dashboards end to end and design them around the people who use them.",
    points=[("Requirements and stakeholder engagement", "built into the process, not bolted on at the end."),
            ("Semantic model design", "and user-focused layouts."),
            ("Deployment pipelines", "across Dev, Test and Prod, plus workspace governance."),
            ("Row- and column-level security", "so the right people see the right data.")],
    impact=[("30+", "production dashboards owned end to end"), ("40%", "uplift in active dashboard adoption"),
            ("4", "business functions served")],
    flow=[("Requirements", "Stakeholder engagement", ["jira"]), ("Semantic model", "DAX + Power Query", ["pbi"]),
          ("Deploy", "Dev → Test → Prod pipelines", ["git"]), ("Secure & adopt", "RLS/CLS, user-focused design", ["pbi"])],
))
P.append(dict(
    slug="data-quality-framework", cat="bi",
    title="Data Quality, Reconciliation & Governance Framework",
    short="Set up the validation, reconciliation and GDPR-compliant governance practice the analytics team now works under.",
    role="Framework Owner", client=CLIENT,
    tech=["Databricks", "SQL", "PySpark", "Power BI", "Git"],
    viz=dict(big="5", label="source systems reconciled before anything is published", logos=["databricks", "sql", "pbi"]),
    problem="There was no standing data quality discipline. Reports went out, discrepancies were found afterwards, and trust in the numbers varied from team to team.",
    built="I set up the data quality, validation, reconciliation and governance practice from scratch.",
    points=[("Validation frameworks", "that catch issues before publication, not after."),
            ("Cross-source reconciliation", "across all five systems."),
            ("Standard metric definitions,", "audit logging and documented, GDPR-compliant data-handling procedures."),
            ("Row- and column-level security", "across Power BI.")],
    impact=[("5", "systems reconciled"), ("Pre-publish", "checks: issues caught before stakeholders see them"),
            ("Team-wide", "standing practice the analytics team now operates under")],
    flow=[("Validate", "Checks on every load", ["databricks"]), ("Reconcile", "Across five source systems", ["sql"]),
          ("Govern", "Definitions, audit logs, GDPR", ["git"]), ("Publish", "With RLS/CLS in Power BI", ["pbi"])],
))
P.append(dict(
    slug="saas-cost-optimisation", cat="personal",
    title="SaaS Cost Optimisation Report",
    short="Self-defined business case and an end-to-end Power BI report on a SaaS company's software subscription spend.",
    role="Personal project", client="Personal project",
    tech=["Power BI", "DAX", "Power Query"],
    viz=dict(big="End-to-end", label="brief, model, DAX and report, all built from scratch", logos=["pbi"]),
    problem="Software subscriptions quietly add up. I wanted to show how a SaaS company could see, and cut, what it spends on tools.",
    built="I wrote the project brief and business scenario myself, then built the whole solution.",
    points=[("Data loading and transformation", "in Power Query."), ("Data model and DAX measures", "for spend analysis."),
            ("Report pages", "designed around the cost-optimisation questions in the brief.")],
    impact=[("1", "complete Power BI solution, from blank page to finished report")],
    flow=[("Brief", "Self-written business scenario", ["sql"]), ("Power Query", "Load and transform", ["pbi"]),
          ("Model + DAX", "Spend measures", ["pbi"]), ("Report", "Cost-optimisation insight", ["pbi"])],
))
P.append(dict(
    slug="sql-server-warehouse", cat="personal",
    title="SQL Server Data Warehouse (Kimball / Medallion)",
    short="A data warehouse built from scratch with Bronze/Silver/Gold layers and Kimball dimensional modelling.",
    role="Personal project", client="Open-source",
    tech=["SQL Server", "T-SQL", "Kimball modelling", "Medallion Architecture"],
    viz=dict(big="3 layers", label="Bronze → Silver → Gold, modelled the Kimball way", logos=["sqlserver", "sql"]),
    problem="A hands-on, public build of the same architecture I use in production, so anyone can read the code.",
    built="I built a SQL Server data warehouse from scratch.",
    points=[("Medallion layers:", "Bronze, Silver and Gold."), ("Kimball dimensional modelling:", "fact and dimension tables ready for reporting.")],
    impact=[("3", "layers: Bronze, Silver, Gold"), ("Public", "code on GitHub")],
    flow=[("Bronze", "Raw loads", ["L:bronze"]), ("Silver", "Cleansed", ["L:silver"]), ("Gold", "Star schema", ["L:gold"])],
    links=[("View code on GitHub", "https://github.com/adeyemi-dev/sql-data-warehouse-project")],
))
P.append(dict(
    slug="snowflake-etl", cat="personal",
    title="Snowflake Hotel Booking ETL",
    short="End-to-end ETL on Snowflake, from staging and loading through to a query-ready semantic model with validation checks.",
    role="Personal project", client="Open-source",
    tech=["Snowflake", "SQL", "ETL"],
    viz=dict(big="Stage → Model", label="an end-to-end Snowflake pipeline with validation", logos=["snowflake", "sql"]),
    problem="Showing that the same engineering discipline carries over to Snowflake.",
    built="I built an end-to-end ETL pipeline on Snowflake.",
    points=[("Staging and loading", "of hotel booking data."), ("Validation checks", "between stages."),
            ("A query-ready semantic model", "at the end.")],
    impact=[("1", "end-to-end Snowflake pipeline"), ("Public", "code on GitHub")],
    flow=[("Stage", "Raw booking files", ["snowflake"]), ("Load + validate", "Checks between stages", ["sql"]),
          ("Semantic model", "Query-ready tables", ["snowflake"])],
    links=[("View code on GitHub", "https://github.com/adeyemi-dev/snowflake-end-to-end-etl-hotel-booking")],
))
P.append(dict(
    slug="heart-disease-prediction", cat="personal",
    title="Heart Disease Prediction (Logistic Regression)",
    short="End-to-end classification project: feature engineering, model evaluation and interpretation on medical data.",
    role="Personal project", client="Open-source",
    tech=["Python", "scikit-learn", "pandas"],
    viz=dict(big="ML", label="logistic regression on medical-domain data", logos=["python", "sklearn", "pandas"]),
    problem="Applying classical machine learning to a medical dataset, where interpretability matters as much as accuracy.",
    built="I built an end-to-end classification project in Python.",
    points=[("Feature engineering", "with pandas."), ("Logistic regression model", "with scikit-learn, plus model evaluation."),
            ("Interpretation", "of results in a medical context.")],
    impact=[("1", "end-to-end ML project"), ("Public", "notebook on GitHub")],
    flow=[("Data", "Medical dataset", ["pandas"]), ("Features", "Engineering", ["python"]),
          ("Model", "Logistic regression", ["sklearn"]), ("Evaluate", "Metrics and interpretation", ["python"])],
    links=[("View code on GitHub", "https://github.com/adeyemi-dev/Heard-Disease-Prediction-Using-Logistic-Regression")],
))
P.append(dict(
    slug="eterrans-sales-reporting", cat="early",
    title="Sales Performance & Customer Engagement Reporting",
    short="Dashboards that helped senior staff spot trends, built on 500,000+ records cleaned and reconciled from multiple systems.",
    role="Data Analyst", client="Eterrans · 2021 – 2022",
    tech=["Power BI", "Tableau", "SQL"],
    viz=dict(big="500K+", label="records cleaned and reconciled from multiple systems", logos=["pbi", "tableau", "sql"]),
    problem="Senior staff needed a clear view of sales performance and customer engagement, but the data was spread across several systems and didn't agree.",
    built="I built sales performance and customer engagement dashboards on a clean, reconciled base.",
    points=[("Cleaned and reconciled", "500,000+ records from multiple source systems."),
            ("Dashboards in Power BI and Tableau", "that helped senior staff spot trends."),
            ("Worked with cross-functional teams", "to agree shared metrics and consistent reporting.")],
    impact=[("500K+", "records cleaned and reconciled"), ("Shared", "metrics agreed across teams")],
    flow=[("Sources", "Multiple systems", ["sql"]), ("Clean + reconcile", "500K+ records", ["sql"]),
          ("Dashboards", "Power BI and Tableau", ["pbi", "tableau"])],
))

STATS = [  # (number, suffix, label, animate)
    ("4", "+", "years of production data experience", True),
    ("30", "+", "Power BI dashboards in production", True),
    ("500", "K+", "records in the current lakehouse", True),
    ("60", "%", "less manual reporting effort", True),
    ("40", "%", "uplift in dashboard adoption", True),
    ("13983", "", "contracts scored in production reverse-ETL", True),
    ("99.5", "%", "fewer Salesforce API calls (14,000 → 70)", False),
    ("25", "+", "stakeholders across 5 business functions", True),
]

EXPERIENCE = [
    dict(when="Jan 2024 – Present", now=True, title="Senior BI Developer / Data Engineer", org="Datagene · London, UK",
         points=["Own end-to-end data engineering and BI delivery across multiple engagements, from requirements and lakehouse design to pipelines, dashboards and user adoption.",
                 "Designed and built a Databricks lakehouse (Bronze/Silver/Gold) that unifies five source systems and 500K+ records.",
                 "Led the SQL Server → Databricks migration, reconciling every table source-to-target, with zero reporting-layer incidents after go-live.",
                 "Built reverse-ETL into Salesforce that cut API calls per run from ~14,000 to ~70 across 13,983 contracts.",
                 "As sole engineer, automated 1,000+ Sales Orders from Salesforce through NetSuite to YayPay, with no production failures since release.",
                 "Own 30+ production Power BI dashboards with a 40% uplift in active adoption, plus paginated reports embedded in Salesforce for 50+ users.",
                 "Started and shipped a reporting automation platform that cut manual reporting effort by 60%.",
                 "Lead data quality and GDPR-compliant governance, mentor junior analysts and plan sprints in JIRA."]),
    dict(when="Jan 2023 – Dec 2023", title="BI Developer", org="Datagene · London, UK",
         points=["Designed and built the first version of the data and reporting platform that the senior role now extends.",
                 "Built the leading-indicator revenue report Sales leadership runs the quarter from.",
                 "Delivered core Power BI dashboards across Commercial, Finance and Operations, with the SQL, star schemas and DAX behind them.",
                 "Helped define reporting standards and quality checks, and trained colleagues on Power BI."]),
    dict(when="Jan 2021 – Dec 2022", title="Data Analyst", org="Eterrans",
         points=["Built sales performance and customer engagement dashboards in Power BI and Tableau that helped senior staff spot trends.",
                 "Cleaned and reconciled 500,000+ records from multiple source systems.",
                 "Worked with cross-functional teams to agree shared metrics and consistent reporting definitions."]),
    dict(when="Jul 2021 – Dec 2021", title="Software Engineer Intern", org="All-Tech Systems & Co · Lagos",
         points=["Production web development with React, JavaScript, HTML and CSS; consumed and built REST APIs and contributed to a Python backend."]),
    dict(when="Sept 2017 – 2021", title="BSc Computer Science", org="University of Lagos",
         points=["Modules included Database Systems, Data Structures and Algorithms, Data Analysis, Artificial Intelligence and Statistical Methods."]),
]

CERTS = [
    ("databricks", "Databricks Certified Data Engineer Professional", "Databricks", "2025", "#FFE1D6"),
    ("pbi", "Microsoft Certified: Power BI Data Analyst Associate (PL-300)", "Microsoft", "2026", "#FFF1C2"),
    ("udemy", "Agile & Scrum Project Management", "Udemy", "2024", "#EDE2FF"),
]

STACK = [
    ("Data Engineering", ["Databricks", "Delta Lake", "PySpark", "Spark SQL", "Unity Catalog", "Databricks Workflows", "Azure Data Factory", "Medallion Architecture", "Kimball modelling", "Snowflake", "SQL Server"]),
    ("Business Intelligence", ["Power BI", "DAX", "Power Query", "Semantic models", "Paginated reports", "Deployment Pipelines", "RLS / CLS", "Tableau"]),
    ("Programming", ["SQL", "Spark SQL", "T-SQL", "Snowflake SQL", "Python", "pandas", "NumPy", "scikit-learn", "PySpark"]),
    ("Integration", ["REST APIs", "Salesforce Composite API", "OAuth 2.0", "Reverse ETL", "Power Automate"]),
    ("Delivery", ["Git", "GitHub", "JIRA", "Agile / Scrum", "CI/CD patterns"]),
    ("Also working with", ["Microsoft Fabric (OneLake, Direct Lake)", "Apache Airflow", "dbt", "GCP / BigQuery patterns", "Looker Studio"]),
]

POSTS = [
    ("Reconciling a SQL Server → Databricks migration: my checklist", "Row counts are not enough. The column-level, null-distribution and referential checks I run before signing off a migrated table.", "Databricks · Data quality"),
    ("From 14,000 API calls to 70: batching reverse-ETL into Salesforce", "How batching and change detection made a Databricks → Salesforce sync fit comfortably inside API limits.", "Reverse ETL · Salesforce"),
    ("Designing Power BI semantic models people actually adopt", "What I changed to get a 40% uplift in active dashboard adoption, and why the model matters more than the visuals.", "Power BI · DAX"),
    ("SCD Type 2 in Delta Lake, explained simply", "Keeping history on contracts and accounts in the Silver layer, with code you can copy.", "Delta Lake · Modelling"),
]

TESTIMONIALS = [  # only shown when SHOW_TESTIMONIALS = True. Use real quotes, with permission.
    ("Quote goes here.", "Name", "Role, Company"),
]

# =====================================================================
# TEMPLATE HELPERS
# =====================================================================
def lt(key, r, px=20):
    f = LOGO.get(key)
    if not f: return ""
    return f'<span class="lt"><img src="{r}img/logos/{f}" alt="" width="{px}" height="{px}" loading="lazy"></span>'

def chips(items, r, cls="chips"):
    out = []
    for t in items:
        k = TECH_LOGO.get(t)
        if k: out.append(f'<li class="has-lg"><img src="{r}img/logos/{LOGO[k]}" alt="" width="18" height="18" loading="lazy">{E(t)}</li>')
        else: out.append(f"<li>{E(t)}</li>")
    return f'<ul class="{cls}">' + "".join(out) + "</ul>"

SPARK_H = [38, 52, 44, 66, 58, 80, 100]
def viz(p, r):
    v = p["viz"]
    logos = "".join(lt(k, r) for k in v["logos"])
    spark = "".join(f'<i style="height:{h}%"></i>' for h in SPARK_H)
    return (f'<div class="viz {p["cat"]}"><div class="viz-top"><div class="viz-logos">{logos}</div>'
            f'<span class="viz-tag">{E(CATS[p["cat"]])}</span></div>'
            f'<div class="viz-metric"><b>{E(v["big"])}</b><span>{E(v["label"])}</span></div>'
            f'<div class="viz-spark" aria-hidden="true">{spark}</div></div>')

def card(p, r):
    return (f'<a class="pcard" href="{r}projects/{p["slug"]}.html" data-cat="{p["cat"]}">{viz(p, r)}'
            f'<div class="pbody"><span class="cat">{E(p["role"])}</span><h3>{E(p["title"])}</h3>'
            f'<p>{E(p["short"])}</p>{chips(p["tech"][:4], r)}<span class="more">Read case study <span aria-hidden="true">→</span></span></div></a>')

ICON = {
    "mail": '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "li": '<svg class="f" viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5ZM3 9.5h4V21H3V9.5Zm6.5 0h3.8v1.6h.06c.53-1 1.83-2.06 3.77-2.06 4.03 0 4.77 2.65 4.77 6.1V21h-4v-5.2c0-1.24-.02-2.84-1.73-2.84-1.73 0-2 1.35-2 2.75V21h-4V9.5Z"/></svg>',
    "gh": '<svg class="f" viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.52 2.34 1.08 2.91.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.3 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.840-2.34 4.68-4.57 4.93.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2Z"/></svg>',
    "dl": '<svg viewBox="0 0 24 24"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>',
    "db": '<svg viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/></svg>',
    "chart": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="3"/><path d="M8 16v-4M12 16V9M16 16v-6"/></svg>',
    "shield": '<svg viewBox="0 0 24 24"><path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/></svg>',
}
GH_INLINE = ICON["gh"].replace('class="f"', 'width="18" height="18" fill="currentColor"')
DL_INLINE = ICON["dl"].replace("<svg", '<svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8"')

def head(title, desc, r, path, extra=""):
    canon = SITE + "/" + path
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Afeez Laguda">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#111312">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%23111312'/%3E%3Cpath d='M10 22V14M16 22V9M22 22v-5' stroke='%23FF5A1F' stroke-width='3' stroke-linecap='round'/%3E%3C/svg%3E">
<script>(function(){{var t=localStorage.getItem('af-theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.dataset.theme=t}})()</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400..800;1,600..800&family=Inter:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}css/site.css">
<!-- Analytics: paste your Plausible or Google Analytics snippet here, e.g.
<script defer data-domain="afeezlaguda.netlify.app" src="https://plausible.io/js/script.js"></script> -->
{extra}
</head>'''

NAV = [("index.html", "Home"), ("projects.html", "Projects"), ("about.html", "About"), ("blog.html", "Blog"), ("contact.html", "Contact")]

def top(r, active, loader=False):
    on = lambda h: ' class="on" aria-current="page"' if h == active else ""
    links = "".join(f'<li><a href="{r}{h}"{on(h)}>{t}</a></li>' for h, t in NAV)
    mlinks = "".join(f'<a href="{r}{h}"{on(h)}>{t}</a>' for h, t in NAV)
    cvbtn = f'<a class="ibtn hide-m" href="{r}{CV_FILE}" download aria-label="Download CV" title="Download CV">{ICON["dl"]}</a>' if HAS_CV else ""
    mcta = f'<a class="pill ghost" href="{r}{CV_FILE}" download>Download CV</a>' if HAS_CV else f'<a class="pill acc" href="{r}contact.html">Hire me →</a>'
    contact_line = f'{ME["email"]} · {ME["location"]}' if ME["email"] else ME["location"]
    pre = ('<div class="pre" id="pre" aria-hidden="true"><div class="pre-in"><div class="pre-bars"><i></i><i></i><i></i><i></i></div>'
           '<div class="pre-n"><span id="preN">0</span>%</div><div class="pre-t">Refreshing the dashboard…</div></div></div>') if loader else ""
    return f'''<body{' class="loading"' if loader else ''}>
<a class="skip" href="#main">Skip to content</a>
{pre}
<div class="bar" id="bar"><i class="dot"></i><span>Open to opportunities<span class="long"> · Data Engineering &amp; BI · London, UK</span></span><a href="{r}contact.html">Let's talk →</a><button type="button" id="barX" aria-label="Dismiss">×</button></div>
<header class="nav"><div class="nav-in">
  <a href="{r}index.html" class="logo" aria-label="Afeez Laguda, home"><span class="mk"><svg viewBox="0 0 20 20"><path d="M5 15V10M10 15V5M15 15v-3" stroke="#FF5A1F" stroke-width="2.6" stroke-linecap="round"/></svg></span><span>Afeez Laguda<em>.</em></span></a>
  <nav aria-label="Main"><ul>{links}</ul></nav>
  <div class="right">
    <button class="ibtn theme" type="button" aria-label="Switch colour theme"><svg class="moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/></svg><svg class="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
    {cvbtn}
    <a href="{r}contact.html" class="pill dark sm hide-m">Hire me <span class="arr">→</span></a>
    <button class="ibtn burger" id="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span></button>
  </div>
</div></header>
<nav class="menu" id="menu" aria-label="Mobile">{mlinks}
  {mcta}
  <small>{contact_line}</small></nav>
<main id="main">'''

def footer(r):
    proj = "".join(f'<li><a href="{r}projects/{p["slug"]}.html">{E(p["title"])}</a></li>' for p in P if p.get("featured"))
    cv = f'<li><a href="{r}{CV_FILE}" download>Download CV</a></li>' if HAS_CV else ""
    mail = f'<li><a href="mailto:{ME["email"]}">Email</a></li>' if ME["email"] else f'<li><a href="{r}contact.html">Contact form</a></li>'
    site_links = "".join(f'<li><a href="{r}{h}">{t}</a></li>' for h, t in NAV)
    return f'''</main>
<footer class="footer"><div class="in">
  <div class="f-grid">
    <div><p class="lead">Need numbers your leaders can <em>trust?</em></p><p class="avail"><i class="dot"></i>Open to Data Engineering &amp; BI opportunities</p></div>
    <div><h4>Site</h4><ul>{site_links}{cv}</ul></div>
    <div><h4>Featured work</h4><ul>{proj}</ul></div>
    <div><h4>Connect</h4><ul>{mail}<li><a href="{ME["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="{ME["github"]}" target="_blank" rel="noopener">GitHub</a></li><li><a href="{ME["instagram"]}" target="_blank" rel="noopener">Instagram · @dataexplainedsimply</a></li></ul></div>
  </div>
  <div class="foot"><span>© <span data-year>{date.today().year}</span> Afeez Laguda · Data Engineer &amp; Senior BI Developer · London, UK</span><span>Designed and built by hand.</span></div>
  <div class="big-name" aria-hidden="true">Afeez Laguda</div>
</div></footer>
<button class="totop" id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="{r}js/site.js"></script>
</body>
</html>
'''

def sec_head(eyebrow, title_html, lede=None):
    l = f'<p class="lede rv">{lede}</p>' if lede else ""
    return f'<div class="sec-head{"" if lede else " solo"}"><div><p class="eyebrow">{eyebrow}</p><h2 class="h2 rv">{title_html}</h2></div>{l}</div>'

def stats_html():
    out = []
    for n, suf, label, anim in STATS:
        shown = f"{int(n):,}" if n.isdigit() else n
        num = f'<span data-count="{n}">{shown}</span>' if anim else shown
        out.append(f'<li><b>{num}<em>{suf}</em></b><span>{E(label)}</span></li>')
    return '<ul class="stats">' + "".join(out) + "</ul>"

def timeline():
    out = []
    for x in EXPERIENCE:
        now = '<span class="now">NOW</span>' if x.get("now") else ""
        sub = f' · {E(x["sub"])}' if x.get("sub") else ""
        pts = "<ul>" + "".join(f"<li>{E(t)}</li>" for t in x["points"]) + "</ul>"
        out.append(f'<li class="rv"><div class="when">{E(x["when"])}<br>{now}</div><div><h3>{E(x["title"])}</h3><p class="org">{E(x["org"])}{sub}</p>{pts}</div></li>')
    return '<ol class="tl">' + "".join(out) + "</ol>"

def certs_html(r):
    return '<div class="cert-grid stagger">' + "".join(
        f'<article class="cert" style="--c:{c}"><div class="ctop">{lt(k, r, 36)}<span class="yr">{y}</span></div><div><h3>{E(t)}</h3><p>Issued by {E(by)}</p></div></article>'
        for k, t, by, y, c in CERTS) + "</div>"

def cta_band(r):
    second = (f'<a class="pill o" href="{r}{CV_FILE}" download>Download my CV</a>' if HAS_CV
              else f'<a class="pill o" href="{ME["linkedin"]}" target="_blank" rel="noopener">View my LinkedIn ↗</a>')
    return f'''<section class="cta-band"><div class="in">
  <div><h2>Hiring for data engineering or BI?</h2><p>I bring the lakehouse, the dashboards and the discipline to make the numbers trusted. Let's talk about your team.</p></div>
  <div class="acts"><a class="pill w" href="{r}contact.html">Get in touch <span class="arr">→</span></a>{second}</div>
</div></section>'''

def person_ld():
    d = {"@context": "https://schema.org", "@type": "Person", "name": ME["name"], "jobTitle": ME["title"],
         "url": SITE + "/", "image": SITE + "/img/og.png",
         "address": {"@type": "PostalAddress", "addressLocality": "London", "addressCountry": "GB"},
         "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Lagos"},
         "worksFor": {"@type": "Organization", "name": "Datagene"},
         "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": c[1]} for c in CERTS],
         "knowsAbout": ["Databricks", "Delta Lake", "PySpark", "Power BI", "DAX", "Data Engineering", "Business Intelligence", "Lakehouse architecture", "Reverse ETL", "SQL", "Python"],
         "sameAs": [ME["linkedin"], ME["github"], ME["instagram"]]}
    if ME["email"]: d["email"] = "mailto:" + ME["email"]
    return '<script type="application/ld+json">' + json.dumps(d) + "</script>"

# ---------- lakehouse diagram (home) ----------
SRCS = [("salesforce", "Salesforce", "Accounts &amp; contracts", "#00A1E0", 46),
        ("hubspot", "HubSpot", "Marketing &amp; leads", "#FF7A59", 31),
        ("netsuite", "NetSuite", "Finance &amp; ERP", "#E0533F", 18),
        ("yaypay", "YayPay", "Invoices &amp; AR", "#2BB673", 12),
        ("pendo", "Pendo", "Product usage events", "#FF4876", 88)]

def live_panel(r):
    src = "".join(
        f'<button type="button" class="src" data-i="{i}" style="--c:{c}">{lt(k, r, 22)}<span class="src-t"><b>{n}</b><small>{d}</small></span><em data-rate="{rate}">0</em></button>'
        for i, (k, n, d, c, rate) in enumerate(SRCS))
    plates = "".join(
        f'<g class="pl pl{j}" transform="translate(0,{y})"><path class="pl-top" d="M10 40 L90 10 L170 40 L90 70Z" style="fill:{c}"/>'
        f'<path d="M10 40 v12 L90 82 v-12Z" style="fill:{c};filter:brightness(.78)"/><path d="M170 40 v12 L90 82 v-12Z" style="fill:{c};filter:brightness(.62)"/>'
        f'<text x="182" y="50">{t}</text></g>'
        for j, (y, c, t) in enumerate([(0, "#F5C84C", "Gold"), (44, "#D5D7D2", "Silver"), (88, "#E3B488", "Bronze")]))
    bars = "".join(f'<i style="height:{h}%"></i>' for h in [40, 62, 48, 75, 58, 90, 70])
    return f'''<div class="lp" id="lp" role="img" aria-label="Live view of the lakehouse I run: five source systems (Salesforce, HubSpot, NetSuite, YayPay, Pendo) flow into a Databricks lakehouse with Bronze, Silver and Gold layers, which feeds 30+ Power BI dashboards and a reverse-ETL back into Salesforce.">
  <canvas class="lp-cv" aria-hidden="true"></canvas>
  <div class="lp-top"><span class="lights"><i></i><i></i><i></i></span><b>lakehouse · production</b><span class="lp-live"><i></i>Live</span><span class="lp-clock" id="lpClock">London</span></div>
  <div class="lp-grid">
    <div class="lp-col lp-src"><p class="lp-h">5 source systems <span>hover or tap one</span></p>{src}</div>
    <div class="lp-col lp-core"><p class="lp-h">Databricks lakehouse</p>
      <div class="core" id="lpCore"><img class="core-logo" src="{r}img/logos/databricks-icon.svg" alt="" width="30" height="30"><svg viewBox="0 0 240 160" aria-hidden="true">{plates}</svg><span class="core-uc">Unity Catalog · governed</span></div>
      <div class="lp-log" id="lpLog" aria-hidden="true"></div>
    </div>
    <div class="lp-col lp-out"><p class="lp-h">Delivered to</p>
      <div class="out o-pbi" data-o="0">
        <div class="out-h">{lt("pbi", r, 20)}<span><b>Power BI</b><small>30+ dashboards</small></span><span class="up">▲ 40% adoption</span></div>
        <svg class="lp-chart" viewBox="0 0 300 90" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="lpG" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#FF5A1F" stop-opacity=".45"/><stop offset="1" stop-color="#FF5A1F" stop-opacity="0"/></linearGradient></defs><path id="lpArea" fill="url(#lpG)"/><path id="lpLine" fill="none" stroke="#FF7A45" stroke-width="2.2" stroke-linejoin="round"/></svg>
        <div class="mbars">{bars}</div>
      </div>
      <div class="out o-sf" data-o="1">
        <div class="out-h">{lt("salesforce", r, 20)}<span><b>Reverse-ETL → Salesforce</b><small>Contract health scores</small></span></div>
        <div class="api"><s>14,000</s><span>→</span><em>70</em><small>API calls per run</small></div>
        <div class="sync"><i id="lpSyncBar"></i></div><small class="sync-t"><span id="lpSync">0</span> / 13,983 contracts synced</small>
      </div>
    </div>
  </div>
  <div class="lp-foot">
    <div><b id="lpRec">512,384</b><span>records processed</span></div>
    <div><b>10/10</b><span>pipelines healthy</span></div>
    <div><b>0</b><span>incidents since migration</span></div>
    <div><b class="acc">−60%</b><span>manual reporting</span></div>
  </div>
</div>'''

DEMO_ROWS = [  # (src, [(raw, clean), ...]) ; clean None = unchanged
    ("salesforce", [("ACME LTD ", "Acme Ltd"), ("null", "EMEA"), ("12,400", "12,400.00"), ("03/02/2024", "2024-02-03")], False),
    ("netsuite", [("Acme Ltd", None), ("EMEA", None), ("12400.00", "12,400.00"), ("2024-02-03", None)], True),
    ("hubspot", [("northwind plc", "Northwind plc"), ("emea", "EMEA"), ("£8.9k", "8,900.00"), ("4 Feb 24", "2024-02-04")], False),
    ("salesforce", [("Globex Corp", None), ("NA", "NAM"), ("21,000", "21,000.00"), ("2024-02-05", None)], False),
    ("yaypay", [("Initech", None), ("—", "NAM"), ("5,250", "5,250.00"), ("2024/02/06", "2024-02-06")], False),
]
DEMO_STEPS = [
    ("Ingest", "Bronze", "Raw data lands exactly as it arrived from Salesforce, NetSuite, HubSpot and YayPay, with lineage. Messy, duplicated, inconsistent."),
    ("Clean &amp; validate", "Silver", "De-duplicate, standardise formats, resolve missing values and keep SCD Type 2 history. Every load is validated."),
    ("Model", "Gold", "Kimball star schemas with metric definitions the business has signed off, so “revenue” means one thing."),
    ("Deliver", "Power BI + Salesforce", "Semantic models feed the dashboards leaders use, and reverse-ETL writes health scores back into Salesforce."),
]

def demo_html(r):
    steps = "".join(
        f'<button type="button" role="tab" class="dstep" data-s="{i}" aria-selected="{"true" if i == 0 else "false"}" aria-controls="dwin">'
        f'<span class="ds-n">0{i + 1}</span><span class="ds-t"><b>{t}</b><small>{layer}</small></span><span class="ds-p">{d}</span><i class="ds-bar"></i></button>'
        for i, (t, layer, d) in enumerate(DEMO_STEPS))
    rows = []
    n = 0
    for src, cells, dup in DEMO_ROWS:
        tds = []
        for raw, clean in cells:
            if clean is None:
                tds.append(f"<td>{E(raw)}</td>")
            else:
                n += 1
                tds.append(f'<td><span class="raw bad">{E(raw.rstrip()) + "&#9251;" if raw.endswith(" ") else E(raw)}</span><span class="cln" style="--d:{n * 0.07:.2f}s">{E(clean)}</span></td>')
        tag = '<span class="duptag">duplicate</span>' if dup else ""
        rows.append(f'<tr class="{"dup" if dup else ""}"><td class="s">{lt(src, r, 16)}</td>{"".join(tds)}<td class="t">{tag}</td></tr>')
    star = '''<svg class="star" viewBox="0 0 620 300" aria-label="Star schema: fact_contracts joined to dim_customer, dim_date, dim_region and dim_product">
      <path class="sl" d="M310 150 L115 46"/><path class="sl" d="M310 150 L505 46"/><path class="sl" d="M310 150 L115 254"/><path class="sl" d="M310 150 L505 254"/>
      <g class="tb fact"><rect x="185" y="94" width="250" height="112" rx="14"/><text class="tn" x="203" y="122">fact_contracts</text>
        <text x="203" y="146">contract_key · customer_key</text><text x="203" y="166">date_key · region_key</text><text x="203" y="186">amount · health_score</text></g>
      <g class="tb"><rect x="10" y="12" width="200" height="64" rx="12"/><text class="tn" x="28" y="39">dim_customer</text><text x="28" y="60">SCD2 · 4,210 rows</text></g>
      <g class="tb"><rect x="410" y="12" width="200" height="64" rx="12"/><text class="tn" x="428" y="39">dim_date</text><text x="428" y="60">fiscal calendar</text></g>
      <g class="tb"><rect x="10" y="224" width="200" height="64" rx="12"/><text class="tn" x="28" y="251">dim_region</text><text x="28" y="272">EMEA · NAM · APAC</text></g>
      <g class="tb"><rect x="410" y="224" width="200" height="64" rx="12"/><text class="tn" x="428" y="251">dim_product</text><text x="428" y="272">signed-off definitions</text></g>
    </svg>'''
    dash = f'''<div class="mdash">
      <div class="md-h">{lt("pbi", r, 18)}<b>Contract Health</b><small>Refreshed just now</small></div>
      <div class="md-k"><div><span>Contracts scored</span><b>13,983</b></div><div><span>Avg health score</span><b>78<small>/100</small></b></div><div><span>At risk</span><b class="acc">412</b></div></div>
      <div class="md-c"><span>Revenue by region</span>
        <div class="hb"><em>EMEA</em><i style="--w:86%"></i><b>£4.2m</b></div>
        <div class="hb"><em>NAM</em><i style="--w:64%"></i><b>£3.1m</b></div>
        <div class="hb"><em>APAC</em><i style="--w:31%"></i><b>£1.5m</b></div></div>
      <div class="md-sf">{lt("salesforce", r, 18)}Health scores written back to Salesforce · <b>70</b> API calls<span class="ok">✓ synced</span></div>
    </div>'''
    return f'''<div class="demo rv" id="demo" data-stage="0">
  <div class="demo-steps" role="tablist" aria-label="Pipeline stages">{steps}</div>
  <div class="demo-win" id="dwin" role="tabpanel" aria-live="polite">
    <div class="dw-top"><span class="lights"><i></i><i></i><i></i></span><code class="dw-name"><span data-v="0">bronze.contracts_raw</span><span data-v="1">silver.contracts</span><span data-v="2">gold · star schema</span><span data-v="3">Power BI · Contract Health</span></code></div>
    <div class="dw-body">
      <div class="pane p-table">
        <div class="tbl"><table><thead><tr><th>src</th><th>customer</th><th>region</th><th>amount</th><th>signed</th><th></th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
        <div class="fixes f-bad"><span>⚠ 1 duplicate</span><span>⚠ 4 inconsistent formats</span><span>⚠ 2 missing regions</span><span>⚠ 3 date formats</span></div>
        <div class="fixes f-ok"><span>✓ 1 duplicate removed</span><span>✓ 13 values standardised</span><span>✓ regions resolved</span><span>✓ SCD2 history kept</span></div>
      </div>
      <div class="pane p-star">{star}<p class="cap">One version of every metric, joined the same way in every report.</p></div>
      <div class="pane p-dash">{dash}</div>
    </div>
  </div>
</div>'''

# =====================================================================
# PAGES
# =====================================================================
def page_home():
    r = ""
    feat = [p for p in P if p.get("featured")]
    track = "".join(card(p, r) for p in feat)
    allcard = f'<a class="allcard" href="projects.html"><span class="big">{len(P)}</span><b>See all {len(P)} projects &amp; case studies</b><span>Browse by category <span aria-hidden="true">→</span></span></a>'
    marq_items = [("pbi", "Power BI"), ("databricks", "Databricks"), ("spark", "PySpark"), ("azure", "Azure Data Factory"), ("python", "Python"),
                  ("sql", "SQL"), ("salesforce", "Salesforce"), ("snowflake", "Snowflake"), ("sqlserver", "SQL Server"), ("netsuite", "NetSuite"),
                  ("hubspot", "HubSpot"), ("pa", "Power Automate"), ("tableau", "Tableau"), ("git", "Git")]
    mq = "".join(f'<span>{lt(k, r)}{t}</span>' for k, t in marq_items)
    mq2 = "".join(f'<span aria-hidden="true">{lt(k, r)}{t}</span>' for k, t in marq_items)
    svcs = [
        ("db", "Data Engineering", "Lakehouse platforms on Databricks that the whole business can build on.",
         ["Medallion (Bronze/Silver/Gold) design", "PySpark &amp; Spark SQL pipelines", "Reverse-ETL into CRMs and ERPs", "Unity Catalog governance"], ["databricks", "spark", "azure"]),
        ("chart", "Business Intelligence", "Power BI that leaders actually open, built on semantic models they can trust.",
         ["Semantic modelling &amp; DAX", "Dev/Test/Prod deployment pipelines", "RLS / CLS security", "Design for adoption"], ["pbi", "tableau", "salesforce"]),
        ("shield", "Data Governance &amp; Quality", "Catching problems before stakeholders do, not after.",
         ["Validation frameworks", "Cross-source reconciliation", "Standard metric definitions", "GDPR-compliant handling"], ["sql", "databricks", "git"]),
    ]
    svc_html = "".join(
        f'<article class="svc"><div class="top-row"><span class="ico">{ICON[i]}</span><span class="n">0{n + 1}</span></div><h3>{t}</h3><p>{d}</p>'
        f'<ul class="ticks">{"".join(f"<li>{x}</li>" for x in ticks)}</ul><div class="tools">{"".join(lt(k, r, 22) for k in tools)}</div></article>'
        for n, (i, t, d, ticks, tools) in enumerate(svcs))
    why = [
        ("Numbers people trust", "I reconcile before I publish. Every migrated table, every source and every metric definition gets checked and signed off.", "<span>0</span> reporting incidents after a full SQL Server → Databricks migration"),
        ("Built to be used", "Dashboards are designed with the people who use them, with stakeholder engagement built in from the start.", "<span>+40%</span> active dashboard adoption across 30+ dashboards"),
        ("Automation by default", "If a task is repeated, I automate it. If an API is expensive, I engineer around the limits.", "<span>−60%</span> manual reporting · <span>14,000 → 70</span> API calls"),
    ]
    why_html = "".join(f'<li><h3>{t}</h3><p>{d}</p><p class="proof">{pr}</p></li>' for t, d, pr in why)
    quotes = ""
    if SHOW_TESTIMONIALS:
        quotes = f'<section class="sec"><div class="in">{sec_head("Kind words", "What colleagues <em>say.</em>")}<div class="quotes stagger">' + "".join(
            f'<figure class="quote"><blockquote>“{E(q)}”</blockquote><figcaption><b>{E(n)}</b> · {E(ro)}</figcaption></figure>' for q, n, ro in TESTIMONIALS) + "</div></div></section>"
    badges = "".join(f'<div class="badge">{lt(k, r, 22)}<div>{E(t)}<small>{E(s)}</small></div><span class="tick">✓</span></div>' for k, t, s in [
        ("databricks", "Databricks Certified Data Engineer Professional", "Databricks"),
        ("pbi", "Power BI Data Analyst Associate (PL-300)", "Microsoft Certified"),
    ])
    cv_link = f'<a href="{CV_FILE}" class="tlink" download>Download CV {DL_INLINE}</a>' if HAS_CV else ""
    desc = "Afeez Laguda, Data Engineer and Senior BI Developer in London. Databricks lakehouses, 30+ production Power BI dashboards, and automation that cut manual reporting by 60%."
    return head("Afeez Laguda | Data Engineer & Senior BI Developer, London", desc, r, "", person_ld()) + top(r, "index.html", loader=True) + f'''
<section class="hero" id="top"><div class="in">
  <div class="hero-grid">
    <div class="hero-copy">
      <div class="hello"><span class="av">AL</span>Hi, I'm Afeez Laguda: Data Analyst · Data Engineer · Senior BI Developer</div>
      <h1 aria-label="Data your leaders can actually trust.">
        <span class="l"><span>Data your leaders</span></span>
        <span class="l"><span>can actually</span></span>
        <span class="l"><span><em>trust.<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4 14 C 80 4, 200 2, 296 10"/></svg></em></span></span>
      </h1>
    </div>
    <div class="hero-side">
      <p class="lede">4+ years turning complex business data into trusted, actionable insight. I design Databricks lakehouses, build the Power BI dashboards leaders run the business on, and automate away the manual work: 60% less of it, so far.</p>
      <div class="cta-row"><a href="projects.html" class="pill dark">View projects <span class="arr">→</span></a><a href="contact.html" class="pill ghost">Get in touch</a>{cv_link}</div>
      <div class="badges">{badges}</div>
    </div>
  </div>
  {live_panel(r)}
  {stats_html()}
</div></section>

<div class="marq" aria-label="Tools I use in production"><p>Tools I use in production every day</p><div class="marq-t">{mq}{mq2}</div></div>

<section class="sec" id="services"><div class="in">
  {sec_head("What I do", "From raw source data<br>to the <em>boardroom.</em>", "Three things I do well, end to end, and the outcomes to prove it.")}
  <div class="svc-grid stagger">{svc_html}</div>
</div></section>

<section class="work" id="work"><div class="work-in">
  <div class="sec-head"><div><p class="eyebrow">Featured work</p><h2 class="h2">Problems solved,<br>with the <em>numbers.</em></h2></div>
  <div class="work-count"><span><span id="wc">01</span> / {len(feat):02d}</span><a class="tlink" style="color:#fff" href="projects.html">All {len(P)} projects <span class="arr">→</span></a></div></div>
  <div class="track" id="track">{track}{allcard}</div>
  <div class="work-bar" aria-hidden="true"><i id="wbar"></i></div>
</div></section>

<section class="sec" id="architecture"><div class="in">
  {sec_head("How I work with data", "From messy to <em>trusted,</em><br>in four steps.", "Real data is messy. Click through each stage to see what happens to five raw contract records on their way to a board-level dashboard.")}
  {demo_html(r)}
</div></section>

<section class="sec band-w" id="why"><div class="in">
  {sec_head("Why hire me", "How I work, and the <em>proof.</em>", "Three principles that show up in every project, each backed by a number from production.")}
  <ul class="why stagger">{why_html}</ul>
</div></section>

<section class="state" aria-label="Statement"><p id="stmt">Good data should feel boring: it arrives on time, it adds up, and people <span class="hl">trust</span> it enough to act.</p></section>

<section class="sec" id="experience" style="padding-top:0"><div class="in">
  {sec_head("Experience", "Where I've done <em>the work.</em>", "From analyst to architect, with each role building on the last.")}
  {timeline()}
  <p style="margin-top:28px"><a class="tlink" href="about.html">More about me <span class="arr">→</span></a></p>
</div></section>

<section class="sec" id="certifications" style="padding-top:0"><div class="in">
  {sec_head("Credentials", "Certified &amp; <em>verified.</em>")}
  {certs_html(r)}
</div></section>
{quotes}
{cta_band(r)}
''' + footer(r)

def page_projects():
    r = ""
    counts = {c: sum(1 for p in P if p["cat"] == c) for c in CATS}
    btns = f'<button type="button" data-f="all" aria-pressed="true">All <span>{len(P)}</span></button>' + "".join(
        f'<button type="button" data-f="{c}" aria-pressed="false">{E(n)} <span>{counts[c]}</span></button>' for c, n in CATS.items())
    grid = "".join(card(p, r) for p in P)
    return head("Projects & Case Studies | Afeez Laguda", f"{len(P)} data engineering and Power BI projects with measurable outcomes: Databricks lakehouse, reverse-ETL, migrations, dashboards and more.", r, "projects.html") + top(r, "projects.html") + f'''
<section class="phero"><div class="in">
  <p class="eyebrow">Projects &amp; case studies</p>
  <h1 class="h1"><span class="l"><span>Work that moved</span></span><span class="l"><span>the <em>numbers.</em></span></span></h1>
  <p class="lede">Every project starts with a real business problem and ends with a measurable outcome. Filter by category, then open any card for the full case study.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="in">
  <div class="filters" role="group" aria-label="Filter projects by category">{btns}</div>
  <div class="pgrid">{grid}</div>
</div></section>
{cta_band(r)}
''' + footer(r)

def flow_html(stages, r):
    out = []
    layer = {"L:bronze": "#E9C7A3", "L:silver": "#DCDDD9", "L:gold": "#F5C84C"}
    for i, (t, s, logos) in enumerate(stages):
        ic = "".join(f'<span class="lyr" style="background:{layer[k]}"></span>' if k in layer else lt(k, r) for k in logos)
        hl = " hl" if i == len(stages) - 1 else ""
        out.append(f'<div class="fnode{hl}"><div class="fl">{ic}</div><b>{E(t)}</b><small>{E(s)}</small></div>')
        if i < len(stages) - 1: out.append('<div class="farrow" aria-hidden="true"></div>')
    return '<div class="flowd" role="img" aria-label="Flow: ' + E(" → ".join(s[0] for s in stages)) + '">' + "".join(out) + "</div>"

def compare_html(c):
    mx = max(c["before"][1], c["after"][1])
    def row(cls, lab, v, d):
        return f'<div class="cmp-row {cls}"><span>{E(lab)}</span><span class="track3"><i style="width:{max(v / mx * 100, 1.2):.2f}%"></i></span><b>{E(d)}</b></div>'
    return f'<div class="compare"><span class="cmp-note">{E(c["unit"])}</span>{row("before", *c["before"])}{row("after", *c["after"])}<span class="cmp-note">{E(c["note"])}</span></div>'

def page_case(i, p):
    r = "../"
    prev_p, next_p = P[i - 1], P[(i + 1) % len(P)]
    pts = "".join(f"<li><span><b>{E(a)}</b> {E(b)}</span></li>" for a, b in p["points"])
    imp = "".join(f"<li><b>{E(n)}</b><span>{E(l)}</span></li>" for n, l in p["impact"])
    comp = compare_html(p["compare"]) if p.get("compare") else ""
    links = ""
    if p.get("links"):
        links = '<div class="links-row">' + "".join(f'<a class="pill dark sm" href="{u}" target="_blank" rel="noopener">{GH_INLINE} {E(t)} ↗</a>' for t, u in p["links"]) + "</div>"
    heads = iter(range(1, 10))
    def h(t): return f'<h2><span class="num">0{next(heads)}</span>{t}</h2>'
    desc = f'{p["title"]}: {p["short"]} Case study by Afeez Laguda, {p["role"]}.'
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "CreativeWork", "name": p["title"], "description": p["short"],
          "author": {"@type": "Person", "name": ME["name"]}, "keywords": ", ".join(p["tech"]), "url": f'{SITE}/projects/{p["slug"]}.html'}) + "</script>"
    more = "…" if len(p["tech"]) > 3 else ""
    return head(f'{p["title"]} | Case study · Afeez Laguda', desc, r, f'projects/{p["slug"]}.html', ld) + top(r, "projects.html") + f'''
<section class="cs-hero"><div class="in">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../projects.html">Projects</a><span>/</span><a href="../projects.html#{p["cat"]}">{E(CATS[p["cat"]])}</a></nav>
  <h1 class="h1"><span class="l"><span>{E(p["title"])}</span></span></h1>
  <p class="hook">{E(p["short"])}</p>
  <div class="cs-meta"><span><b>Role</b>{E(p["role"])}</span><span><b>Client</b>{E(p["client"])}</span><span><b>Stack</b>{E(", ".join(p["tech"][:3]))}{more}</span></div>
  <div class="cs-banner">{viz(p, r)}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="in cs-body">
  <article>
    <div class="cs-sec rv">{h("The problem")}<p>{E(p["problem"])}</p></div>
    <div class="cs-sec rv">{h("What I built")}<p>{E(p["built"])}</p><ul class="built">{pts}</ul></div>
    <div class="cs-sec rv">{h("How it flows")}{flow_html(p["flow"], r)}{comp}</div>
    <div class="cs-sec rv">{h("The impact")}<ul class="impact">{imp}</ul></div>
    <div class="cs-sec rv">{h("Tech stack")}{chips(p["tech"], r)}{links}</div>
    <nav class="pnav" aria-label="More projects"><a href="{prev_p["slug"]}.html"><small>← Previous</small><b>{E(prev_p["title"])}</b></a><a href="{next_p["slug"]}.html"><small>Next →</small><b>{E(next_p["title"])}</b></a></nav>
  </article>
  <aside class="aside">
    <div class="glance"><h3>At a glance</h3><dl>
      <div><dt>Role</dt><dd>{E(p["role"])}</dd></div>
      <div><dt>Client</dt><dd>{E(p["client"])}</dd></div>
      <div><dt>Category</dt><dd>{E(CATS[p["cat"]])}</dd></div>
      <div><dt>Headline result</dt><dd><b>{E(p["viz"]["big"])}</b> {E(p["viz"]["label"])}</dd></div>
    </dl></div>
    <div class="hire"><h3>Need something like this?</h3><p>I'm open to Data Engineering and BI opportunities in London.</p><a class="pill acc" href="../contact.html">Get in touch <span class="arr">→</span></a></div>
  </aside>
</div></section>
''' + footer(r)

def page_about():
    r = ""
    stack = "".join(f'<div class="stack-card{" wide" if t == "Also working with" else ""}"><h3><i></i>{E(t)}</h3>{chips(items, r)}</div>' for t, items in STACK)
    cv = f'<a class="pill acc" href="{CV_FILE}" download>Download CV</a>' if HAS_CV else '<a class="pill acc" href="contact.html">Get in touch →</a>'
    mods = chips(["Database Systems", "Data Structures & Algorithms", "Data Analysis", "Artificial Intelligence", "Statistical Methods"], r)
    return head("About Afeez Laguda | Data Engineer & Senior BI Developer, London", "Career story, skills, certifications and education of Afeez Laguda, Data Engineer and Senior BI Developer in London.", r, "about.html", person_ld()) + top(r, "about.html") + f'''
<section class="phero"><div class="in">
  <p class="eyebrow">About me</p>
  <h1 class="h1"><span class="l"><span>Engineer by trade,</span></span><span class="l"><span><em>translator</em> by habit.</span></span></h1>
  <p class="lede">I sit between the data platform and the boardroom. I build the pipelines, and I make sure the people reading the numbers understand them and trust them.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="in about-grid">
  <aside class="idcard">
    <div class="mono">AL</div><h2>Afeez Laguda</h2><p class="role">Data Analyst · Data Engineer · Senior BI Developer</p>
    <dl>
      <div><dt>Based in</dt><dd>London, UK</dd></div>
      <div><dt>Currently</dt><dd>Senior BI Developer / Data Engineer at Datagene (since Jan 2024; BI Developer there from Jan 2023)</dd></div>
      <div><dt>Experience</dt><dd>4+ years in production Data Engineering &amp; BI</dd></div>
      <div><dt>Certified</dt><dd>Databricks Data Engineer Professional · Microsoft PL-300</dd></div>
      <div><dt>Open to</dt><dd>Data Engineering, Analytics Engineering &amp; BI roles</dd></div>
    </dl>
    {cv}
  </aside>
  <div class="prose">
    <p><strong>I'm a Data Analyst and Data Engineer who turns complex business data into trusted, actionable insight</strong>, from lakehouse architecture on Databricks to the Power BI dashboards business leaders use every day.</p>
    <p>I studied Computer Science at the University of Lagos, where Database Systems, Statistical Methods and Data Analysis hooked me. My first data role, as a Data Analyst at Eterrans, taught me the lesson I still build around: <strong>a dashboard is only as good as the trust people place in it.</strong> I spent much of that role cleaning and reconciling 500,000+ records and getting teams to agree on shared metrics before building anything on top.</p>
    <p>I joined Datagene as a BI Developer in 2023, building the first version of the data and reporting platform, and moved up to Senior BI Developer / Data Engineer in 2024. I designed and built a Databricks lakehouse, which unifies Salesforce, HubSpot, NetSuite, YayPay and Pendo. I led the SQL Server → Databricks migration with zero reporting incidents, and engineered a reverse-ETL into Salesforce that went from ~14,000 API calls per run to ~70. I also own 30+ production Power BI dashboards, where user-focused design lifted active adoption by 40%.</p>
    <p>Some of my favourite work is the work nobody asked for. I noticed analysts losing their mornings to copy-paste, so I built an automation platform with Power Automate, Python and SQL that cut manual reporting effort across the business by 60%.</p>
    <h3>How I work</h3>
    <ul class="why stagger" style="grid-template-columns:1fr">
      <li><h3>Reconcile before you publish</h3><p>Every number is checked against its source before a stakeholder sees it. Trust is slow to build and quick to lose.</p></li>
      <li><h3>Design for the person, not the dataset</h3><p>I start with the decision someone needs to make, then work back to the data model.</p></li>
      <li><h3>Automate the second time</h3><p>Do it manually once to understand it. Automate it the second time.</p></li>
    </ul>
    <h3>Outside the day job</h3>
    <p>I run <a href="{ME["instagram"]}" target="_blank" rel="noopener"><strong>@dataexplainedsimply</strong></a>, where I break data and AI topics down into plain English for people starting their data careers.</p>
  </div>
</div></section>
<section class="sec band-w"><div class="in">
  {sec_head("Toolkit", "Skills &amp; <em>technologies.</em>", "The stack I use in production, plus what I'm adding next.")}
  <div class="stack-grid stagger">{stack}</div>
</div></section>
<section class="sec"><div class="in">
  {sec_head("Career", "Experience &amp; <em>education.</em>")}
  {timeline()}
  <div style="margin-top:22px"><p class="muted" style="font-size:14px;margin-bottom:10px">University modules included:</p>{mods}</div>
</div></section>
<section class="sec" style="padding-top:0"><div class="in">
  {sec_head("Credentials", "Certified &amp; <em>verified.</em>")}
  {certs_html(r)}
</div></section>
{cta_band(r)}
''' + footer(r)

def page_blog():
    r = ""
    posts = "".join(f'<article class="post"><span class="soon">Coming soon</span><h3>{E(t)}</h3><p>{E(d)}</p><p class="tags">{E(tg)}</p></article>' for t, d, tg in POSTS)
    return head("Blog | Afeez Laguda", "Technical write-ups on Databricks lakehouses, Power BI, DAX, reverse-ETL and data reconciliation by Afeez Laguda.", r, "blog.html") + top(r, "blog.html") + f'''
<section class="phero"><div class="in">
  <p class="eyebrow">Writing</p>
  <h1 class="h1"><span class="l"><span>Notes from</span></span><span class="l"><span>the <em>lakehouse.</em></span></span></h1>
  <p class="lede">Practical write-ups on what I build: lakehouse design, DAX, reconciliation and reverse-ETL. The first posts are on the way. Follow me on <a href="{ME["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a> to catch them.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="in"><div class="posts stagger">{posts}</div></div></section>
{cta_band(r)}
''' + footer(r)

def page_contact():
    r = ""
    cv = f'<li><a href="{CV_FILE}" download><span class="ic">{ICON["dl"]}</span><div><span class="l">CV</span><b>Download my CV (PDF)</b></div><i class="go">↓</i></a></li>' if HAS_CV else ""
    mail = f'<li><a href="mailto:{ME["email"]}"><span class="ic">{ICON["mail"]}</span><div><span class="l">Email</span><b>{E(ME["email"])}</b></div><i class="go">↗</i></a></li>' if ME["email"] else ""
    return head("Contact Afeez Laguda | Hire a Data Engineer / BI Developer in London", "Get in touch with Afeez Laguda about Data Engineering and BI roles or projects. Based in London, UK.", r, "contact.html") + top(r, "contact.html") + f'''
<section class="phero"><div class="in">
  <p class="eyebrow">Contact</p>
  <h1 class="h1"><span class="l"><span>Let's make your data</span></span><span class="l"><span><em>work harder.</em></span></span></h1>
  <p class="lede">Hiring for data engineering or BI, or have a pipeline, dashboard or migration in mind? Tell me about it. I usually reply within one working day.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="in ct-grid">
  <div>
    <ul class="ct-list">
      {mail}
      <li><a href="tel:{ME["phone_href"]}"><span class="ic">{ICON["phone"]}</span><div><span class="l">Phone</span><b>{ME["phone"]}</b></div><i class="go">↗</i></a></li>
      <li><a href="{ME["linkedin"]}" target="_blank" rel="noopener"><span class="ic">{ICON["li"]}</span><div><span class="l">LinkedIn</span><b>Afeez Laguda</b></div><i class="go">↗</i></a></li>
      <li><a href="{ME["github"]}" target="_blank" rel="noopener"><span class="ic">{ICON["gh"]}</span><div><span class="l">GitHub</span><b>adeyemi-dev</b></div><i class="go">↗</i></a></li>
      {cv}
      <li><div class="r"><span class="ic">{ICON["pin"]}</span><div><span class="l">Location</span><b>London, United Kingdom</b></div></div></li>
    </ul>
    <div class="glance" style="margin-top:16px"><h3><i class="dot" style="margin-right:8px"></i>Currently open to</h3><p class="muted" style="font-size:15px">Data Engineering, Analytics Engineering and BI roles, and selected data projects.</p></div>
  </div>
  <form class="cf" id="contactForm">
    <h2>Send a message</h2>
    <p>A few lines about the role or project is perfect.</p>
    <div class="row2"><label>Your name<input name="name" required autocomplete="name"></label><label>Email address<input type="email" name="email" required autocomplete="email"></label></div>
    <div class="row2"><label>Company <span class="muted" style="font-weight:400">(optional)</span><input name="company" autocomplete="organization"></label>
      <label>What's it about?<select name="topic"><option>A job opportunity</option><option>A data project</option><option>Something else</option></select></label></div>
    <label>Message<textarea name="message" required></textarea></label>
    <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
    <button type="submit" class="pill acc">Send message <span class="arr">→</span></button>
    <p class="fmsg" id="fmsg" role="status" aria-live="polite"></p>
  </form>
</div></section>
''' + footer(r)

def page_404():
    r = "/"
    return head("Page not found | Afeez Laguda", "This page doesn't exist.", r, "404.html") + top(r, "") + '''
<section class="phero" style="min-height:60vh"><div class="in">
  <p class="eyebrow">404</p><h1 class="h1"><span class="l"><span>This row didn't</span></span><span class="l"><span><em>reconcile.</em></span></span></h1>
  <p class="lede">The page you're looking for doesn't exist. Try the projects instead.</p>
  <p style="margin-top:28px"><a class="pill dark" href="/projects.html">See projects <span class="arr">→</span></a></p>
</div></section>
''' + footer(r)

# =====================================================================
def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(text)

def main():
    write("index.html", page_home())
    write("projects.html", page_projects())
    write("about.html", page_about())
    write("blog.html", page_blog())
    write("contact.html", page_contact())
    write("404.html", page_404())
    for i, p in enumerate(P):
        write(f"projects/{p['slug']}.html", page_case(i, p))
    urls = ["", "projects.html", "about.html", "blog.html", "contact.html"] + [f"projects/{p['slug']}.html" for p in P]
    today = date.today().isoformat()
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{SITE}/{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(f"Built {6 + len(P)} pages. Email: {'ON' if ME['email'] else 'off (create contact-email.txt)'}. "
          f"CV button: {'ON' if HAS_CV else 'off (add ' + CV_FILE + ')'}. Testimonials: {'ON' if SHOW_TESTIMONIALS else 'off'}.")

if __name__ == "__main__":
    main()
