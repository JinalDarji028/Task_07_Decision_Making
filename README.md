# Task 07 – Actionable Report for Decision Makers

This repository contains my work for **Research Task 07** as part of the SU OPT Research program.  
The task is to **document the workflow of creating an actionable report** for human decision makers, based on prior LLM outputs and structured data analysis.

---

## 📌 Purpose
The main goal of this task is not only to produce results, but to **document the entire research workflow**:
- Collecting and cleaning data  
- Reproducing descriptive statistics  
- Adding uncertainty estimates  
- Running fairness and sanity checks  
- Using LLM-generated narratives (with proper labeling)  
- Producing a tiered set of actionable recommendations  

---

## 📂 Repository Structure

```
Task_07_Decision_Making/
│
├─ README.md                  ← This file
├─ STAKEHOLDER_REPORT.md      ← Final stakeholder-facing report
├─ requirements.txt           ← Dependencies
├─ .gitignore
│
├─ data/
│  ├─ raw/                    ← Original dataset(s)
│  └─ processed/              ← Cleaned datasets
│
├─ notebooks/
│  └─ 01_validate_descriptives.ipynb   ← Descriptive stats & plots
│
├─ src/                       ← Python scripts
│  ├─ data_prep.py            ← Cleans raw data
│  ├─ analysis.py             ← Uncertainty analysis
│  └─ fairness.py             ← Fairness/disparity checks
│
├─ outputs/
│  ├─ figures/                ← Plots & charts
│  ├─ tables/                 ← Descriptive tables & metrics
│  └─ llm/                    ← LLM raw + annotated outputs
│
├─ prompts/
│  └─ narrative_prompt.txt    ← LLM prompt(s) used
│
├─ transcripts/
│  └─ session_log.md          ← Log of LLM interactions
│
└─ logs/
   └─ run.log                 ← Script logs
```

---

## ⚙️ Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/Task_07_Decision_Making.git
cd Task_07_Decision_Making
```

### 2. Create a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux
# OR
.venv\Scripts\Activate.ps1  # Windows PowerShell
```

### 3. Install requirements
```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Prepare data
- Place raw dataset into `data/raw/`
- Run:
```bash
python src/data_prep.py
```

### Generate descriptive statistics
- Open `notebooks/01_validate_descriptives.ipynb`
- Run cells to produce tables & figures → saved in `outputs/`

### Uncertainty analysis
- Run bootstrap CI code in the notebook or:
```bash
python src/analysis.py
```

### Fairness checks
```bash
python src/fairness.py
```

### Write the report
- Fill in `STAKEHOLDER_REPORT.md` with findings, figures, recommendations

---

## 📊 Deliverables
- **Data Provenance & Cleaning** → `src/data_prep.py`  
- **Descriptive Statistics** → `notebooks/01_validate_descriptives.ipynb`  
- **Uncertainty Estimates** → Notebook / `analysis.py`  
- **Fairness Checks** → `fairness.py`  
- **Stakeholder Report** → `STAKEHOLDER_REPORT.md`  
- **LLM Documentation** → `/prompts`, `/outputs/llm`, `/transcripts`  

