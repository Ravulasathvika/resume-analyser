import re
import nltk
from nltk.corpus import stopwords


def _ensure_nltk_data():
    try:
        stopwords.words("english")
    except LookupError:
        nltk.download("stopwords", quiet=True)
        nltk.download("punkt", quiet=True)



SKILLS_LIST = [
    
    "python", "java", "javascript", "typescript", "c++", "c#", "ruby", "go",
    "scala", "kotlin", "swift", "php", "r", "matlab", "bash", "shell",

  
    "machine learning", "deep learning", "nlp", "natural language processing",
    "computer vision", "data science", "data analysis", "statistics",
    "tensorflow", "pytorch", "keras", "scikit-learn", "xgboost", "pandas",
    "numpy", "scipy", "matplotlib", "seaborn", "plotly", "feature engineering",
    "model deployment", "mlflow", "a/b testing",

   
    "sql", "mysql", "postgresql", "mongodb", "redis", "cassandra",
    "elasticsearch", "sqlite", "oracle", "dynamodb",


    "react", "angular", "vue", "node.js", "django", "flask", "fastapi",
    "spring boot", "rest api", "graphql", "next.js", "tailwind css", "html", "css",

    
    "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ansible",
    "ci/cd", "jenkins", "github actions", "linux", "nginx", "microservices",

    
    "spark", "hadoop", "kafka", "airflow", "etl", "tableau", "power bi",
    "excel", "business intelligence", "data visualization", "looker",

    
    "git", "jira", "agile", "scrum", "postman", "prometheus", "grafana",
    "rabbitmq", "sagemaker", "vertex ai",
]


def preprocess_text(text: str) -> str:
    
    _ensure_nltk_data()

    
    text = text.lower()

    
    text = re.sub(r"[^a-z0-9\s\+\#\/\.]", " ", text)

    
    text = re.sub(r"\s+", " ", text).strip()

    
    stop_words = set(stopwords.words("english"))
    words = text.split()
    words = [w for w in words if w not in stop_words]

    return " ".join(words)


def extract_skills(text: str, skills_list: list = None) -> list:
    
    if skills_list is None:
        skills_list = SKILLS_LIST

    text_lower = text.lower()
    found = []
    for skill in skills_list:
        
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text_lower):
            found.append(skill)

    return sorted(set(found))
