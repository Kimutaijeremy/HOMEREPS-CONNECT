# Deliveroo Security & Deployment Guide

## Security Fixes Applied

### 1. Authentication & Password Security
- ✅ Replaced weak SHA256 hashing with bcrypt
- ✅ Added proper password hashing with salt
- ✅ Implemented secure password verification
- ✅ Added environment variable validation

### 2. API Security
- ✅ Added security headers middleware
- ✅ Implemented rate limiting
- ✅ Added trusted host middleware
- ✅ Configured proper CORS settings
- ✅ Environment-based API documentation access

### 3. Configuration Security
- ✅ Replaced hardcoded URLs with environment variables
- ✅ Added proper error handling for missing env vars
- ✅ Created production configuration template
- ✅ Implemented centralized API client with interceptors

### 4. Frontend Security
- ✅ Centralized API configuration
- ✅ Automatic token management
- ✅ Proper error handling and token refresh
- ✅ Environment-based configuration

## Deployment Checklist

### Backend Security
1. **Environment Variables**
   - [ ] Generate strong SECRET_KEY (minimum 32 characters)
   - [ ] Set secure database credentials
   - [ ] Configure production API keys
   - [ ] Set ENVIRONMENT=production

2. **Database Security**
   - [ ] Use connection pooling
   - [ ] Enable SSL connections
   - [ ] Implement database backups
   - [ ] Set up monitoring

3. **Server Security**
   - [ ] Use HTTPS only
   - [ ] Configure reverse proxy (nginx/Apache)
   - [ ] Set up firewall rules
   - [ ] Enable logging and monitoring

### Frontend Security
1. **Build Configuration**
   - [ ] Set REACT_APP_API_URL to production API
   - [ ] Remove development tools from production build
   - [ ] Enable source map generation for debugging

2. **Hosting Security**
   - [ ] Use HTTPS
   - [ ] Configure security headers
   - [ ] Set up CDN if needed
   - [ ] Enable gzip compression

## Environment Variables

### Required Backend Variables
```bash
DATABASE_URL=postgresql://user:pass@host:port/db
SECRET_KEY=your-secret-key-here
GOOGLE_MAPS_API_KEY=your-api-key
SENDGRID_API_KEY=your-sendgrid-key
FRONTEND_URL=https://your-domain.com
ENVIRONMENT=production
```

### Required Frontend Variables
```bash
REACT_APP_API_URL=https://api.your-domain.com
REACT_APP_GOOGLE_MAPS_API_KEY=your-maps-key
```

## Security Headers Applied

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Content-Security-Policy: default-src 'self'...`
- `Permissions-Policy: geolocation=(), microphone=(), camera=()`

## Rate Limiting

- Default: 100 requests per minute per IP
- Configurable via environment variables
- Returns 429 status with Retry-After header

## Password Security

- Uses bcrypt with automatic salt generation
- Minimum recommended password length: 8 characters
- Passwords are never stored in plain text
- Secure password verification process

## API Security

- JWT tokens with configurable expiration
- Automatic token validation on protected routes
- Proper error handling for authentication failures
- Environment-based configuration

## Monitoring & Logging

Recommended monitoring:
- API response times
- Error rates
- Authentication failures
- Rate limit violations
- Database connection health

## Production Deployment Commands

### Backend
```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.production.template .env.production
# Edit .env.production with actual values

# Run database migrations
alembic upgrade head

# Start application
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Frontend
```bash
# Install dependencies
npm install

# Build for production
npm run build

# Serve static files (example with nginx)
# Copy build/ contents to web server directory
```

## Security Testing

Run these tests before deployment:
1. Test authentication with invalid credentials
2. Verify rate limiting works
3. Check CORS configuration
4. Test environment variable validation
5. Verify HTTPS redirects
6. Test password hashing and verification

## Backup Strategy

1. **Database Backups**
   - Daily automated backups
   - Test restore procedures
   - Store backups securely

2. **Application Backups**
   - Version control (Git)
   - Environment configuration backups
   - SSL certificate backups

## Incident Response

1. Monitor logs for security events
2. Set up alerts for authentication failures
3. Have rollback procedures ready
4. Document incident response procedures
5. Regular security audits

## Updates & Maintenance

- Keep dependencies updated
- Monitor security advisories
- Regular penetration testing
- Code security reviews
- Update SSL certificates before expiration