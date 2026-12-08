<div align="center">

<img src="assets/profile-banner.svg" width="100%" alt="Batchu Kamal Praneeth — AI/ML & Software Engineer — Engineering Intelligent Systems" />

<br/>

<a href="https://kamal-portfolio-one-beta.vercel.app/">
  <img src="https://img.shields.io/badge/Engineering_Portfolio-0F172A?style=for-the-badge&logo=vercel&logoColor=white" alt="Engineering Portfolio" />
</a>
<a href="https://linkedin.com/in/kamal-praneeth-batchu-352b68258">
  <img src="https://img.shields.io/badge/LinkedIn-1D4ED8?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn Profile" />
</a>
<a href="mailto:kamalpraneethbatchu@gmail.com">
  <img src="https://img.shields.io/badge/Email_Me-1E293B?style=for-the-badge&logo=gmail&logoColor=white" alt="Send Email to Batchu Kamal Praneeth" />
</a>

</div>

---

## About Me

I am a **2026 B.Tech Computer Science & Engineering (AI & ML) graduate** from Ramachandra College of Engineering (JNTUK), focused on building end-to-end AI-powered software, scalable backend services, and cloud-ready data platforms.

- **AI & Generative AI:** Predictive ML pipelines, SHAP explainability, hybrid RAG (`pgvector` + FTS), and LangGraph agent workflows with HITL governance.
- **Backend & Microservices:** Production REST and SSE APIs using FastAPI, Java Spring Boot, PostgreSQL, and multi-tenant RBAC security.
- **Data, Cloud & Automation:** Kimball star-schema ETL, Power BI semantic modeling, Terraform IaC, Docker/Kubernetes CI/CD, and ServiceNow ITSM automation.

**Open to full-time entry-level opportunities across AI/ML, Generative AI, Software, Data, and Cloud Engineering.**

---

## Featured Engineering Projects

### 01 · PredictIQ — Enterprise Predictive Analytics & Cloud Intelligence Platform

End-to-end multi-tenant analytics platform unifying predictive ML, Power BI semantic modeling, data engineering, MLOps, and Generative AI.

- **ML & Explainability:** Four holdout-evaluated pipelines with SHAP attributions — IBM Telco Churn (`XGBoost 0.8391` test ROC-AUC), 5-model walk-forward Sales Forecasting, RFM K-Means Segmentation, and WDBC Isolation Forest Anomaly Detection (`0.9318` ROC-AUC).
- **BI & Data Engineering:** Multi-tenant CSV/Excel/JSON ingestion with SHA-256 deduplication and Pandera validation into a PostgreSQL 16 Kimball star schema, feeding a compiled Power BI Desktop model (`.pbix` / `.pbip`, `11` tables, `62` DAX measures across `5` pages).
- **GenAI, MLOps & Cloud Verification:** Groq + `pgvector` RAG & read-only NL-to-SQL (`0.9778` live eval), persistent MLflow registry + Evidently drift checks, ephemeral AWS verification via Terraform `1.11.2` (`39` resources across `10` services, cleanly destroyed), `LocalStack 3.8`, `kind` Kubernetes/Helm, `51/51` Pytest tests, and `8` CI/CD workflows.

**Stack:** `Python 3.12` `FastAPI` `React 18` `TypeScript` `PostgreSQL 16` `pgvector` `XGBoost` `SHAP` `Power BI` `MLflow` `Groq` `AWS` `Terraform` `Docker` `Kubernetes`

