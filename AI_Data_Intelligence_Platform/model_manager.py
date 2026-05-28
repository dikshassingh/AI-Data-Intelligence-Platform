import joblib

# --------------------------------
# Save ML model
# --------------------------------

def save_model(model, filename):

    joblib.dump(
        model,
        filename
    )

# --------------------------------
# Load ML model
# --------------------------------

def load_model(filename):

    model = joblib.load(
        filename
    )

    return model