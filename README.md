# Enterprise Risk Telemetry Engineering

## Domain 4 — Enterprise GRC Intelligence, Risk Analytics & Cyber Resilience Engineering

### Task 1 — Telemetry-to-Governance Risk Intelligence Pipeline

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-000000?style=for-the-badge\&logo=linux\&logoColor=white)
![MITRE ATT%26CK](https://img.shields.io/badge/MITRE_ATT%26CK-CC0000?style=for-the-badge)
![NIST](https://img.shields.io/badge/NIST_CSF-1F4E79?style=for-the-badge)
![ISO 27001](https://img.shields.io/badge/ISO_27001-005A9C?style=for-the-badge)
![GRC](https://img.shields.io/badge/GRC-6A0DAD?style=for-the-badge)
![Risk Analytics](https://img.shields.io/badge/Risk_Analytics-0A9396?style=for-the-badge)
![Evidence Engineering](https://img.shields.io/badge/Evidence_Engineering-2E8B57?style=for-the-badge)

---

## Executive Summary

This project operationalizes enterprise security telemetry as governance-grade risk intelligence.

Rather than treating infrastructure logs as isolated technical artifacts, the pipeline transforms authentication and privileged-access activity into normalized risk events, enriched governance records, control mappings, evidence artifacts, data-quality controls, operational metrics, and executive reporting outputs.

The project demonstrates how a modern Enterprise GRC program can be driven by real operational telemetry rather than manually generated compliance documentation.

---

## Strategic Objective

Transform raw infrastructure telemetry into a repeatable governance intelligence workflow capable of answering questions such as:

* Which security events represent measurable enterprise risk?
* Which assets, identities, and privilege tiers are involved?
* Which security controls are producing observable evidence?
* Which MITRE ATT&CK techniques are represented in telemetry?
* What is the inherent and residual risk posture?
* Is evidence complete, traceable, and integrity-protected?
* Is the telemetry pipeline suitable for continuous governance reporting?

---

## Architecture

```text
Kali Linux Authentication Telemetry
        │
        ▼
Source Inventory and Collection
        │
        ▼
Normalization into Canonical Risk Events
        │
        ▼
Schema Validation and Data-Quality Checks
        │
        ▼
MITRE / Asset / Identity / Framework Enrichment
        │
        ▼
Risk Scoring and Control Correlation
        │
        ▼
Evidence Register and SHA-256 Integrity Manifest
        │
        ▼
Operational Metrics and Executive Governance Reporting
```

---

## Engineering Phases

| Phase | Engineering Area                                           | Outcome                                                                                          |
| ----- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| A     | Source Inventory and Ingestion Design                      | Defined telemetry source, collection method, ownership, and governance purpose                   |
| B     | Real Telemetry Collection and Export                       | Collected Kali Linux authentication and privileged-access telemetry                              |
| C     | Normalization and Canonical Schema Validation              | Converted raw events into a reusable governance-grade risk-event schema                          |
| D     | MITRE, Asset, Identity, and Framework Enrichment           | Added ATT&CK, asset, identity, privilege, and framework context                                  |
| E     | Risk Scoring, Evidence Correlation, and Governance Outputs | Generated risk register, evidence register, control summary, and governance report               |
| F     | Evidence Generation and Data-Quality Controls              | Added SHA-256 integrity manifest, lineage validation, completeness checks, and quality reporting |
| G     | Operational Metrics and Reporting                          | Produced telemetry, risk, control, evidence, and executive operational metrics                   |
| H     | Documentation and Portfolio Packaging                      | Prepared GitHub repository documentation, screenshots, and LinkedIn project communication        |

---

## Telemetry-to-Governance Pipeline

```text
Raw Authentication Event
        │
        ▼
Normalized Risk Event
        │
        ▼
Schema-Validated Event
        │
        ▼
Enriched Governance Event
        │
        ├── MITRE ATT&CK technique
        ├── Asset criticality
        ├── Identity and privilege tier
        ├── Lighthouse control mapping
        ├── NIST CSF mapping
        ├── ISO 27001 mapping
        ├── CIS Controls mapping
        └── SOC 2 mapping
        │
        ▼
Inherent and Residual Risk Scoring
        │
        ▼
Evidence Correlation and Integrity Hashing
        │
        ▼
Operational Metrics and Executive Reporting
```

---

## Core Capabilities

### Telemetry Engineering

* Kali Linux authentication telemetry ingestion
* Privileged-access activity identification
* Source-event hashing
* Structured JSON event generation
* Repeatable pipeline execution

### Canonical Risk-Event Normalization

Each event is normalized into a governance-ready structure containing:

* Event ID and timestamp
* Source system
* Asset identity and governance context
* User or account attribution
* Privilege classification
* Detection signature
* Risk category
* Inherent and residual risk score
* Evidence reference
* Source-event integrity hash

### Governance Enrichment

Events are enriched with:

* MITRE ATT&CK technique mapping
* Asset criticality and ownership
* Identity classification
* Privilege tier
* Lighthouse control mapping
* NIST CSF mapping
* ISO 27001 mapping
* CIS Controls mapping
* SOC 2 mapping
* Enrichment confidence scoring

### Risk and Evidence Engineering

The pipeline generates:

* Enterprise risk register
* Evidence register
* Control-status summary
* Governance output report
* Executive governance summary
* SHA-256 evidence manifest
* Data-quality report
* Operational metrics report

---

## Risk Scoring Methodology

The project uses a transparent scoring model based on:

| Factor                | Description                                                                  |
| --------------------- | ---------------------------------------------------------------------------- |
| Likelihood            | Probability that the observed event represents a meaningful security concern |
| Impact                | Potential business, operational, identity, or infrastructure consequence     |
| Control Effectiveness | Degree to which mapped controls reduce exposure                              |
| Confidence            | Reliability of the event and enrichment data                                 |
| Residual Risk         | Remaining risk after control effectiveness is applied                        |

### Risk Treatment Priorities

| Inherent Risk Score | Priority      | Treatment                                        |
| ------------------: | ------------- | ------------------------------------------------ |
|               15–25 | P1 — Critical | Immediate investigation and remediation          |
|               10–14 | P2 — High     | Prioritized remediation and control-owner review |
|                 5–9 | P3 — Medium   | Monitor and validate control effectiveness       |
|                 1–4 | P4 — Low      | Retain as evidence and review periodically       |

---

## Evidence and Data-Quality Controls

### Evidence Integrity

* Automated evidence manifest generation
* SHA-256 hashing for tracked artifacts
* Unique evidence IDs
* Collection timestamps
* Artifact classification
* Retention classification
* Missing-artifact detection

### Data-Quality Controls

| Quality Dimension    | Validation                                                                  |
| -------------------- | --------------------------------------------------------------------------- |
| Completeness         | Required fields validated in normalized and enriched events                 |
| Uniqueness           | Event IDs checked for duplication                                           |
| Traceability         | Normalized → enriched → risk register → evidence register lineage validated |
| Integrity            | Evidence artifact hashes generated                                          |
| Consistency          | Record counts compared across pipeline outputs                              |
| Governance Readiness | MITRE, control, framework, and enrichment fields validated                  |

---

## Operational Metrics

The reporting layer measures:

* Normalized event volume
* Enriched event volume
* Telemetry enrichment coverage
* Complete enrichment coverage
* High and critical risk volume
* Average inherent and residual risk
* Measured risk reduction
* Controls observed
* MITRE ATT&CK techniques observed
* Evidence completeness
* Data-quality score
* Event confidence
* Enrichment confidence
* Governance reporting readiness

---

## Project Structure

```text
Task-1-Enterprise-Risk-Telemetry-Engineering/
├── data/
│   └── raw/
│       └── kali_auth.log
├── docs/
│   ├── PHASE-A-SOURCE-INVENTORY.md
│   ├── PHASE-B-TELEMETRY-COLLECTION.md
│   ├── PHASE-C-NORMALIZATION-SCHEMA-VALIDATION.md
│   ├── PHASE-D-ENRICHMENT.md
│   ├── PHASE-E-RISK-SCORING-EVIDENCE-GOVERNANCE-OUTPUTS.md
│   ├── PHASE-F-EVIDENCE-GENERATION-DATA-QUALITY.md
│   ├── PHASE-G-OPERATIONAL-METRICS-REPORTING.md
│   └── PHASE-H-DOCUMENTATION-PORTFOLIO.md
├── output/
│   ├── kali_normalized_risk_events.json
│   ├── kali_schema_validation_report.json
│   ├── kali_enriched_risk_events.json
│   ├── enterprise_risk_register.csv
│   ├── evidence_register.csv
│   ├── control_status_summary.json
│   ├── task1_evidence_manifest.json
│   ├── task1_data_quality_report.json
│   ├── task1_operational_metrics.json
│   ├── task1_operational_metrics.csv
│   ├── TASK-1-EXECUTIVE-GOVERNANCE-SUMMARY.md
│   ├── TASK-1-EVIDENCE-AND-DATA-QUALITY-SUMMARY.md
│   └── TASK-1-OPERATIONAL-METRICS-REPORT.md
├── scripts/
│   ├── normalize_kali_telemetry.py
│   ├── validate_risk_event_schema.py
│   ├── enrich_risk_events.py
│   ├── generate_governance_outputs.py
│   ├── generate_executive_summary.py
│   ├── generate_evidence_manifest.py
│   ├── validate_data_quality.py
│   ├── generate_phase_f_summary.py
│   ├── generate_operational_metrics.py
│   └── generate_operational_report.py
├── screenshots/
└── README.md
```

---

## Key Output Artifacts

| Artifact                               | Purpose                                                    |
| -------------------------------------- | ---------------------------------------------------------- |
| `enterprise_risk_register.csv`         | Governance-ready risk register with treatment priorities   |
| `evidence_register.csv`                | Traceable evidence records linked to events and controls   |
| `control_status_summary.json`          | Aggregated control activity and risk posture               |
| `task1_evidence_manifest.json`         | SHA-256 integrity manifest for project artifacts           |
| `task1_data_quality_report.json`       | Completeness, uniqueness, lineage, and evidence validation |
| `task1_operational_metrics.json`       | Structured operational security and governance metrics     |
| `TASK-1-OPERATIONAL-METRICS-REPORT.md` | Executive-readable operational report                      |

---

## Screenshots

Add your Phase A–G screenshots to the `screenshots/` directory, then reference them here.

Suggested screenshot naming:

```text
01-source-inventory.png
02-telemetry-collection.png
03-normalization-output.png
04-schema-validation.png
05-enrichment-output.png
06-risk-register.png
07-evidence-register.png
08-data-quality-report.png
09-operational-metrics.png
10-executive-report.png
```

---

## Security and Governance Value

This project demonstrates that GRC engineering can be operational, measurable, and evidence-driven.

Instead of producing compliance artifacts after the fact, the pipeline continuously creates governance evidence directly from security telemetry. It establishes a foundation for:

* Continuous control validation
* Telemetry-driven risk analytics
* Automated evidence generation
* Identity and privilege governance
* ATT&CK-informed risk reporting
* Executive cyber-resilience dashboards
* Future AI risk prediction workflows

---

## Future Expansion

* Windows Event Forwarding ingestion
* Active Directory identity-risk telemetry
* Sysmon process and PowerShell telemetry
* pfSense firewall-policy telemetry
* Suricata IDS/IPS alert ingestion
* Splunk API integration
* Vulnerability scanner correlation
* BloodHound attack-path risk scoring
* Scheduled reporting with GitHub Actions
* Dashboard integration in Domain 4 Task 6

---

# 💻 Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Kali Linux](https://img.shields.io/badge/Kali_Linux-557C94?style=for-the-badge\&logo=kalilinux\&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge\&logo=json\&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-217346?style=for-the-badge)
![MITRE ATT%26CK](https://img.shields.io/badge/MITRE_ATT%26CK-CC0000?style=for-the-badge)
![NIST CSF](https://img.shields.io/badge/NIST_CSF-1F4E79?style=for-the-badge)
![ISO 27001](https://img.shields.io/badge/ISO_27001-005A9C?style=for-the-badge)
![CIS Controls](https://img.shields.io/badge/CIS_Controls-0067B8?style=for-the-badge)
![SOC 2](https://img.shields.io/badge/SOC_2-6A0DAD?style=for-the-badge)
![Risk Analytics](https://img.shields.io/badge/Risk_Analytics-0A9396?style=for-the-badge)
![Evidence Engineering](https://img.shields.io/badge/Evidence_Engineering-2E8B57?style=for-the-badge)
![Data Quality](https://img.shields.io/badge/Data_Quality-FF8C00?style=for-the-badge)
![SHA--256](https://img.shields.io/badge/SHA--256-444444?style=for-the-badge)
![GRC](https://img.shields.io/badge/GRC-6A0DAD?style=for-the-badge)

</div>

---

# 📊 GitHub Analytics

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=solomonhenry-afk&show_icons=true&theme=chartreuse-dark&hide_border=true"/>

<img height="170" src="https://github-readme-streak-stats.herokuapp.com/?user=solomonhenry-afk&theme=chartreuse-dark&hide_border=true"/>

</div>

<br>

<div align="center">

<img width="80%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=solomonhenry-afk&theme=github_dark"/>

</div>

---

# 📈 Repository Visitors

<div align="center">

![](https://komarev.com/ghpvc/?username=solomonhenry-afk\&style=for-the-badge\&color=brightgreen)

</div>

---

#  Author

## BASSEY SOLOMON HENRY

**Cybersecurity Engineer | SOC Analyst | Detection Engineer | Purple Team | Active Directory Security | GRC Engineering | Risk Analytics | Evidence Engineering | Enterprise Security**

Passionate about building enterprise-scale security laboratories that transform live infrastructure telemetry, adversary simulation data, identity signals, and defensive controls into measurable risk intelligence, continuous assurance, and cyber-resilience reporting.

---

# 🤝 Connect With Me

<div align="center">

 **LinkedIn**

https://www.linkedin.com/in/bassey-solomon-henry/

🌐 **GitHub**

https://github.com/solomonhenry-afk/Bassey-Solomon-Henry

📧 **Email**

[solomon_henry111@outlook.com](mailto:solomon_henry111@outlook.com)

</div>

---

#  Personal Philosophy

> **"Governance becomes meaningful when risk, controls, and evidence are continuously measured from the systems they are meant to protect."**

### — Solomon Henry

---

<div align="center">

##  Enterprise Security Evolution

*Building modern cybersecurity expertise through enterprise telemetry engineering, governance automation, risk analytics, detection engineering, Purple Team validation, identity security, and cyber-resilience operations.*

**Enterprise Security Evolution is a multi-domain cybersecurity engineering portfolio documenting the design, execution, validation, and measurement of enterprise security capabilities across Active Directory, Network Security, Detection Engineering, Purple Team Operations, GRC Intelligence, Cloud Security, Threat Hunting, Digital Forensics, and Security Automation. Each domain builds on the previous one to reflect how modern enterprise security teams defend, govern, and continuously improve real-world environments.**

 **If you found this project valuable, consider starring the repository and following my cybersecurity journey.**

</div>