**Links:** [Source Code](https://github.com/kamalpraneeth/predictiq-cloud-analytics-mlops) · [Live Demo](https://predictiq-cloud-analytics.onrender.com) · [OpenAPI Docs](https://predictiq-cloud-analytics.onrender.com/docs)

---

### 02 · Enterprise Knowledge Intelligence Assistant (EKIA)

Permission-aware enterprise RAG and agentic AI platform transforming organizational documents into citation-grounded answers.

- **Hybrid RAG & Neural Retrieval:** Combines `768d` Google Gemini dense embeddings (`gemini-embedding-001`) in `pgvector` HNSW with PostgreSQL GIN Full-Text Search via Reciprocal Rank Fusion (RRF) and SQL-enforced 4-tier document ACLs.
- **Agent Orchestration & Failover:** Compiled 6-node LangGraph `StateGraph` with Human-in-the-Loop (HITL) approvals, `[Source N]` citation validation, and Groq `openai/gpt-oss-120b` inference with automatic `429` failover.
- **Verification:** `100% (15/15)` pass rate and `100%` citation validity on the independent `v3_unseen` evaluation benchmark, `83/83` Pytest tests (`88%` coverage), `5/5` Vitest tests, `9/9` live Playwright E2E journeys, and `3/3` CI jobs.

**Stack:** `Python 3.12` `FastAPI` `Next.js 16.5` `TypeScript` `LangGraph` `Hybrid RAG` `Gemini Embeddings` `Groq` `PostgreSQL 16` `pgvector` `Docker` `Pytest`

**Links:** [Source Code](https://github.com/kamalpraneeth/enterprise-knowledge-intelligence-assistant) · [Live Demo](https://enterprise-knowledge-intelligence-a.vercel.app) · [OpenAPI Docs](https://ekia-backend.onrender.com/docs)

---

### 03 · Enterprise AI ServiceNow Operations Platform

Governed ITSM automation platform pairing a ServiceNow Scoped Application with a FastAPI AI Gateway.

- **ServiceNow Scoped App (`x_snc_ai_ops`):** Implements `IntakeAPI.js` Scripted REST API, `AIOpsIncidentEngine.js` Script Include, `AIOpsAutoEscalation.js` Business Rule, and `u_ai_audit_trail` compliance logging while preserving ServiceNow as the system of record.
- **Confidence-Routed Triage:** Three-tier routing (`>=90%` auto-create incident, `70–89%` manager HITL review console, `<70%` manual triage) backed by TF-IDF duplicate detection, KB recommendations, and Groq `llama-3.3-70b` insights.
- **Verification:** `9/9` automated Pytest unit and API gateway tests passing with Docker support.

**Stack:** `ServiceNow` `Scoped App` `Python` `FastAPI` `JavaScript` `Groq` `TF-IDF` `REST APIs` `Docker` `Pytest`

**Links:** [Source Code](https://github.com/kamalpraneeth/enterprise-ai-servicenow-platform) · [Live Demo](https://enterprise-ai-servicenow-platform.vercel.app)

---

### 04 · AI Customer Support Platform

Automated customer support triage platform combining classical ML, NLP, multimodal vision, and Responsible AI guardrails.

- **Hybrid Classification & RAG:** Pairs TF-IDF + Logistic Regression classification, DistilBERT + LoRA fine-tuning, and VADER sentiment scoring with category-boosted TF-IDF RAG and Groq LLaMA-3.1 response generation (with deterministic fallback).
- **Multimodal & Responsible AI:** Optional YOLOv8 + EasyOCR screenshot text extraction, prompt-injection defense, PII flagging, post-generation heuristic evaluation, and HITL escalation.
- **Verification:** Dockerized FastAPI backend with GitHub Actions CI and `192+` automated Pytest tests.

**Stack:** `Python` `FastAPI` `Scikit-learn` `DistilBERT` `TF-IDF RAG` `Groq` `YOLOv8` `EasyOCR` `SQLite` `Docker` `Pytest`

**Links:** [Source Code](https://github.com/kamalpraneeth/ai-support-platform) · [Live Demo](https://ai-support-platform-2xnp.onrender.com)

---

### 05 · P2P & Payroll Platform — Java Spring Boot Financial Microservices

Decoupled Procure-to-Pay and Payroll microservices platform paired with a route-split React 19 financial console.

- **Bounded Microservices:** Three independent Java 17 / Spring Boot 3.x services (`procurement-service :8081`, `invoice-finance-service :8082`, `payroll-service :8083`) communicating over REST with `422`/`503` upstream fault isolation.
- **Data Integrity & Frontend Performance:** Enforces database unique-key idempotency on `(employee_id, pay_month)` to prevent duplicate payroll runs and applies `React.lazy` code splitting (reducing initial bundle size from `791 kB` to `394 kB`).
- **Verification:** `48` JUnit 5 unit and integration tests (`16` per microservice) with Docker Compose orchestration.

**Stack:** `Java 17` `Spring Boot 3.x` `React 19` `TypeScript` `Tailwind CSS` `TanStack Query` `REST APIs` `Docker` `JUnit 5`

**Links:** [Source Code](https://github.com/kamalpraneeth/p2p-payroll-platform) · [Live Demo](https://p2p-payroll-platform.vercel.app)

---

## Core Engineering Stack

| Domain | Technologies & Competencies |
| :--- | :--- |
| **AI & Machine Learning** | Scikit-learn, XGBoost, PyTorch, TensorFlow, DistilBERT, SHAP, Isolation Forest, VADER |
| **Generative AI & Agents** | LangGraph, LangChain, Hybrid RAG (`pgvector` + GIN FTS), Gemini Embeddings, Groq LLM, NL-to-SQL |
| **Languages & Frameworks** | Python, TypeScript, Java 17, JavaScript, SQL, FastAPI, Spring Boot 3.x, React 18/19, Next.js 16.5 |
| **Data, Analytics & BI** | PostgreSQL 16, `pgvector`, Pandas, NumPy, Pandera, Kimball Star Schema, Power BI (`.pbix` / DAX) |
| **Cloud, MLOps & DevOps** | AWS, Terraform, LocalStack, Docker, Kubernetes (`kind` / Helm), MLflow, Evidently, Prometheus, Grafana, GitHub Actions |
| **Quality & Enterprise** | Pytest, JUnit 5, Vitest, Playwright, ServiceNow (`x_snc_ai_ops`, Scripted REST, ITSM) |

---

## Experience, Education & Certifications

**Experience**
- **AI/ML Virtual Intern** — *EXCELR (APSCHE)* · Jun 2024 – Aug 2024
  Engineered NumPy/Pandas preprocessing pipelines, cross-validation hyperparameter tuning, and Pytest evaluation baselines in Linux/Agile workflows.
- **Web Development Intern** — *CSEDGE* · May 2024 – Jun 2024
  Built RESTful API endpoints and Express.js services with JWT authentication, database integration, and Git pull-request workflows.

**Education & Certifications**
- **B.Tech in Computer Science & Engineering (AI & ML)** — Ramachandra College of Engineering, JNTUK (2022 – Apr 2026)

<img src="https://img.shields.io/badge/ServiceNow-Certified_System_Administrator_(CSA)-0B182B?style=flat-square" alt="ServiceNow Certified System Administrator" /> <img src="https://img.shields.io/badge/ServiceNow-Certified_Application_Developer_(CAD)-1D4ED8?style=flat-square" alt="ServiceNow Certified Application Developer" />

- **NPTEL (IIT Kharagpur)** — Introduction to Machine Learning
- **Coursera** — Python Programming · **Great Learning** — Artificial Intelligence & Machine Learning

---

## GitHub Activity & Metrics

<div align="center">

<img src="assets/github-stats.svg" width="405" alt="GitHub overview statistics for kamalpraneeth" /> <img src="assets/top-languages.svg" width="405" alt="Most used programming languages across kamalpraneeth repositories" />

<br/>

<img src="https://streak-stats.demolab.com?user=kamalpraneeth&theme=github-dark-blue&hide_border=true" width="440" alt="GitHub contribution streak statistics for kamalpraneeth" />

<br/>

<img src="assets/contribution-graph.svg" width="100%" alt="Weekly GitHub contribution activity graph for kamalpraneeth over the last 12 months" />

</div>

---

## Let's Connect

Interested in full-time software engineering, AI/ML, Generative AI, data, or cloud engineering roles across **Hyderabad · Bengaluru · Chennai · Remote**.

<div align="center">

<a href="https://kamal-portfolio-one-beta.vercel.app/">
  <img src="https://img.shields.io/badge/Explore_Portfolio-2563EB?style=for-the-badge&logo=vercel&logoColor=white" alt="Explore Portfolio" />
</a>
<a href="https://linkedin.com/in/kamal-praneeth-batchu-352b68258">
  <img src="https://img.shields.io/badge/Connect_on_LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="Connect on LinkedIn" />
</a>
<a href="mailto:kamalpraneethbatchu@gmail.com">
  <img src="https://img.shields.io/badge/Send_Email-1E293B?style=for-the-badge&logo=gmail&logoColor=white" alt="Send Email" />
</a>

</div>
