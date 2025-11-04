from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
import pickle
import pandas as pd
import logging
from model.predict import predict_output, MODEL_VERSION

# import the ml model
model = None
model_load_error = None
# try to capture sklearn version if present
try:
    import sklearn
    sklearn_version = getattr(sklearn, "__version__", "unknown")
except Exception:
    sklearn_version = "not installed"

try:
    with open('model/model.pkl', 'rb') as f:
        model = pickle.load(f)
except ModuleNotFoundError as e:
    logging.exception("Missing module required by the pickled model: %s", e)
    model_load_error = ("Missing module required by the pickled model: " 
                        f"{e}. Install required packages in your venv.")
except AttributeError as e:
    # This typically indicates scikit-learn internal class changed (version mismatch)
    logging.exception("AttributeError while unpickling model: %s", e)
    model_load_error = (
        "Failed to load model.pkl due to incompatible scikit-learn internals (AttributeError). "
        f"Detected sklearn installed in venv: {sklearn_version}. "
        "Most likely the model was pickled with a different scikit-learn version. "
        "Fix options:\n"
        "  1) Install the scikit-learn version used to create the pickle (example):\n"
        "       python -m pip install scikit-learn==1.6.1\n"
        "  2) Or re-create (re-pickle) the model using your current scikit-learn and replace model.pkl.\n"
        "After installing the matching version, restart the server."
    )
except Exception as e:
    logging.exception("Failed to load model.pkl (corrupt or incompatible pickle): %s", e)
    model_load_error = "Failed to load model.pkl (corrupt or incompatible pickle). See server logs."



app = FastAPI()



# pydantic model to validate incoming data

        
@app.get('/')
def home():
    return {"message": "Welcome to the Insurance Premium Prediction API."}

@app.get('/health')
def health_check():
    return {"status": "ok",'model_loaded': model is not None}

@app.post('/predict')
def predict_premium(data: UserInput):
    # If model failed to load, return helpful error instead of crashing
    if model is None:
        return JSONResponse(
            status_code=500,
            content={
                "error": "Model not loaded",
                "details": model_load_error or "Unknown error while loading model.pkl"
            }
        )

    # pass a plain dict to predict_output to avoid double-wrapping into a DataFrame
    input_dict = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    prediction = predict_output(input_dict)

    return JSONResponse(status_code=200, content={'predicted_category': prediction})




