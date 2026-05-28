from statsmodels.tsa.holtwinters import (
    ExponentialSmoothing
)

# --------------------------------
# Forecast future values
# --------------------------------

def forecast_data(series, steps=5):

    model = ExponentialSmoothing(
        series,
        trend='add'
    )

    fitted_model = model.fit()

    forecast = fitted_model.forecast(
        steps
    )

    return forecast