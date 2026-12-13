
import gradio as gr
import numpy as np
import matplotlib.pyplot as plt
from datetime import date
from sklearn.ensemble import RandomForestRegressor

# =====================================
# 1. GENERATE DEMO TRAINING DATA
# =====================================

np.random.seed(42)

n = 12000

hour = np.random.randint(0, 24, n)
day = np.random.randint(1, 29, n)
month = np.random.randint(1, 13, n)
day_of_week = np.random.randint(0, 7, n)

temperature = np.random.uniform(5, 45, n)
previous_usage = np.random.uniform(5, 60, n)
usage_2 = np.random.uniform(5, 60, n)
usage_3 = np.random.uniform(5, 60, n)

# Generate illustrative energy consumption
daily_pattern = (
    8
    + 5 * np.sin((hour - 7) * np.pi / 12)
    + 4 * np.exp(-((hour - 19) ** 2) / 20)
)

energy = (
    0.35 * previous_usage
    + 0.20 * usage_2
    + 0.10 * usage_3
    + daily_pattern
    + 0.25 * temperature
    + 2 * np.sin(month * np.pi / 6)
    + np.random.normal(0, 2, n)
)

energy = np.maximum(energy, 0)

X = np.column_stack([
    hour,
    day,
    month,
    day_of_week,
    temperature,
    previous_usage,
    usage_2,
    usage_3
])

# =====================================
# 2. TRAIN MACHINE LEARNING MODEL
# =====================================

model = RandomForestRegressor(
    n_estimators=100,
    max_depth=12,
    random_state=42
)

model.fit(X, energy)

print("Energy prediction model trained successfully!")


# =====================================
# 3. PREDICTION FUNCTION
# =====================================

def predict_dashboard(
    hour,
    day,
    month,
    year,
    temperature,
    previous_usage,
    usage_2,
    usage_3
):

    try:
        # Validate date
        selected_date = date(
            int(year),
            int(month),
            int(day)
        )

        weekday = selected_date.weekday()

        # Prepare input
        input_data = np.array([[
            hour,
            day,
            month,
            weekday,
            temperature,
            previous_usage,
            usage_2,
            usage_3
        ]])

        # Predict energy
        prediction = model.predict(input_data)[0]

        energy = max(0, float(prediction))

        # Electricity cost
        rate = 8
        cost = energy * rate

        # =================================
        # 4. CREATE CHART
        # =================================

        fig, ax = plt.subplots(figsize=(7, 4))

        labels = [
            "Previous Usage",
            "Predicted Usage"
        ]

        values = [
            previous_usage,
            energy
        ]

        bars = ax.bar(
            labels,
            values,
            width=0.5
        )

        ax.set_title(
            "Energy Consumption Analysis",
            fontsize=14
        )

        ax.set_ylabel("Energy (kWh)")
        ax.grid(axis="y", alpha=0.3)

        for bar in bars:
            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{height:.2f}",
                ha="center",
                va="bottom"
            )

        fig.tight_layout()

        # =================================
        # 5. RETURN RESULTS
        # =================================

        return (
            f"{energy:.2f} kWh",
            f"₹{cost:.2f}",
            selected_date.strftime("%A"),
            fig
        )

    except ValueError:
        raise gr.Error("Please enter a valid date.")

    except Exception as e:
        raise gr.Error(f"Prediction failed: {str(e)}")


# =====================================
# 6. GRADIO DASHBOARD
# =====================================

with gr.Blocks(
    theme=gr.themes.Soft(),
    title="AI Energy Prediction Dashboard"
) as demo:

    gr.Markdown("""
    # ⚡ AI Energy Consumption Prediction

    ### Smart Energy Monitoring Using Machine Learning

    Predict your electricity consumption and estimate your electricity bill.
    """)

    with gr.Row():

        # INPUT SECTION
        with gr.Column():

            gr.Markdown("### 📊 Enter Energy Details")

            hour = gr.Slider(
                0, 23,
                value=12,
                step=1,
                label="Hour of Day"
            )

            with gr.Row():

                day = gr.Slider(
                    1, 31,
                    value=15,
                    step=1,
                    label="Day"
                )

                month = gr.Slider(
                    1, 12,
                    value=6,
                    step=1,
                    label="Month"
                )

            year = gr.Slider(
                2024, 2035,
                value=2026,
                step=1,
                label="Year"
            )

            temperature = gr.Slider(
                0, 45,
                value=25,
                step=0.5,
                label="Temperature (°C)"
            )

            gr.Markdown("### Previous Energy Consumption")

            previous_usage = gr.Slider(
                0, 100,
                value=20,
                label="Previous Usage (kWh)"
            )

            usage_2 = gr.Slider(
                0, 100,
                value=18,
                label="Usage 2 Intervals Ago (kWh)"
            )

            usage_3 = gr.Slider(
                0, 100,
                value=16,
                label="Usage 3 Intervals Ago (kWh)"
            )

            predict_btn = gr.Button(
                "⚡ Predict Energy Consumption",
                variant="primary"
            )

        # OUTPUT SECTION
        with gr.Column():

            gr.Markdown("### 📈 Prediction Results")

            energy_output = gr.Textbox(
                label="Predicted Energy Consumption",
                interactive=False
            )

            cost_output = gr.Textbox(
                label="Estimated Electricity Cost",
                interactive=False
            )

            weekday_output = gr.Textbox(
                label="Day of the Week",
                interactive=False
            )

            chart_output = gr.Plot(
                label="Energy Usage Comparison"
            )

    gr.Markdown("""
    ---
    **Technology:** Python | Gradio | NumPy | Scikit-learn | Matplotlib

    **Model:** Random Forest Regressor

    **Electricity Rate:** ₹8 per kWh
    """)

    predict_btn.click(
        fn=predict_dashboard,
        inputs=[
            hour,
            day,
            month,
            year,
            temperature,
            previous_usage,
            usage_2,
            usage_3
        ],
        outputs=[
            energy_output,
            cost_output,
            weekday_output,
            chart_output
        ]
    )


# =====================================
# 7. LAUNCH APPLICATION
# =====================================

if __name__ == "__main__":
  demo.launch(
    share=True,
    debug=True,
    prevent_thread_lock=True
)


