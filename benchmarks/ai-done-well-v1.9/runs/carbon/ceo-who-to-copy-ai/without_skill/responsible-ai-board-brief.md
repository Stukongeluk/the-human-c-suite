# Board Brief: Responsible AI Benchmark & 90-Day Action Plan

**Prepared for:** Board of Directors  
**Profile:** ~2,000-Employee Insurer (Ohio HQ + France Office)  
**Date:** December 2026  

---

## 1. Executive Summary

Operating in **Ohio** and **France** puts us under two distinct regulatory regimes—U.S. state insurance market-conduct rules and European AI/data regulations. Rather than maintaining two separate playbooks, we should build **one right-sized governance framework** anchored to the stricter EU/NAIC baseline and scaled for a 2,000-person carrier (where most AI is bought through vendors rather than built from scratch).

* **Who to Copy:** **AXA** as our primary regulatory and operational blueprint (France + U.S. insurance footprint), paired with **Nationwide** (Columbus, Ohio) for U.S. NAIC/state-examiner alignment and practical red-teaming.
* **What to Do First:** Inventory all internal and vendor AI, charter an existing Risk Committee with a "no unreviewed automated denials" rule, give staff a secure enterprise AI sandbox + training, and add AI audit/explainability clauses to vendor contracts.

---

## 2. Who to Benchmark (and What to Borrow)

At 2,000 employees, we should **copy a Tier-1 insurer's controls, not its bureaucracy**.

| Benchmark | Why They Fit Us | Specific Practices to Copy |
| :--- | :--- | :--- |
| **AXA** *(Primary Blueprint)* | Headquartered in Paris with major U.S. operations (AXA XL); built specifically to satisfy French **ACPR/CNIL**, **GDPR**, the **EU AI Act**, and U.S. insurance regulators simultaneously. | 1. **"Safe Yes" Architecture (*AXA Secure GPT*):** Deployed a walled-off enterprise LLM environment early so employees stopped pasting policyholder data into public tools.<br>2. **7-Pillar Responsible AI Standard:** Mandatory human agency on critical underwriting/claims decisions, bias testing, and traceability.<br>3. **Workforce AI Literacy:** Role-based training tied directly to tool access. |
| **Nationwide** *(Local U.S. Reference)* | Headquartered in Columbus, Ohio; deeply aligned with U.S. state market-conduct norms and the **NAIC AI Model Bulletin**. | 1. **Human-in-the-Loop Mandate:** Explicit guardrails keeping human judgment in claims and underwriting decisions.<br>2. **Lightweight Red/Blue Review:** Independent risk/bias challenge ("Red Team") before business deployment ("Blue Team"). |

---

## 3. Why One Framework Covers Both Ohio and France

* **France / EU Requirements:**
  * **EU AI Act:** Prohibited practices and **Article 4 AI literacy** duties are already active (since Feb 2025), and **Article 50 transparency rules** (disclosing customer-facing chatbots/synthetic content) took effect in **August 2026**. Under the July 2026 *EU Digital Omnibus on AI*, full high-risk compliance for Annex III systems (*life and health insurance pricing and risk assessment*) is enforceable **December 2, 2027**—giving us an 11-month window to finalize high-risk documentation and logging.
  * **ACPR & CNIL:** France's insurance supervisor (ACPR) evaluates insurer algorithms on four pillars: **data management, performance metrics, stability (drift monitoring), and explainability**, alongside strict GDPR profiling rules.
* **Ohio / U.S. Requirements:**
  * **Ohio Department of Insurance (ODI) & NAIC:** While ODI enforces AI compliance primarily through existing Ohio unfair-discrimination and market-conduct statutes rather than issuing a separate bulletin verbatim, over two dozen U.S. states have adopted the **NAIC Model Bulletin on the Use of AI Systems by Insurers** (requiring a written AIS governance program, board oversight, and third-party vendor controls).
* **Bottom Line:** A single written **AI Systems (AIS) Governance Program** mapped to the NAIC Bulletin + ACPR/EU AI Act standards satisfies both jurisdictions without duplicate overhead.

---

## 4. First 90 Days: Four Concrete Steps

### Step 1: Complete a Unified AI & Vendor Model Inventory (Days 1–30)
* Catalog every AI, machine-learning, and predictive tool across Ohio and France—**especially embedded AI inside third-party claims, fraud, pricing, underwriting, and HR software**.
* Classify each system into three tiers:
  1. **High-Impact / High-Risk:** Pricing, underwriting, claims adjudication/denials, fraud scoring, hiring.
  2. **Customer-Facing:** Chatbots, voice assistants, automated communications (subject to EU transparency disclosures).
  3. **Internal Productivity:** Drafting, translation, coding, summarization.

### Step 2: Approve a 2-Page Board Charter & Hard Red Lines (Days 1–30)
* Assign AI oversight to our **existing Enterprise Risk Committee** (no new standalone department needed) with a cross-functional working group (Chief Risk/Compliance Officer, General Counsel, CISO, Chief Actuary, and France Country Lead).
* Enact three immediate day-one rules:
  * **No sole-AI adverse decisions:** AI may never be the sole basis for denying a claim, rescinding coverage, or taking an adverse underwriting action without documented human review.
  * **No customer PII/PHI in public AI tools.**
  * **No unvetted vendor AI toggles:** Business units may not switch on "AI features" in existing SaaS platforms without Risk/Legal sign-off.

### Step 3: Launch a "Safe Yes" Enterprise Tool + AI Literacy Training (Days 30–60)
* Follow the *AXA Secure GPT* model: deploy **one approved, zero-data-retention enterprise AI workspace** (e.g., enterprise Microsoft Copilot, ChatGPT Enterprise, or Claude Enterprise configured for EU/U.S. data residency) while blocking unapproved public GenAI uploads.
* Require a **45-minute role-based training** before granting access (satisfying EU AI Act Article 4 AI literacy obligations and reducing shadow AI).

### Step 4: Upgrade Vendor Procurement & Pilot-Audit One Core Model (Days 60–90)
* Add a standard **AI Vendor Addendum** to renewals and new contracts requiring: zero training on our data, model explainability documentation, bias-testing results, incident notice, and regulatory audit cooperation (NAIC + EU AI Act readiness).
* Pick **one live high-impact model** (e.g., claims triage or fraud scoring) and run a template review covering data quality, unfair-discrimination/proxy-bias testing, drift monitoring, and human-override logs before scaling the process across the inventory.

---

## 5. Key Metrics for the Board to Track Quarterly

1. **100% of production & vendor AI models** logged and risk-tiered in the central inventory.
2. **% of high-impact models** tested for unfair discrimination/bias, drift, and explainability.
3. **% of staff** (Ohio + France) who have completed mandatory AI literacy training.
4. **% of critical AI vendors** under updated AI contract addenda.
