import time
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# -----------------------
# Database URLs
# -----------------------
MASTER_DB_URL = (
    "mssql+pyodbc://sa:YourStrong!Passw0rd@mssql:1433/master"
    "?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes"
)

DATABASE_URL = (
    "mssql+pyodbc://sa:YourStrong!Passw0rd@mssql:1433/UniversityFeedback"
    "?driver=ODBC+Driver+18+for+SQL+Server&TrustServerCertificate=yes"
)

# -----------------------
# Retry loop to ensure database exists
# -----------------------
for i in range(15):
    try:
        master_engine = create_engine(MASTER_DB_URL)
        with master_engine.connect().execution_options(isolation_level="AUTOCOMMIT") as conn:
            conn.execute(text(
                "IF DB_ID('UniversityFeedback') IS NULL CREATE DATABASE UniversityFeedback"
            ))
        print("Database ensured!")
        break
    except OperationalError:
        print(f"SQL Server not ready, retrying... ({i+1}/15)")
        time.sleep(5)
else:
    raise Exception("Cannot connect to SQL Server after multiple attempts")

# -----------------------
# Connect to the actual database
# -----------------------
engine = create_engine(DATABASE_URL, echo=True)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


# -----------------------
# Initialize database (create tables + seed)
# -----------------------
def init_db():
    # Import models here to avoid circular import
    from models import Student, Course, Feedback

    # Create tables
    Base.metadata.create_all(bind=engine)
    print("Tables created/verified in UniversityFeedback!")

    # Seed data if empty
    with Session(engine) as session:
        # Seed courses
        if session.query(Course).count() == 0:
            courses = [
                Course(Name="Math 101", Professor="Dr. Smith"),
                Course(Name="Physics 201", Professor="Dr. Johnson"),
                Course(Name="Chemistry 101", Professor="Dr. Lee"),
                Course(Name="History 101", Professor="Dr. Brown"),
            ]
            session.add_all(courses)
            print("Seeded default courses!")

        # Seed students
        if session.query(Student).count() == 0:
            students = [
                Student(Name="Alice", Email="alice@example.com"),
                Student(Name="Bob", Email="bob@example.com"),
                Student(Name="Charlie", Email="charlie@example.com"),
            ]
            session.add_all(students)
            print("Seeded default students!")

        session.commit()