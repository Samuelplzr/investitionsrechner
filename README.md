# Investitionsrechner

🇬🇧 Python study project for dynamic investment appraisal using **FastAPI** and **SQLite**. Connects theoretical Business Administration with practical coding skills.

🇩🇪 Python-Studienprojekt zur dynamischen Investitionsrechnung (**Kapitalwert**, **Amortisation**, **Interner Zinsfuß**) mit **FastAPI** und **SQLite**. Verbindet Theorie aus BWL-Vorlesungen mit praktischem Coding.

## Run / Starten
```bash
git clone [https://github.com/Samuelplzr/investitionsrechner.git](https://github.com/Samuelplzr/investitionsrechner.git)
cd investitionsrechner
python -m venv venv && .\venv\Scripts\Activate.ps1
pip install "fastapi[standard]"
fastapi dev src/api.py
