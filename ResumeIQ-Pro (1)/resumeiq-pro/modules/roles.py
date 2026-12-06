"""Target job roles, required skills and learning-roadmap content."""

from .skills_db import display

ROLES = {
    "AI Engineer": {
        "required": ["python", "machine_learning", "deep_learning", "nlp", "sql", "git",
                     "data_prep", "tensorflow", "mlops", "docker", "model_deployment"],
        "nice": ["pytorch", "llm", "genai", "fastapi", "flask", "aws", "transformers", "rag", "langchain"],
        "description": "Builds, trains and deploys artificial intelligence applications using machine learning, "
                       "deep learning and natural language processing, and ships models to production APIs.",
    },
    "Machine Learning Engineer": {
        "required": ["python", "machine_learning", "scikit_learn", "deep_learning", "sql", "git", "data_prep",
                     "feature_engineering", "mlops", "docker", "model_deployment", "pandas", "numpy"],
        "nice": ["tensorflow", "pytorch", "kubernetes", "aws", "ci_cd", "airflow"],
        "description": "Designs machine learning pipelines, trains and evaluates models, performs feature "
                       "engineering and productionises models with MLOps practices.",
    },
    "Data Scientist": {
        "required": ["python", "statistics", "machine_learning", "sql", "pandas", "numpy", "data_prep", "data_viz"],
        "nice": ["scikit_learn", "feature_engineering", "ab_testing", "time_series", "tableau", "power_bi",
                 "deep_learning", "git"],
        "description": "Analyses data, applies statistics and predictive modeling, builds visualizations and "
                       "communicates insights to drive business decisions.",
    },
    "NLP Engineer": {
        "required": ["python", "nlp", "machine_learning", "deep_learning", "transformers", "huggingface",
                     "pytorch", "sql", "git"],
        "nice": ["llm", "rag", "langchain", "docker", "fastapi", "tensorflow", "vector_db"],
        "description": "Develops natural language processing systems such as text classification, named entity "
                       "recognition, semantic search and language model applications using transformers.",
    },
    "Generative AI Engineer": {
        "required": ["python", "llm", "genai", "prompt_engineering", "langchain", "rag", "vector_db",
                     "transformers", "fastapi", "git", "docker"],
        "nice": ["pytorch", "huggingface", "aws", "mlops"],
        "description": "Builds generative AI products with large language models, prompt engineering, "
                       "retrieval augmented generation and vector databases.",
    },
    "Computer Vision Engineer": {
        "required": ["python", "computer_vision", "opencv", "deep_learning", "pytorch", "tensorflow",
                     "numpy", "git", "docker"],
        "nice": ["model_deployment", "cpp", "mlops", "aws"],
        "description": "Creates image and video understanding systems including object detection, "
                       "classification and segmentation using deep learning and OpenCV.",
    },
    "Data Analyst": {
        "required": ["sql", "excel", "python", "pandas", "data_viz", "statistics", "power_bi", "tableau"],
        "nice": ["etl", "ab_testing", "git"],
        "description": "Queries databases, cleans data and builds dashboards and reports that explain "
                       "business performance using SQL, Excel and visualization tools.",
    },
    "Data Engineer": {
        "required": ["python", "sql", "etl", "airflow", "spark", "aws", "docker", "git", "postgresql"],
        "nice": ["kafka", "hadoop", "kubernetes", "terraform", "ci_cd"],
        "description": "Designs and maintains scalable data pipelines, warehouses and ETL workflows "
                       "using Spark, Airflow, SQL and cloud platforms.",
    },
    "Backend Developer": {
        "required": ["python", "rest_api", "sql", "git", "docker", "postgresql", "linux"],
        "nice": ["flask", "fastapi", "django", "redis", "aws", "ci_cd", "microservices"],
        "description": "Builds server side applications, REST APIs and database backed services "
                       "with Python frameworks, containers and cloud deployment.",
    },
    "Full Stack Developer": {
        "required": ["javascript", "html", "css", "react", "nodejs", "rest_api", "sql", "git", "python"],
        "nice": ["typescript", "mongodb", "docker", "aws", "ci_cd"],
        "description": "Develops complete web applications covering responsive frontends, backend APIs "
                       "and databases using JavaScript, React and Node.js.",
    },
    "DevOps Engineer": {
        "required": ["linux", "docker", "kubernetes", "ci_cd", "git", "aws", "terraform", "bash",
                     "github_actions", "python"],
        "nice": ["azure", "gcp", "mlops"],
        "description": "Automates build, test and deployment pipelines and manages cloud infrastructure "
                       "with containers, Kubernetes and infrastructure as code.",
    },
    "Python Developer": {
        "required": ["python", "git", "sql", "rest_api", "flask", "dsa", "linux"],
        "nice": ["django", "fastapi", "docker", "postgresql", "testing", "aws"],
        "description": "Writes clean, tested Python applications, scripts and web services using frameworks such as "
                       "Flask or Django, relational databases and version control.",
    },
    "Software Engineer": {
        "required": ["dsa", "python", "git", "sql", "rest_api", "system_design", "testing"],
        "nice": ["java", "cpp", "docker", "aws", "microservices", "ci_cd"],
        "description": "Designs, builds and tests reliable software using data structures, algorithms, APIs, "
                       "databases and sound system design practices.",
    },
    "Frontend Developer": {
        "required": ["html", "css", "javascript", "react", "typescript", "git", "rest_api", "testing"],
        "nice": ["nodejs", "ci_cd", "agile"],
        "description": "Builds responsive, accessible user interfaces with HTML, CSS, JavaScript and React, "
                       "consuming REST APIs and writing component tests.",
    },
    "Java Developer": {
        "required": ["java", "spring", "sql", "rest_api", "git", "mysql", "microservices", "dsa"],
        "nice": ["docker", "kubernetes", "postgresql", "testing", "aws", "ci_cd"],
        "description": "Develops enterprise backend services with Java and Spring Boot, REST APIs, "
                       "relational databases and microservice architecture.",
    },
    "Android Developer": {
        "required": ["kotlin", "java", "android", "rest_api", "git", "sql", "testing"],
        "nice": ["flutter", "ci_cd", "agile"],
        "description": "Creates native Android applications with Kotlin and Jetpack Compose, integrates REST APIs "
                       "and local databases, and publishes apps to the Play Store.",
    },
    "Flutter Developer": {
        "required": ["flutter", "android", "rest_api", "git", "sql", "testing"],
        "nice": ["kotlin", "ci_cd", "agile"],
        "description": "Builds cross platform mobile apps with Flutter and Dart, connects them to REST APIs "
                       "and manages app state and local storage.",
    },
    "Cloud Engineer": {
        "required": ["aws", "azure", "linux", "networking", "docker", "kubernetes", "terraform", "ci_cd"],
        "nice": ["gcp", "bash", "python", "github_actions"],
        "description": "Designs and operates secure, scalable cloud infrastructure on AWS and Azure using "
                       "containers, Kubernetes, networking and infrastructure as code.",
    },
    "Cybersecurity Analyst": {
        "required": ["cybersecurity", "networking", "linux", "python", "bash", "sql"],
        "nice": ["aws", "docker", "git", "agile"],
        "description": "Monitors systems for threats, performs vulnerability assessments and penetration testing, "
                       "and hardens networks and applications against attacks.",
    },
    "QA / Test Automation Engineer": {
        "required": ["testing", "selenium", "python", "sql", "git", "ci_cd", "rest_api"],
        "nice": ["java", "docker", "agile"],
        "description": "Designs automated test suites with Selenium and Pytest, performs API testing and "
                       "integrates tests into CI/CD pipelines to ensure software quality.",
    },
    "Business Intelligence Analyst": {
        "required": ["sql", "power_bi", "tableau", "excel", "data_viz", "etl", "statistics"],
        "nice": ["python", "pandas", "mysql", "postgresql", "ab_testing"],
        "description": "Turns business data into dashboards and reports with SQL, Power BI and Tableau, "
                       "building ETL workflows and tracking key performance metrics.",
    },
    "MLOps Engineer": {
        "required": ["python", "mlops", "docker", "kubernetes", "ci_cd", "model_deployment", "aws", "git", "airflow"],
        "nice": ["terraform", "github_actions", "fastapi", "linux", "spark"],
        "description": "Automates training, deployment and monitoring of machine learning models using "
                       "containers, Kubernetes, CI/CD pipelines and workflow orchestration.",
    },
    "AI Research Scientist": {
        "required": ["python", "deep_learning", "pytorch", "machine_learning", "statistics", "numpy", "nlp", "git"],
        "nice": ["computer_vision", "transformers", "tensorflow", "llm", "huggingface", "cpp"],
        "description": "Researches and prototypes new deep learning methods, runs experiments, reads and "
                       "reproduces papers, and publishes findings using PyTorch.",
    },
    "Database Administrator": {
        "required": ["sql", "mysql", "postgresql", "mongodb", "linux", "bash", "etl"],
        "nice": ["aws", "redis", "python", "docker"],
        "description": "Installs, tunes, secures and backs up relational and NoSQL databases, "
                       "ensuring performance, availability and data integrity.",
    },
    "Prompt Engineer": {
        "required": ["prompt_engineering", "llm", "genai", "python", "nlp", "langchain"],
        "nice": ["rag", "vector_db", "fastapi", "transformers"],
        "description": "Designs, tests and evaluates prompts and LLM workflows, builds generative AI "
                       "applications and improves output quality and reliability.",
    },
    "Site Reliability Engineer": {
        "required": ["linux", "kubernetes", "docker", "ci_cd", "python", "bash", "aws", "terraform"],
        "nice": ["gcp", "github_actions", "microservices"],
        "description": "Keeps production systems reliable and scalable through automation, monitoring, "
                       "incident response and infrastructure as code.",
    },
}

