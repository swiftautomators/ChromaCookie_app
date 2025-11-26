# ChromaCookie

## Setup

### Frontend
1. Navigate to `frontend/`
2. Run `npm install`
3. Run `npm run dev`

### Backend
1. Navigate to `backend/`
2. Install requirements: `pip install -r requirements.txt`
3. Run server: `uvicorn main:app --reload`

### Notion Setup
1. Copy `.env.example` to `.env`
2. Fill in `NOTION_KEY` and `NOTION_PAGE_ID`
3. Run `python backend/notion_setup.py` to provision databases.
