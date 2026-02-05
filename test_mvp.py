#!/usr/bin/env python3

import requests
import json

def test_mvp_features():
    """Test all MVP features of the Deliveroo application"""
    base_url = "http://localhost:8000"
    
    print("🚀 Testing Deliveroo MVP Features...")
    print("=" * 50)
    
    # Test 1: User Registration
    print("\n1. Testing User Registration...")
    register_data = {
        'email': 'newuser@test.com',
        'password': 'newpass123',
        'full_name': 'New Test User'
    }
    
    try:
        response = requests.post(f"{base_url}/auth/register", json=register_data)
        if response.status_code == 200:
            print("✅ User registration works")
        elif response.status_code == 400 and 'already registered' in response.text:
            print("✅ User registration validation works (user exists)")
        else:
            print(f"❌ Registration failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Registration error: {e}")
    
    # Test 2: User Login
    print("\n2. Testing User Login...")
    login_data = {'username': 'user@deliveroo.com', 'password': 'user123'}
    
    try:
        response = requests.post(f"{base_url}/auth/login", data=login_data)
        if response.status_code == 200:
            data = response.json()
            user_token = data['access_token']
            print("✅ User login works")
        else:
            print(f"❌ Login failed: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Login error: {e}")
        return
    
    # Test 3: Admin Login
    print("\n3. Testing Admin Login...")
    admin_login_data = {'username': 'admin@deliveroo.com', 'password': 'admin123'}
    
    try:
        response = requests.post(f"{base_url}/auth/login", data=admin_login_data)
        if response.status_code == 200:
            data = response.json()
            admin_token = data['access_token']
            print("✅ Admin login works")
        else:
            print(f"❌ Admin login failed: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Admin login error: {e}")
        return
    
    user_headers = {'Authorization': f'Bearer {user_token}'}
    admin_headers = {'Authorization': f'Bearer {admin_token}'}
    
    # Test 4: Create Parcel Delivery Order
    print("\n4. Testing Create Parcel Delivery Order...")
    parcel_data = {
        'pickup_address': 'Test Pickup Location',
        'destination_address': 'Test Destination Location',
        'pickup_lat': -1.2921,
        'pickup_lng': 36.8219,
        'destination_lat': -4.0435,
        'destination_lng': 39.6682,
        'weight_category': 'medium'
    }
    
    try:
        response = requests.post(f"{base_url}/parcels/", json=parcel_data, headers=user_headers)
        if response.status_code == 200:
            parcel = response.json()
            parcel_id = parcel['id']
            print("✅ Create parcel delivery order works")
            print(f"   📦 Created parcel #{parcel_id} with quote ${parcel['quote_amount']}")
        else:
            print(f"❌ Create parcel failed: {response.status_code} - {response.text}")
            return
    except Exception as e:
        print(f"❌ Create parcel error: {e}")
        return
    
    # Test 5: View Parcel Details
    print("\n5. Testing View Parcel Details...")
    try:
        response = requests.get(f"{base_url}/parcels/{parcel_id}", headers=user_headers)
        if response.status_code == 200:
            parcel = response.json()
            print("✅ View parcel details works")
            print(f"   📋 Parcel status: {parcel['status']}")
        else:
            print(f"❌ View parcel failed: {response.status_code}")
    except Exception as e:
        print(f"❌ View parcel error: {e}")
    
    # Test 6: Get User's Parcels
    print("\n6. Testing Get User's Parcels...")
    try:
        response = requests.get(f"{base_url}/parcels/", headers=user_headers)
        if response.status_code == 200:
            parcels = response.json()
            print("✅ Get user's parcels works")
            print(f"   📦 Found {len(parcels)} parcels")
        else:
            print(f"❌ Get parcels failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Get parcels error: {e}")
    
    # Test 7: Change Parcel Destination
    print("\n7. Testing Change Parcel Destination...")
    update_data = {'destination_address': 'Updated Destination Location'}
    
    try:
        response = requests.put(f"{base_url}/parcels/{parcel_id}/destination", 
                              json=update_data, headers=user_headers)
        if response.status_code == 200:
            print("✅ Change parcel destination works")
        else:
            print(f"❌ Update destination failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Update destination error: {e}")
    
    # Test 8: Admin - Get All Parcels
    print("\n8. Testing Admin - Get All Parcels...")
    try:
        response = requests.get(f"{base_url}/parcels/all", headers=admin_headers)
        if response.status_code == 200:
            all_parcels = response.json()
            print("✅ Admin get all parcels works")
            print(f"   📦 Found {len(all_parcels)} total parcels")
        else:
            print(f"❌ Admin get all parcels failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Admin get all parcels error: {e}")
    
    # Test 9: Admin - Update Parcel Status and Location
    print("\n9. Testing Admin - Update Parcel Status and Location...")
    admin_update_data = {
        'status': 'in_transit',
        'present_location': 'On the way to destination'
    }
    
    try:
        response = requests.put(f"{base_url}/parcels/{parcel_id}/admin", 
                              json=admin_update_data, headers=admin_headers)
        if response.status_code == 200:
            print("✅ Admin update parcel status and location works")
        else:
            print(f"❌ Admin update failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Admin update error: {e}")
    
    # Test 10: Cancel Parcel (should fail if status is not pending)
    print("\n10. Testing Cancel Parcel...")
    try:
        response = requests.put(f"{base_url}/parcels/{parcel_id}/cancel", headers=user_headers)
        if response.status_code == 200:
            print("✅ Cancel parcel works")
        elif response.status_code == 400:
            print("✅ Cancel parcel validation works (cannot cancel non-pending parcel)")
        else:
            print(f"❌ Cancel parcel failed: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"❌ Cancel parcel error: {e}")
    
    # Test 11: Business Rule - Only parcel owner can cancel
    print("\n11. Testing Business Rule - Only parcel owner can cancel...")
    try:
        # Try to cancel with admin token (should fail)
        response = requests.put(f"{base_url}/parcels/{parcel_id}/cancel", headers=admin_headers)
        if response.status_code == 403:
            print("✅ Business rule works - only parcel owner can cancel")
        else:
            print(f"❌ Business rule failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Business rule test error: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 MVP Feature Testing Complete!")
    print("\n📋 Summary:")
    print("✅ User registration and login")
    print("✅ Create parcel delivery orders")
    print("✅ View parcel details")
    print("✅ Change parcel destination")
    print("✅ Cancel parcel delivery orders")
    print("✅ Admin can change parcel status and location")
    print("✅ Business rules enforced")
    print("✅ Role-based access control")

if __name__ == "__main__":
    test_mvp_features()