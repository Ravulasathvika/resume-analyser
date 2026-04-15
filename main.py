import sys
import os
import pandas as pd
sys.path.insert(0, os.path.dirname(__file__))

from src.extractor import extract_text_from_pdf
from src.matcher import match_against_all_jobs


def print_separator(char="─", width=60):
    print(char * width)


def main():
    
    RESUME_PATH = "data/resumes/resume.pdf"  
    JOBS_CSV = "data/jobs.csv"

    print_separator("═")
    print("           RESUME ANALYZER & JOB MATCHER  ")
    print_separator("═")

   
    if not os.path.exists(RESUME_PATH):
        print(f"\n  Resume not found at '{RESUME_PATH}'")
        print("   Please place your PDF resume at that path and try again.")
        sys.exit(1)

    if not os.path.exists(JOBS_CSV):
        print(f"  Jobs CSV not found at '{JOBS_CSV}'")
        sys.exit(1)

    print(f"\n Loading resume: {RESUME_PATH}")
    resume_text = extract_text_from_pdf(RESUME_PATH)

    print(f" Loading jobs from: {JOBS_CSV}")
    jobs_df = pd.read_csv(JOBS_CSV)

    
    print("\n Analyzing and ranking jobs...\n")
    results = match_against_all_jobs(resume_text, jobs_df)

   
    for rank, res in enumerate(results, start=1):
        print_separator()
        print(f"  #{rank}  {res['title']}")
        print(f"  Match Score : {res['score']}%")
        print(f"\n  Your Skills : {', '.join(res['resume_skills']) or 'None detected'}")
        print(f"\n  Job Requires: {', '.join(res['job_skills']) or 'None detected'}")
        print(f"\n   Missing   : {', '.join(res['missing_skills']) or ' None! Great fit.'}")
        print()

    print_separator("═")
    print(f"   Best Match: {results[0]['title']} ({results[0]['score']}%)")
    print_separator("═")


if __name__ == "__main__":
    main()
