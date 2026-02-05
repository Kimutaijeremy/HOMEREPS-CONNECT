#!/usr/bin/env python3
"""
Database initialization script for Deliveroo application
Creates tables and inserts demo users
"""

import asyncio
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.database.database import Base, SQLALCHEMY_DATABASE_URL
from app.models.user import User
from app.models.parcel import Parcel
from app.services.auth import get_password_hash
import os
from dotenv import load_dotenv

load_dotenv()

def init_database():
    """Initialize database with tables and demo data"""
    
    # Create engine
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    
    # Create all tables
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully")
    
    # Create session
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Check if users already exist
        existing_users = db.query(User).count()
        if existing_users > 0:
            print(f"Database already has {existing_users} users. Skipping demo data creation.")
            return
        
        # Create demo users
        print("Creating demo users...")
        
        # Admin user
        admin_user = User(
            email="admin@deliveroo.com",
            hashed_password=get_password_hash("admin123"),
            full_name="Admin User",
            is_admin=True,
            is_active=True
        )
        db.add(admin_user)
        
        # Regular user
        regular_user = User(
            email="user@deliveroo.com", 
            hashed_password=get_password_hash("user123"),
            full_name="John Doe",
            is_admin=False,
            is_active=True
        )
        db.add(regular_user)
        
        # Additional test user
        test_user = User(
            email="test@deliveroo.com",
            hashed_password=get_password_hash("test123"), 
            full_name="Test User",
            is_admin=False,
            is_active=True
        )
        db.add(test_user)
        
        db.commit()
        print("✅ Demo users created successfully")
        
        # Create some demo parcels for the regular user
        print("Creating demo parcels...")
        
        demo_parcels = [
            Parcel(
                user_id=regular_user.id,
                pickup_address="Nairobi CBD, Kenya",
                destination_address="Mombasa, Kenya", 
                pickup_lat=-1.2921,
                pickup_lng=36.8219,
                destination_lat=-4.0435,
                destination_lng=39.6682,
                weight_category="medium",
                quote_amount=35.75,
                status="delivered",
                distance_km=480.5,
                duration_mins=390,
                present_location="Delivered to recipient"
            ),
            Parcel(
                user_id=regular_user.id,
                pickup_address="Kisumu, Kenya",
                destination_address="Nakuru, Kenya",
                pickup_lat=-0.0917,
                pickup_lng=34.7680,
                destination_lat=-0.3031,
                destination_lng=36.0800,
                weight_category="small", 
                quote_amount=25.50,
                status="in_transit",
                distance_km=150.2,
                duration_mins=180,
                present_location="En route to Nakuru"
            ),
            Parcel(
                user_id=regular_user.id,
                pickup_address="Eldoret, Kenya", 
                destination_address="Nairobi, Kenya",
                pickup_lat=0.5143,
                pickup_lng=35.2697,
                destination_lat=-1.2921,
                destination_lng=36.8219,
                weight_category="large",
                quote_amount=45.90,
                status="pending",
                distance_km=312.8,
                duration_mins=240,
                present_location=None
            )
        ]
        
        for parcel in demo_parcels:
            db.add(parcel)
        
        db.commit()
        print("✅ Demo parcels created successfully")
        
        print("\n🎉 Database initialization completed!")
        print("\nDemo login credentials:")
        print("👨‍💼 Admin: admin@deliveroo.com / admin123")
        print("👤 User: user@deliveroo.com / user123") 
        print("🧪 Test: test@deliveroo.com / test123")
        
    except Exception as e:
        print(f"❌ Error during database initialization: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    init_database()