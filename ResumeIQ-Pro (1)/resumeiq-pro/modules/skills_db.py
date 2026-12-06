"""Skill taxonomy used by the NLP skill extractor.

Each entry:  key -> (display name, short radar label, [aliases])
Aliases are matched case-insensitively on word boundaries.
"""

SKILLS = {
    # Languages
    "python": ("Python", "Python", ["python", "python3", "py"]),
    "java": ("Java", "Java", ["java"]),
    "cpp": ("C++", "C++", ["c++", "cpp"]),
    "javascript": ("JavaScript", "JS", ["javascript", "js", "es6", "ecmascript"]),
    "typescript": ("TypeScript", "TS", ["typescript"]),
    "sql": ("SQL", "SQL", ["sql", "t-sql", "pl/sql", "sql queries"]),
    "bash": ("Bash / Shell", "Bash", ["bash", "shell scripting", "shell script"]),
    # AI / ML
    "machine_learning": ("Machine Learning", "ML", ["machine learning", "ml", "supervised learning", "unsupervised learning", "predictive modeling", "predictive modelling"]),
    "deep_learning": ("Deep Learning", "DL", ["deep learning", "neural network", "neural networks", "cnn", "rnn", "lstm"]),
    "nlp": ("NLP", "NLP", ["nlp", "natural language processing", "text mining", "text classification", "sentiment analysis", "named entity recognition", "ner"]),
    "computer_vision": ("Computer Vision", "CV", ["computer vision", "image processing", "object detection", "image classification", "image segmentation", "yolo"]),
    "genai": ("Generative AI", "GenAI", ["generative ai", "genai", "gen ai", "gemini", "openai", "gpt", "chatgpt"]),
    "llm": ("LLMs", "LLM", ["llm", "llms", "large language model", "large language models", "fine-tuning", "fine tuning"]),
    "rag": ("RAG", "RAG", ["rag", "retrieval augmented generation", "retrieval-augmented generation"]),
    "prompt_engineering": ("Prompt Engineering", "Prompts", ["prompt engineering", "prompt design", "prompting"]),
    "langchain": ("LangChain", "LangChain", ["langchain", "llamaindex", "llama index"]),
    "transformers": ("Transformers", "Transformers", ["transformers", "transformer models", "bert", "sbert", "sentence transformers", "sentence-transformers", "roberta", "attention mechanism"]),
    "huggingface": ("Hugging Face", "HF", ["hugging face", "huggingface"]),
    "vector_db": ("Vector Databases", "VectorDB", ["vector database", "vector databases", "faiss", "pinecone", "chromadb", "chroma", "weaviate", "milvus"]),
    "tensorflow": ("TensorFlow", "TensorFlow", ["tensorflow", "tf2"]),
    "pytorch": ("PyTorch", "PyTorch", ["pytorch", "torch"]),
    "keras": ("Keras", "Keras", ["keras"]),
    "scikit_learn": ("Scikit-learn", "Sklearn", ["scikit-learn", "scikit learn", "sklearn"]),
    "opencv": ("OpenCV", "OpenCV", ["opencv", "cv2"]),
    # Data
    "pandas": ("Pandas", "Pandas", ["pandas"]),
    "numpy": ("NumPy", "NumPy", ["numpy"]),
    "data_viz": ("Data Visualization", "Viz", ["data visualization", "data visualisation", "matplotlib", "seaborn", "plotly", "dashboards"]),
    "tableau": ("Tableau", "Tableau", ["tableau"]),
    "power_bi": ("Power BI", "Power BI", ["power bi", "powerbi"]),
    "excel": ("Excel", "Excel", ["excel", "microsoft excel", "advanced excel"]),
    "data_prep": ("Data Preprocessing", "Data Prep", ["data preprocessing", "data pre-processing", "data cleaning", "data preparation", "data wrangling", "data prep", "preprocessing", "data cleansing"]),
    "feature_engineering": ("Feature Engineering", "Features", ["feature engineering", "feature selection", "feature extraction"]),
    "statistics": ("Statistics", "Stats", ["statistics", "statistical analysis", "hypothesis testing", "probability", "regression analysis"]),
    "time_series": ("Time Series", "TimeSeries", ["time series", "time-series", "forecasting", "arima"]),
    "ab_testing": ("A/B Testing", "A/B", ["a/b testing", "ab testing", "a/b test", "experimentation"]),
    # MLOps / DevOps
    "mlops": ("MLOps", "MLOps", ["mlops", "ml ops", "ml pipeline", "ml pipelines", "model monitoring", "experiment tracking", "mlflow", "kubeflow", "dvc"]),
    "docker": ("Docker", "Docker", ["docker", "dockerfile", "docker compose", "containerization", "containerisation"]),
    "kubernetes": ("Kubernetes", "K8s", ["kubernetes", "k8s", "helm"]),
    "model_deployment": ("Model Deployment", "Deploy", ["model deployment", "deployed models", "deploying models", "model serving", "ml deployment", "inference api", "deployed on render", "deployed on heroku", "deploy models", "deployed ml", "deployed machine learning"]),
    "ci_cd": ("CI/CD", "CI/CD", ["ci/cd", "cicd", "continuous integration", "jenkins", "gitlab ci", "continuous deployment"]),
    "github_actions": ("GitHub Actions", "Actions", ["github actions"]),
    "git": ("Git", "Git", ["git", "github", "gitlab", "bitbucket", "version control"]),
    "linux": ("Linux", "Linux", ["linux", "ubuntu", "unix"]),
    "terraform": ("Terraform", "Terraform", ["terraform", "infrastructure as code", "iac", "ansible"]),
    "aws": ("AWS", "AWS", ["aws", "amazon web services", "ec2", "s3", "sagemaker", "lambda"]),
    "azure": ("Azure", "Azure", ["azure", "microsoft azure"]),
    "gcp": ("Google Cloud", "GCP", ["gcp", "google cloud", "vertex ai", "bigquery"]),
    # Backend / web
    "flask": ("Flask", "Flask", ["flask"]),
    "fastapi": ("FastAPI", "FastAPI", ["fastapi"]),
    "django": ("Django", "Django", ["django", "django rest framework", "drf"]),
    "rest_api": ("REST APIs", "REST", ["rest api", "rest apis", "restful", "restful api", "restful apis", "api development", "graphql"]),
    "microservices": ("Microservices", "Microservices", ["microservices", "microservice"]),
    "html": ("HTML", "HTML", ["html", "html5"]),
    "css": ("CSS", "CSS", ["css", "css3", "tailwind", "bootstrap", "sass"]),
    "react": ("React", "React", ["react", "react.js", "reactjs", "next.js", "nextjs", "redux"]),
    "nodejs": ("Node.js", "Node", ["node.js", "nodejs", "node", "express.js", "expressjs"]),
    # Databases / big data
    "postgresql": ("PostgreSQL", "Postgres", ["postgresql", "postgres"]),
    "mysql": ("MySQL", "MySQL", ["mysql", "mariadb"]),
    "mongodb": ("MongoDB", "MongoDB", ["mongodb", "mongo"]),
    "redis": ("Redis", "Redis", ["redis"]),
    "spark": ("Apache Spark", "Spark", ["spark", "pyspark", "apache spark"]),
    "airflow": ("Airflow", "Airflow", ["airflow", "apache airflow"]),
    "etl": ("ETL", "ETL", ["etl", "elt", "data pipeline", "data pipelines"]),
    "kafka": ("Kafka", "Kafka", ["kafka", "apache kafka"]),
    "hadoop": ("Hadoop", "Hadoop", ["hadoop", "hive", "hdfs"]),
    # Mobile / testing / security / process
    "spring": ("Spring Boot", "Spring", ["spring boot", "spring", "hibernate", "spring mvc"]),
    "kotlin": ("Kotlin", "Kotlin", ["kotlin"]),
    "android": ("Android", "Android", ["android", "android studio", "jetpack compose"]),
    "flutter": ("Flutter", "Flutter", ["flutter", "dart", "react native"]),
    "networking": ("Networking", "Network", ["networking", "tcp/ip", "dns", "firewall", "firewalls", "vpn", "network security"]),
    "cybersecurity": ("Cybersecurity", "Security", ["cybersecurity", "cyber security", "ethical hacking", "penetration testing", "pentesting", "owasp", "siem", "vulnerability assessment", "information security"]),
    "testing": ("Software Testing", "Testing", ["software testing", "test automation", "unit testing", "unit tests", "pytest", "junit", "manual testing", "qa", "quality assurance", "integration testing", "postman"]),
    "selenium": ("Selenium", "Selenium", ["selenium", "cypress", "playwright", "appium"]),
    "agile": ("Agile / Scrum", "Agile", ["agile", "scrum", "kanban", "jira"]),
    # CS fundamentals
    "dsa": ("Data Structures & Algorithms", "DSA", ["data structures", "algorithms", "dsa"]),
    "system_design": ("System Design", "Sys Design", ["system design", "distributed systems"]),
}

# Skill implications (conservative): having the key implies the values.
IMPLIES = {
    "tensorflow": ["deep_learning", "machine_learning"],
    "pytorch": ["deep_learning", "machine_learning"],
    "keras": ["deep_learning", "machine_learning"],
    "deep_learning": ["machine_learning"],
    "scikit_learn": ["machine_learning"],
    "transformers": ["nlp"],
    "huggingface": ["nlp"],
    "llm": ["genai"],
    "opencv": ["computer_vision"],
}


def display(key: str) -> str:
    return SKILLS.get(key, (key.replace("_", " ").title(),))[0]


def short(key: str) -> str:
    entry = SKILLS.get(key)
    return entry[1] if entry else key.replace("_", " ").title()