DEFAULT_ROLE = "AI Engineer"


def role_document(role: str) -> str:
    """Text used as the 'job description' for TF-IDF / semantic matching."""
    data = ROLES[role]
    names = [display(k) for k in data["required"]] * 2 + [display(k) for k in data["nice"]]
    return f"{role}. {data['description']} Skills: " + ", ".join(names) + "."


# skill key -> (roadmap step title, [two learning bullets])
LEARN = {
    "mlops": ("MLOps Basics", ["ML pipeline", "Experiment tracking"]),
    "docker": ("Docker & Deploy", ["Docker fundamentals", "Containerize your app"]),
    "model_deployment": ("Model Deployment", ["Deploy with Flask/FastAPI", "Use Render / AWS"]),
    "kubernetes": ("Kubernetes Basics", ["Pods, services, deployments", "Run a local cluster"]),
    "aws": ("AWS Fundamentals", ["EC2, S3 and IAM basics", "Deploy an app on AWS"]),
    "azure": ("Azure Fundamentals", ["App Service and storage", "Deploy a container"]),
    "gcp": ("Google Cloud Basics", ["Cloud Run and storage", "Vertex AI intro"]),
    "sql": ("SQL Essentials", ["Joins and aggregations", "Window functions practice"]),
    "git": ("Git & GitHub", ["Branching and pull requests", "Publish projects on GitHub"]),
    "nlp": ("NLP Foundations", ["Tokenization, TF-IDF, embeddings", "Build a text classifier"]),
    "deep_learning": ("Deep Learning", ["Neural network basics", "Train a CNN / RNN"]),
    "tensorflow": ("TensorFlow & Keras", ["Build models with Keras", "Save and serve a model"]),
    "pytorch": ("PyTorch Basics", ["Tensors and autograd", "Train a custom model"]),
    "data_prep": ("Data Preprocessing", ["Cleaning and missing values", "Scaling and encoding"]),
    "feature_engineering": ("Feature Engineering", ["Feature selection", "Encoding and scaling"]),
    "statistics": ("Statistics", ["Distributions and testing", "Regression analysis"]),
    "scikit_learn": ("Scikit-learn", ["Pipelines and model selection", "Cross-validation"]),
    "transformers": ("Transformers", ["Attention and BERT basics", "Fine-tune a model"]),
    "huggingface": ("Hugging Face", ["Pipelines and tokenizers", "Fine-tune and share a model"]),
    "llm": ("LLM Applications", ["Prompting and APIs", "Build a Gemini powered app"]),
    "genai": ("Generative AI", ["Generative AI concepts", "Build a Gemini powered app"]),
    "rag": ("RAG Systems", ["Chunking and embeddings", "Build a document Q&A bot"]),
    "langchain": ("LangChain", ["Chains and agents", "Tool calling"]),
    "vector_db": ("Vector Databases", ["Embeddings and indexing", "FAISS / Chroma project"]),
    "prompt_engineering": ("Prompt Engineering", ["Prompt patterns", "Evaluate prompt quality"]),
    "computer_vision": ("Computer Vision", ["Image classification", "Object detection project"]),
    "opencv": ("OpenCV", ["Image processing basics", "Real-time video demo"]),
    "fastapi": ("FastAPI", ["Build REST endpoints", "Validation with Pydantic"]),
    "flask": ("Flask", ["Routes and templates", "Build a small web app"]),
    "rest_api": ("REST APIs", ["Design clean endpoints", "Authentication basics"]),
    "ci_cd": ("CI/CD", ["GitHub Actions workflow", "Automated tests and deploy"]),
    "github_actions": ("GitHub Actions", ["Write a workflow", "Automate tests"]),
    "linux": ("Linux & Shell", ["Command line fluency", "Process and permissions"]),
    "terraform": ("Infrastructure as Code", ["Terraform basics", "Provision a cloud VM"]),
    "airflow": ("Apache Airflow", ["DAGs and operators", "Schedule a pipeline"]),
    "spark": ("Apache Spark", ["PySpark DataFrames", "Process a large dataset"]),
    "etl": ("ETL Pipelines", ["Extract, transform, load", "Build a small pipeline"]),
    "pandas": ("Pandas", ["DataFrames and grouping", "Clean a messy dataset"]),
    "numpy": ("NumPy", ["Arrays and broadcasting", "Vectorised computation"]),
    "data_viz": ("Data Visualization", ["Matplotlib and Seaborn", "Build a dashboard"]),
    "power_bi": ("Power BI", ["Data modelling", "Publish a dashboard"]),
    "tableau": ("Tableau", ["Charts and dashboards", "Publish a workbook"]),
    "excel": ("Advanced Excel", ["Pivot tables", "Lookup formulas"]),
    "react": ("React", ["Components and hooks", "Build a single page app"]),
    "javascript": ("JavaScript", ["ES6 fundamentals", "Async and fetch"]),
    "nodejs": ("Node.js", ["Express server", "Connect to a database"]),
    "html": ("HTML", ["Semantic markup", "Accessible forms"]),
    "css": ("CSS", ["Flexbox and grid", "Responsive design"]),
    "postgresql": ("PostgreSQL", ["Schema design", "Indexes and queries"]),
    "spring": ("Spring Boot", ["Controllers and services", "Build a REST API"]),
    "kotlin": ("Kotlin", ["Language fundamentals", "Build a small Android app"]),
    "android": ("Android Development", ["Activities and Jetpack Compose", "Publish a demo app"]),
    "flutter": ("Flutter & Dart", ["Widgets and state management", "Build a cross platform app"]),
    "networking": ("Networking Basics", ["TCP/IP, DNS, HTTP", "Subnets and firewalls"]),
    "cybersecurity": ("Cybersecurity Basics", ["OWASP Top 10", "Hands-on labs (TryHackMe)"]),
    "testing": ("Software Testing", ["Unit and integration tests", "Write tests with Pytest"]),
    "selenium": ("Test Automation", ["Selenium / Playwright basics", "Automate a web flow"]),
    "agile": ("Agile & Scrum", ["Sprints and standups", "Track work in Jira"]),
    "dsa": ("Data Structures & Algorithms", ["Arrays, trees, graphs", "Solve problems daily"]),
    "system_design": ("System Design", ["Scalability basics", "Design a URL shortener"]),
    "typescript": ("TypeScript", ["Types and interfaces", "Migrate a JS project"]),
    "mongodb": ("MongoDB", ["Documents and queries", "Indexes and aggregation"]),
    "mysql": ("MySQL", ["Schema design", "Indexes and joins"]),
    "redis": ("Redis", ["Caching patterns", "Add a cache to an API"]),
    "bash": ("Bash Scripting", ["Shell scripting basics", "Automate a task"]),
}

FINAL_STEP = ("Build & Showcase", ["End-to-end project", "Update resume & GitHub"])


def learn_for(key: str):
    if key in LEARN:
        return LEARN[key]
    name = display(key)
    return (f"{name} Essentials", [f"Learn core {name} concepts", f"Build a mini project with {name}"])
