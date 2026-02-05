# Deliveroo - Technical Documentation

## Application Overview

Deliveroo is a full-stack courier service platform that enables users to create parcel delivery orders and allows administrators to manage the entire delivery process. Built with modern web technologies, it follows a microservices-inspired architecture with clear separation between frontend and backend concerns.

### Core Business Logic
- **Users** create parcel delivery orders with pickup/destination addresses
- **System** calculates quotes based on distance and weight
- **Admins** manage parcel status and location updates
- **Real-time notifications** keep users informed of delivery progress

## Architecture Overview

```
┌─────────────────┐    HTTP/REST API    ┌─────────────────┐
│   React Frontend │ ◄─────────────────► │  FastAPI Backend │
│   (Port 3000)    │                     │   (Port 8000)    │
└─────────────────┘                     └─────────────────┘
                                                   │
                                                   ▼
                                        ┌─────────────────┐
                                        │   PostgreSQL    │
                                        │    Database     │
                                        └─────────────────┘
```

### Technology Stack

**Backend (FastAPI)**
- **FastAPI**: Modern Python web framework with automatic API documentation
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Primary database
- **JWT**: Stateless authentication
- **bcrypt**: Secure password hashing
- **SendGrid**: Email notifications
- **Pydantic**: Data validation and serialization

**Frontend (React)**
- **React 18**: UI framework with hooks
- **TypeScript**: Type safety and better developer experience
- **Material-UI v5**: Component library and design system
- **React Router v6**: Client-side routing
- **Axios**: HTTP client with interceptors
- **Context API**: State management for authentication

## Backend Architecture

### File Structure
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database connection and session management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py          # User model and schema
│   │   └── parcel.py        # Parcel model and schema
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication endpoints
│   │   └── parcels.py       # Parcel management endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication logic
│   │   ├── email.py         # Email notification service
│   │   └── maps.py          # Google Maps integration
│   └── middleware/
│       ├── __init__.py
│       └── security.py      # Security middleware
├── requirements.txt         # Python dependencies
├── init_database.py        # Database initialization script
└── .env.example            # Environment variables template
```

### Core Backend Components

#### 1. main.py - Application Entry Point
```python
# FastAPI application with middleware stack
app = FastAPI(
    title="Deliveroo API",
    description="Courier Service Platform API",
    version="1.0.0"
)

# Security middleware stack
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RateLimitMiddleware)
app.add_middleware(TrustedHostMiddleware)
app.add_middleware(CORSMiddleware)

# Router registration
app.include_router(auth_router, prefix="/auth", tags=["authentication"])
app.include_router(parcels_router, prefix="/parcels", tags=["parcels"])
```

**Purpose**: Configures the FastAPI application with security middleware, CORS settings, and route registration.

#### 2. database.py - Database Configuration
```python
# SQLAlchemy setup with PostgreSQL
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency injection for database sessions
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

**Purpose**: Manages database connections, sessions, and provides dependency injection for database access.

#### 3. models/user.py - User Data Model
```python
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_admin = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to parcels
    parcels = relationship("Parcel", back_populates="user")
```

**Purpose**: Defines user entity with authentication fields, admin role, and relationship to parcels.

#### 4. models/parcel.py - Parcel Data Model
```python
class ParcelStatus(str, Enum):
    PENDING = "pending"
    PICKED_UP = "picked_up"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class Parcel(Base):
    __tablename__ = "parcels"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    pickup_address = Column(String, nullable=False)
    destination_address = Column(String, nullable=False)
    weight_category = Column(String, nullable=False)
    quote_amount = Column(Float, nullable=False)
    status = Column(Enum(ParcelStatus), default=ParcelStatus.PENDING)
    present_location = Column(String)
    distance_km = Column(Float)
    duration_mins = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship to user
    user = relationship("User", back_populates="parcels")
```

**Purpose**: Defines parcel entity with delivery information, status tracking, and user relationship.

#### 5. routers/auth.py - Authentication Endpoints
```python
@router.post("/register", response_model=UserResponse)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    # Hash password with bcrypt
    # Create user in database
    # Return user data (no password)

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Authenticate user credentials
    # Generate JWT token
    # Return access token
```

