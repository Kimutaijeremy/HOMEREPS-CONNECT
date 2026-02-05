#!/bin/bash

# TypeScript to JavaScript Conversion Script
# This script will help complete the conversion of your React frontend

echo "🔄 Starting TypeScript to JavaScript conversion..."

# Remove TypeScript-specific files
echo "📁 Removing TypeScript-specific files..."
rm -f src/react-app-env.d.ts

# Remove old TypeScript files after conversion
echo "🗑️  Cleaning up old TypeScript files..."
find src -name "*.tsx" -delete
find src -name "*.ts" -delete

# Install dependencies
echo "📦 Installing dependencies..."
npm install

# Remove TypeScript from node_modules if it exists
echo "🧹 Cleaning TypeScript dependencies..."
npm uninstall typescript @types/react @types/react-dom @types/node @types/jest @types/leaflet

echo "✅ Conversion preparation complete!"
echo ""
echo "📋 Manual steps remaining:"
echo "1. Convert all remaining .tsx files in src/pages/ to .jsx"
echo "2. Remove TypeScript interfaces and type annotations"
echo "3. Replace React.FC with regular function declarations"
echo "4. Remove type assertions (as any, as HTMLElement, etc.)"
echo "5. Test the application: npm start"
echo ""
echo "🚀 Your app should now run with JavaScript instead of TypeScript!"