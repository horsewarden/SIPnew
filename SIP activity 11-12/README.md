# Quest API

A small FastAPI service that stores quests in memory. Each quest has a `hearts`
value from 1 to 3.

## Run

From the repository root in PowerShell, enter the project folder:

```powershell
Set-Location 'SIP activity 11-12'
python -m pip install -r requirements.txt
python -m uvicorn quest_api:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to try the
endpoints interactively. Use **POST /quests** with `{"hearts": 2}`, then copy
the returned `quest_id` into **GET /quests/{quest_id}**.

## Website

With the API running, open a second PowerShell window and enter the project folder:

```powershell
Set-Location 'SIP activity 11-12'
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) to create and find quests.
The backend URL defaults to `http://127.0.0.1:8000` and can be changed in the
sidebar or with the `QUEST_API_URL` environment variable.

## Endpoints

- `POST /quests` — creates a quest and returns `201` with `success: true` and
  the created quest. Hearts outside 1–3 are rejected with `422`.
- `GET /quests/{quest_id}` — returns the quest, or `404` if its ID is unknown.

Quests are held in memory and are cleared when the server restarts.

## Test

```powershell
Set-Location 'SIP activity 11-12'
python -m unittest test_fastapi
```
