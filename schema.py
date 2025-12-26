from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class matched_level(Base):
    __tablename__ = "matched_level"

    id = Column(Integer, primary_key=True) 
    login = Column(String, nullable=False)          
    node_id = Column(String)

    avatar_url = Column(String)
    gravatar_id = Column(String)

    url = Column(String)
    html_url = Column(String)
    followers_url = Column(String)
    following_url = Column(String)

    subscriptions_url = Column(String)
    organizations_url = Column(String)
    repos_url = Column(String)
    received_events_url = Column(String)

    gists_url = Column(String)
    starred_url = Column(String)
    events_url = Column(String)

    type = Column(String)                         
    score = Column(Integer)
    site_admin = Column(Boolean, default=False)
