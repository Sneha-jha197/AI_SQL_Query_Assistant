from app.database.connection import Base, engine
from app.database import models

# Create all tables
Base.metadata.create_all(bind=engine)

print("Database and tables created successfully!")