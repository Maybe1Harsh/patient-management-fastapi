import pickle
import pandas as pd

with open('model/model.pkl', 'rb') as f:
         model = pickle.load(f)

MODEL_VERSION = "1.0.0" 

class_labels = model.classes_.tolist()

def predict_output(user_input: dict):
    df = pd.DataFrame([user_input])
    prediction_class = model.predict(df)[0]
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    class_probs = dict(zip(class_labels, map(lambda x: round(x, 4), probabilities)))
    return {
           "predicted_class": prediction_class,
           "confidence": round(confidence, 4),
            "class_probabilities": class_probs,
    }