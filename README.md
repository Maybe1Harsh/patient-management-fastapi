# Insurance Premium Prediction

Small FastAPI service that predicts insurance premium category.

Quick start
1. Create and activate a Python virtualenv:
   - python -m venv myenv
   - myenv\Scripts\activate   (Windows) or source myenv/bin/activate (macOS/Linux)
2. Install dependencies:
   - pip install -r requirements.txt
3. Do NOT commit your model pickle to the repo (it's ignored by .gitignore).
4. Run the service:
   - uvicorn app:app --reload
5. Predict:
   - POST to http://127.0.0.1:8000/predict with JSON body matching schema.UserInput

Pushing to GitHub (example)
- Initialize and commit:
  - git init
  - git add .
  - git commit -m "Initial commit"
- Create repo with GitHub CLI and push:
  - gh repo create my-repo --public --source=. --remote=origin --push
- Or create on github.com and:
  - git remote add origin https://github.com/<USER>/<REPO>.git
  - git branch -M main
  - git push -u origin main

Notes
- Keep large binary model files out of the repo; store them in a model registry or GitHub Releases / cloud storage.
- If you want, I can add a GitHub Actions workflow to run tests or lint on push — tell me if you want that.
