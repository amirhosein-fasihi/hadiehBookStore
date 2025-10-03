# Overview

This is a Django-based Persian-language e-commerce platform called "Hadieh Shop" (هدیه — meaning "gift" in Persian) designed for selling books online. The application provides a complete bookstore experience with product browsing, shopping cart functionality, order management, and a mock payment system. The interface is fully localized for Persian/Farsi users with right-to-left (RTL) layout support.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Web Framework
- **Django 4.2** - Full-stack MVC framework handling all layers of the application
- Traditional server-side rendered templates with minimal JavaScript
- Session-based cart management (no database persistence for cart items)

## Database Layer
- **SQLite3** - Default embedded database for development
- Django ORM for all data access patterns
- Models organized around e-commerce domain: Books, Authors, Categories, Customers, Orders, OrderItems, Payments
- Many-to-many relationship between Books and Authors
- Foreign key relationships for Category → Books, Customer → Orders/Addresses, Order → OrderItems

## Authentication & Authorization
- Django's built-in authentication system
- Optional User linkage to Customer model (one-to-one relationship)
- Admin panel access control via Django admin
- Customer-facing pages do not enforce authentication (guest checkout supported)

## Frontend Architecture
- Server-side template rendering using Django Template Language
- Base template (`base.html`) with block inheritance pattern
- Fully RTL-aware CSS layout
- Persian language throughout UI (fa-ir locale)
- Responsive grid layout with mobile-first approach
- Minimal dependencies - pure CSS without frameworks

## Session Management
- Django's built-in session framework
- Shopping cart stored in session dictionary with structure: `{book_id: {qty: int, price: int}}`
- Session secret configurable via `SESSION_SECRET` environment variable

## File Storage
- Local file system storage for uploaded media (book covers)
- Media files served from `/media/` during development
- Static files served from `/static/`
- Pillow library for image processing

## Data Import
- Custom Django management command (`import_books`) for bulk CSV imports
- Batch processing (500 records at a time) for performance
- Supports flexible CSV column naming (English and Persian headers)

## URL Routing
- Two-tier URL configuration:
  - Project-level (`hadieh_shop/urls.py`) - admin and app inclusion
  - App-level (`store/urls.py`) - store-specific routes
- Named URL patterns for reverse resolution

## Admin Interface
- Django admin customizations for all models
- Inline editing for OrderItems within Order admin
- Search and filter capabilities on key models
- Read-only fields for immutable order data

# External Dependencies

## Python Packages
- **Django 4.2** - Core web framework
- **Pillow 9.5.0** - Image processing for book cover uploads

## Third-Party Services
- None currently integrated
- Mock payment system in place (no real payment gateway)
- No email service integration
- No external CDN for static assets

## Database
- **SQLite3** - Bundled with Python, no external installation required
- File-based database: `db.sqlite3`

## Deployment Considerations
- Currently configured for development (`DEBUG=True`)
- `ALLOWED_HOSTS=['*']` - needs restriction in production
- Secret key sourced from environment or uses insecure default
- No production-grade web server configured (WSGI/ASGI applications defined but not deployed)

## Localization
- Persian language pack (fa-ir)
- Asia/Tehran timezone
- All user-facing strings in Persian
- RTL text direction throughout