# ⚡ AI Energy Consumption Prediction

### Smart Energy Monitoring Using Machine Learning

An interactive Machine Learning project that predicts energy consumption based on time, temperature, and previous energy usage. It also estimates electricity costs and displays a visual comparison through an interactive Gradio dashboard.

## 🌐 Live Demo

🚀 **Try the application here:**

[AI Energy Consumption Prediction – Live Dashboard](https://0afc29a884ac02453c.gradio.live/)

## 📸 Dashboard Preview

<img width="1775" height="836" alt="image" src="https://github.com/user-attachments/assets/1de45094-06e9-45de-99a5-91b63db6ad91" />


## 🚀 Features

- Energy consumption prediction using Machine Learning.
- Interactive Gradio dashboard.
- Temperature-based consumption analysis.
- Previous energy usage inputs.
- Estimated electricity cost in Indian Rupees (₹).
- Energy usage comparison chart.
- Automatic day-of-week calculation.

## 📊 Input Parameters

| Parameter | Description |
|---|---|
| Hour of Day | Selected hour (0–23) |
| Day | Day of the month |
| Month | Selected month |
| Year | Selected year |
| Temperature | Temperature in Celsius |
| Previous Usage | Previous energy consumption |
| Usage 2 Intervals Ago | Earlier energy consumption |
| Usage 3 Intervals Ago | Earlier energy consumption |

## 📈 Outputs

- Predicted Energy Consumption (kWh)
- Estimated Electricity Cost (₹)
- Day of the Week
- Energy Consumption Comparison Chart

**Electricity Cost = Predicted Energy × ₹8**

## 🛠️ Technologies Used

- Python
- Gradio
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Random Forest Regressor
- Machine Learning

## 📂 Project Structure

```text
AI-Energy-Consumption-Prediction/
│
├── energy_prediction.ipynb
├── app.py
├── requirements.txt
├── README.md
│
├── dataset/
│
└── screenshots/
    └── dashboard.png
```

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd AI-Energy-Consumption-Prediction
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python app.py
```

**5. Open the local Gradio URL** displayed in the terminal.

To generate a public sharing link, use:

```python
demo.launch(share=True)
```

## 🎯 Project Objective

The main objective of this project is to demonstrate how Machine Learning can be used for energy consumption prediction and smart energy monitoring. It provides an interactive way to understand electricity usage and estimate energy costs.

## Team

Group project, AI Applications, Semester 1, Chandigarh University.

---

⭐ If you find this project interesting, consider giving this repository a star!
