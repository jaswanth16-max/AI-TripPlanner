# ✈️ AI Travel Planner

An intelligent and user-friendly travel planning web application built with **Python and Django**. It helps users generate personalized travel itineraries using AI, explore destinations, manage trips, and view locations through Google Maps.

## 🌟 Features

- **User Authentication** – Register, log in, and manage your account.
- **AI Trip Generation** – Generate personalized travel plans using AI.
- **Custom Trip Planning** – Choose your destination, budget, travel date, and duration.
- **Daily Itinerary** – View day-by-day travel activities and attractions.
- **Google Maps Integration** – Explore destinations and nearby places.
- **Budget Breakdown** – View estimated travel expenses.
- **My Trips** – Save and manage your travel plans.
- **Edit and Delete Trips** – Update or remove saved trips.
- **Responsive Design** – Access the application on desktop, tablet, and mobile.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Google Gemini API | AI itinerary generation |
| Google Maps Embed API | Maps integration |

## 📁 Project Structure

```text
AITravelPlanner/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── planner/
│   ├── migrations/
│   ├── templates/
│   ├── ai.py
│   ├── models.py
│   ├── forms.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── planner/
│   └── registration/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jaswanth16-max/AI-TripPlanner.git
cd AI-TripPlanner
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory.

Add your own API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
GOOGLE_MAPS_API_KEY=your_google_maps_api_key
```

Never upload your `.env` file to GitHub.

### 6. Run database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open your browser:

**http://127.0.0.1:8000/**

## 🔑 API Configuration

This project uses:

- **Google Gemini API** – For AI-powered travel itinerary generation.
- **Google Maps Embed API** – For displaying destination maps.

Enable the required APIs in Google Cloud Console and configure valid API keys in your `.env` file.

## 🚀 Future Enhancements

- Flight and hotel booking integration.
- Weather forecasts for destinations.
- Real-time travel recommendations.
- More accurate trip cost estimation.
- Downloadable PDF itineraries.
- Multi-language support.

## 👨‍💻 Developer

**Jaswanth**

GitHub: https://github.com/jaswanth16-max

## 📜 License

This project is created for educational and learning purposes.
