# Artist Event Manager

A clean, scalable Django application for managing artists and their events.

## Features
- **Artist CRUD**: Manage artist profiles.
- **Event CRUD**: Create events and associate multiple artists.
- **Search & Filter**: Search artists by name and filter events by date.
- **REST API**: Full range of API endpoints powered by DRF.
- **Manual Form Handling**: Custom HTML forms with manual validation via Serializers (No `forms.py`).
- **Premium UI**: Styled with Bootstrap 5 and customized CSS.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Setup**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create Superuser (Optional)**:
   ```bash
   python manage.py createsuperuser
   ```

4. **Run Server**:
   ```bash
   python manage.py run_server
   ```

## API Endpoints
- `GET /api/artists/` - List all artists
- `POST /api/artists/` - Create a new artist
- `GET /api/events/` - List all events
- `GET /api/artists/<id>/events/` - List events for a specific artist

## Validation Rules
- **Artist**:
  - Name is required (Min 2 characters).
  - Name cannot be purely numeric.
- **Event**:
  - Name and Date are required.
  - Date cannot be in the past.
  - Prevents duplicate event names on the same date.
