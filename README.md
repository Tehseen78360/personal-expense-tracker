# Personal Expense Tracker

A beginner-friendly Streamlit dashboard for recording income and expenses.

## Files
- `app.py` — main Streamlit application (select this as the Main file path during deployment).
- `requirements.txt` — Python dependencies.

## Run locally
1. Open this folder in VS Code.
2. Create and activate a virtual environment (optional but recommended).
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud
1. Upload these files to a GitHub repository.
2. Open https://share.streamlit.io/
3. Choose **Create app** and select your repository and branch.
4. Set **Main file path** to `app.py`.
5. Click **Deploy**.

## Notes
- The app starts with a few sample transactions.
- Add your own entries from the sidebar.
- Entries are kept in the active app session; this demo does not use permanent database storage.
- Currency is displayed as PKR.