**Purpose**: Handles user registration and login with secure password hashing and JWT token generation.

#### 6. routers/parcels.py - Parcel Management Endpoints
```python
@router.post("/", response_model=ParcelResponse)
async def create_parcel(parcel: ParcelCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Calculate quote using Google Maps API
    # Create parcel in database
    # Return parcel data

@router.get("/", response_model=List[ParcelResponse])
async def get_user_parcels(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Return user's parcels only

@router.get("/all", response_model=List[ParcelResponse])
async def get_all_parcels(current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    # Admin only: return all parcels

@router.put("/{parcel_id}/admin", response_model=ParcelResponse)
async def update_parcel_admin(parcel_id: int, update: ParcelAdminUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    # Admin only: update parcel status/location
    # Send email notification
```

**Purpose**: Manages parcel CRUD operations with role-based access control and business rule enforcement.

#### 7. services/auth.py - Authentication Service
```python
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_password_hash(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
```

**Purpose**: Provides secure password hashing with bcrypt and JWT token management.

#### 8. services/email.py - Email Notification Service
```python
async def send_parcel_status_email(user_email: str, parcel_id: int, status: str, location: str = None):
    if not SENDGRID_API_KEY:
        print(f"Email notification (console): Parcel {parcel_id} status changed to {status}")
        return
    
    # Send HTML email via SendGrid
    # Include parcel details and status update
```

**Purpose**: Sends email notifications for parcel status changes with fallback to console logging.

#### 9. middleware/security.py - Security Middleware
```python
class SecurityHeadersMiddleware:
    # Adds security headers (X-Content-Type-Options, X-Frame-Options, etc.)

class RateLimitMiddleware:
    # Implements rate limiting per IP address

class TrustedHostMiddleware:
    # Validates Host header against allowed hosts
```

**Purpose**: Implements security best practices with custom middleware for headers, rate limiting, and host validation.

## Frontend Architecture

### File Structure
```
frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── components/
│   │   ├── Layout.tsx          # Main layout wrapper
│   │   ├── Navbar.tsx          # Navigation component
│   │   ├── ProtectedRoute.tsx  # Route protection
│   │   └── MapContainer.tsx    # Google Maps integration
│   ├── contexts/
│   │   └── AuthContext.tsx     # Authentication state management
│   ├── pages/
│   │   ├── Login.tsx           # User login
│   │   ├── Register.tsx        # User registration
│   │   ├── Dashboard.tsx       # User dashboard
│   │   ├── ParcelCreate.tsx    # Create new parcel
│   │   ├── ParcelList.tsx      # List user parcels
│   │   ├── ParcelDetail.tsx    # Parcel details with map
│   │   └── AdminDashboard.tsx  # Admin panel
│   ├── services/
│   │   ├── api.ts              # API client configuration
│   │   └── mockMaps.ts         # Mock Google Maps service
│   ├── utils/
│   │   └── types.ts            # TypeScript type definitions
│   ├── App.tsx                 # Main application component
│   └── index.tsx               # Application entry point
├── package.json                # Dependencies and scripts
└── .env.example               # Environment variables template
```

### Core Frontend Components

#### 1. App.tsx - Application Root
```tsx
function App() {
  return (
    <AuthProvider>
      <Router>
        <Layout>
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            <Route path="/" element={<ProtectedRoute><Dashboard /></ProtectedRoute>} />
            <Route path="/admin" element={<ProtectedRoute adminOnly><AdminDashboard /></ProtectedRoute>} />
            {/* Other protected routes */}
          </Routes>
        </Layout>
      </Router>
    </AuthProvider>
  );
}
```

**Purpose**: Configures routing, authentication context, and layout structure.

#### 2. contexts/AuthContext.tsx - Authentication State Management
```tsx
interface AuthContextType {
  user: User | null;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  loading: boolean;
}

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  // Initialize auth state from localStorage
  // Provide login/logout methods
  // Handle token refresh
};
```

**Purpose**: Manages authentication state across the application without page reloads.

#### 3. services/api.ts - API Client
```tsx
const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://localhost:8000',
});

// Request interceptor to add auth token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor for error handling
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);
```

