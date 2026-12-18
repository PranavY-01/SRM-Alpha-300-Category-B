from .database import Base
from sqlalchemy import TIMESTAMP, Column, Integer, String, Boolean, text

class Post(Base):
    __tablename__ = "post"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    contents = Column(String, nullable=False)
    is_published = Column(Boolean, server_default='TRUE', nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False)