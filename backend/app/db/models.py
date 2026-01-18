import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from .database import Base


class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    otp_codes = relationship("OTPCode", back_populates="user", cascade="all, delete-orphan")
    hifz_entries = relationship("HifzEntry", back_populates="user", cascade="all, delete-orphan")


class OTPCode(Base):
    __tablename__ = "otp_codes"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    code_hash = Column(String(64), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    used = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="otp_codes")


class HifzEntry(Base):
    __tablename__ = "hifz_entries"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    date = Column(DateTime, nullable=False)
    entry_type = Column(String(20), nullable=False)  # sabaq, sabaq_para, dohar
    surah = Column(String(100), nullable=False)
    from_ayah = Column(Integer, nullable=False)
    to_ayah = Column(Integer, nullable=False)
    mistakes = Column(Integer, default=0)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="hifz_entries")


class VolunteerApplication(Base):
    __tablename__ = "volunteer_applications"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(50), nullable=True)
    interest = Column(String(100), nullable=False)
    experience = Column(Text, nullable=True)
    availability = Column(String(100), nullable=True)
    message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class OrganizationStats(Base):
    __tablename__ = "organization_stats"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    student_count = Column(Integer, default=1250)
    teacher_count = Column(Integer, default=45)
    volunteer_count = Column(Integer, default=200)
    communities_served = Column(Integer, default=25)