**Purpose**: Centralized HTTP client with automatic token handling and error management.

#### 4. components/ProtectedRoute.tsx - Route Protection
```tsx
interface ProtectedRouteProps {
  children: React.ReactNode;
  adminOnly?: boolean;
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({ children, adminOnly = false }) => {
  const { user, loading } = useAuth();

  if (loading) return <CircularProgress />;
  if (!user) return <Navigate to="/login" />;
  if (adminOnly && !user.is_admin) return <Navigate to="/" />;

  return <>{children}</>;
};
```

**Purpose**: Implements role-based route protection with loading states.

#### 5. pages/Dashboard.tsx - User Dashboard
```tsx
const Dashboard: React.FC = () => {
  const [parcels, setParcels] = useState<Parcel[]>([]);
  const [stats, setStats] = useState<DashboardStats | null>(null);

  // Memoized calculations for performance
  const dashboardStats = useMemo(() => {
    return {
      totalParcels: parcels.length,
      pendingParcels: parcels.filter(p => p.status === 'pending').length,
      deliveredParcels: parcels.filter(p => p.status === 'delivered').length,
      totalSpent: parcels.reduce((sum, p) => sum + p.quote_amount, 0)
    };
  }, [parcels]);

  // Charts and statistics display
  // Quick actions for creating parcels
  // Recent parcels list
};
```

**Purpose**: Provides user overview with statistics, charts, and quick actions.

#### 6. pages/AdminDashboard.tsx - Admin Panel
```tsx
const AdminDashboard: React.FC = () => {
  const [parcels, setParcels] = useState<Parcel[]>([]);
  const [selectedParcel, setSelectedParcel] = useState<Parcel | null>(null);

  const updateParcelStatus = useCallback(async (parcelId: number, status: string, location?: string) => {
    await api.put(`/parcels/${parcelId}/admin`, { status, present_location: location });
    // Refresh parcels list
    // Show success notification
  }, []);

  // All parcels management
  // Status update interface
  // Location tracking
  // User management
};
```

**Purpose**: Admin interface for managing all parcels with status updates and notifications.

#### 7. components/MapContainer.tsx - Google Maps Integration
```tsx
const MapContainer: React.FC<MapContainerProps> = ({ parcel }) => {
  const [map, setMap] = useState<google.maps.Map | null>(null);
  const [route, setRoute] = useState<RouteInfo | null>(null);

  useEffect(() => {
    if (map && parcel) {
      // Create markers for pickup and destination
      // Calculate and display route
      // Show distance and duration
    }
  }, [map, parcel]);

  // Google Maps with markers and polylines
  // Route information display
  // Interactive map controls
};
```

**Purpose**: Interactive maps with route visualization and delivery tracking.

## User Flow Documentation

### User Side Functionality

#### 1. Registration & Authentication
**Flow**: Register → Email Verification → Login → Dashboard
- Users register with email, full name, and password
- Passwords hashed with bcrypt before storage
- JWT tokens issued for session management
- Automatic redirect based on user role

#### 2. Parcel Creation Process
**Flow**: Dashboard → Create Parcel → Address Input → Quote → Confirmation
```
1. User clicks "Create New Parcel"
2. Multi-step form:
   - Pickup address input
   - Destination address input
   - Weight category selection
3. System calculates quote using Google Maps API
4. User confirms and parcel is created
5. Email notification sent to user
```

#### 3. Parcel Management
**Available Actions**:
- **View Details**: Full parcel information with map
- **Change Destination**: Only when status is not 'delivered'
- **Cancel Parcel**: Only own parcels, only when not 'delivered'
- **Track Status**: Real-time status updates

#### 4. Dashboard Features
- **Statistics Overview**: Total parcels, spending, status breakdown
- **Charts**: Visual representation of delivery data
- **Recent Activity**: Latest parcel updates
- **Quick Actions**: Create parcel, view all parcels

### Admin Side Functionality

#### 1. Admin Authentication
**Flow**: Login with admin credentials → Admin Dashboard
- Admin users automatically redirected to admin panel
- Role-based access control prevents regular users from accessing admin features

