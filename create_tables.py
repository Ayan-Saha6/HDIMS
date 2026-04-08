from app.database import engine, Base
from app.models import user  # IMPORTANT

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")