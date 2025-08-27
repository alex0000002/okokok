# Hotel Breakfast Ordering System

A QR code-based breakfast ordering system for hotels. Guests can scan QR codes in their rooms to order breakfast directly.

## Features

- QR code generation for each room
- Multi-language support (English, Greek, Italian, French)
- Room-specific menu with capacity-based ordering limits
- Admin dashboard for staff to view orders
- Mobile-responsive design

## Local Development

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   uvicorn app.main:app --reload
   ```

3. Access the application at http://localhost:8000

## Deployment to Render

1. Push this code to a GitHub repository
2. Go to Render.com and create a new Web Service
3. Connect your GitHub repository
4. Configure the service with:
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables in the "Environment" section:
   - `TZ` = `Europe/Athens`
   - `QR_SECRET` = `your-secret-key-here`
   - `REMEMBER_DAYS` = `30`
   - `CUTOFF_HOUR` = `08:00`
   - `ADMIN_USER` = `admin`
   - `ADMIN_PASS` = `your-admin-password`

## Accessing the System

After deployment, you'll get a URL like `https://your-app-name.onrender.com`

### For Guests:
- Each room has a QR code that can be scanned to order breakfast
- Access the index page to see all QR codes: `https://your-app-name.onrender.com/`

### For Staff:
- Admin dashboard: `https://your-app-name.onrender.com/admin`
- Default credentials: admin / admin123 (change in environment variables)

## How It Works

1. Guests scan QR codes in their rooms
2. They select their language and enter their email
3. They choose their breakfast items for the next day
4. Orders are saved and can be viewed by staff in the admin dashboard
5. Staff can export orders as CSV for kitchen preparation

## Customization

- Update room information in `data/rooms.json`
- Update menu items in `data/menu.json`
- Modify styling in `static/style.css`
- Update templates in `templates/` directory