#### 2. Parcel Management (Admin)
**Available Actions**:
- **View All Parcels**: System-wide parcel overview
- **Update Status**: Change parcel status (pending → picked_up → in_transit → delivered)
- **Update Location**: Set current parcel location
- **Send Notifications**: Automatic email notifications on updates

#### 3. Admin Dashboard Features
- **All Parcels View**: Comprehensive list with filters
- **Status Management**: Bulk status updates
- **User Management**: View all users and their parcels
- **System Analytics**: Platform performance metrics

## Security Implementation

### Authentication Security
```python
# Password hashing with bcrypt
password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# JWT token with expiration
token = jwt.encode({
    "sub": user.email,
    "exp": datetime.utcnow() + timedelta(minutes=30)
}, SECRET_KEY, algorithm="HS256")
```

### Authorization Security
```python
# Role-based access control
def get_current_admin_user(current_user: User = Depends(get_current_user)):
    if not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    return current_user
```

### API Security
- **CORS**: Configured for specific origins
- **Rate Limiting**: Prevents API abuse
- **Input Validation**: Pydantic schemas validate all inputs
- **SQL Injection Prevention**: SQLAlchemy ORM with parameterized queries

## Database Design

### Entity Relationship Diagram
```
Users (1) ←→ (N) Parcels

Users:
- id (PK)
- email (unique)
- full_name
- hashed_password
- is_admin
- is_active
- created_at

Parcels:
- id (PK)
- user_id (FK → Users.id)
- pickup_address
- destination_address
- weight_category
- quote_amount
- status (enum)
- present_location
- distance_km
- duration_mins
- created_at
- updated_at
```

### Business Rules Implementation
1. **User Ownership**: Users can only access their own parcels
2. **Status Constraints**: Parcels can only be cancelled/modified when not delivered
3. **Admin Privileges**: Only admins can update parcel status and location
4. **Data Integrity**: Foreign key constraints ensure referential integrity

## API Documentation

### Authentication Endpoints
```
POST /auth/register
POST /auth/login
```

### User Parcel Endpoints
```
GET /parcels/          # Get user's parcels
POST /parcels/         # Create new parcel
GET /parcels/{id}      # Get parcel details
PUT /parcels/{id}/destination  # Update destination
PUT /parcels/{id}/cancel       # Cancel parcel
GET /parcels/{id}/route        # Get route info
```

### Admin Endpoints
```
GET /parcels/all       # Get all parcels (admin only)
PUT /parcels/{id}/admin # Update status/location (admin only)
```

## Development & Deployment

### Development Setup
1. **Backend**: Python virtual environment, PostgreSQL database
2. **Frontend**: Node.js environment, React development server
3. **Environment Variables**: Separate .env files for backend/frontend
4. **Database**: Initialization script with demo data

### Production Considerations
- **Security**: Environment-based configuration, production SECRET_KEY
- **Database**: Production PostgreSQL with connection pooling
- **Email**: SendGrid API for production email notifications
- **Maps**: Google Maps API key for production routing
- **Deployment**: Docker containers, reverse proxy, SSL certificates

## Testing Strategy

### Backend Testing
- **Unit Tests**: Individual service functions
- **Integration Tests**: API endpoint testing
- **Database Tests**: Model relationships and constraints

### Frontend Testing
- **Component Tests**: React component rendering
- **Integration Tests**: User flow testing
- **E2E Tests**: Complete user journeys

## Performance Optimizations

### Backend Optimizations
- **Database Indexing**: Indexes on frequently queried fields
- **Connection Pooling**: Efficient database connection management
- **Caching**: Redis for session and frequently accessed data

### Frontend Optimizations
- **Memoization**: useMemo for expensive calculations
- **Code Splitting**: Lazy loading of route components
- **Bundle Optimization**: Tree shaking and minification

## Monitoring & Logging

### Application Monitoring
- **Error Tracking**: Centralized error logging
- **Performance Monitoring**: API response times
- **User Analytics**: Usage patterns and feature adoption

### Security Monitoring
- **Authentication Logs**: Login attempts and failures
- **API Access Logs**: Request patterns and potential abuse
- **Security Headers**: Monitoring for security policy violations

This documentation provides a comprehensive technical overview of the Deliveroo courier service platform, covering all aspects from architecture to deployment considerations.