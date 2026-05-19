# Event-Driven Healthcare Claims Pipeline

## Project Overview
This project is a cloud-native data engineering pipeline designed to process healthcare insurance claims. It demonstrates a modern architecture for identifying high-value claims in real-time using a mix of Big Data processing and microservices.

## 🛠 Tech Stack (Mapped to Job Description)
- **Backend:** Java (AWS SDK v2) & Python (Boto3, PySpark)
- **Data Processing:** PySpark running in an AWS Glue-compatible environment.
- **Cloud (AWS):** S3 (Data Lake), SQS (Message Queue), SNS (Notifications).
- **Testing:** TDD (Pytest) and BDD (Behave/Gherkin).
- **DevOps:** Docker Compose for orchestration, Terraform for Infrastructure-as-Code.
- **Methodology:** Agile/Scrum practices.

## 🏗 Architecture
1. **Ingestion:** A Python generator uploads raw JSON claims to **Amazon S3**.
2. **Processing:** An **AWS Glue** PySpark job cleans the data and writes it to a **Parquet** processed layer.
3. **Anomalies:** Claims > $50,000 are identified and routed to an **Amazon SQS** queue.
4. **Alerting:** A **Python/Java backend microservice** polls the queue and triggers **Amazon SNS** alerts.

## 🚀 How to Run
1. **Start Infrastructure:**
   ```bash
   docker-compose up -d
   ```
2. **Generate Data:**
   ```bash
   python data-generator/generate_claims.py
   ```
3. **Run PySpark Pipeline:**
   ```bash
   docker-compose run --rm glue_spark /home/glue_user/spark/bin/spark-submit /home/glue_user/workspace/src/process_claims.py
   ```
4. **Run Tests:**
   ```bash
   # TDD
   docker exec -it healthcare_backend python -m pytest tests/test_backend.py
   # BDD
   docker exec -it healthcare_backend python -m behave tests/features
   ```

## 🏥 Healthcare Domain Logic
- Implements validation for **ICD-10** diagnosis codes.
- Implements high-value threshold filtering for claim adjusters.
- Masks Patient PII during the transformation layer.
```

---

### Final Preparation: How to "Sell" this in the Interview

**When they ask about "Scalability":**
> *"I used PySpark and AWS Glue because they allow us to scale horizontally as the volume of healthcare claims grows from thousands to millions per day. Using Parquet for storage further optimizes query performance for downstream analytics."*

**When they ask about "Java vs Python":**
> *"I'm proficient in both. For this project, I used Python for the data science/processing heavy lifting, but I designed the backend alert service to be language-agnostic. I even prototyped a Java consumer to show how we could integrate with existing enterprise Java systems within the healthcare domain."*

**When they ask about "Agile/Quality":**
> *"I don't consider a feature finished until the BDD 'Given-When-Then' scenarios pass. This ensures that the business requirements for claim processing are perfectly met before the code ever reaches the CI/CD pipeline."*

### You are ready! 
Go through your project one last time, make sure your files are named correctly, and good luck with the interview. You now have more hands-on experience with their specific stack than 90% of the applicants!