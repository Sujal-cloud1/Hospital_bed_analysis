import gradio as gr
import pandas as pd
import matplotlib.pyplot as plt

def analyze_beds(file):
    df = pd.read_csv(file.name)

    mean_occ = df["occupancy_rate"].mean()
    var_occ = df["occupancy_rate"].var()

    fig1, ax1 = plt.subplots()
    ax1.plot(df["occupancy_rate"], color="teal")
    ax1.set_title("Hospital Bed Occupancy Trend")

    fig2, ax2 = plt.subplots()
    ax2.hist(df["occupancy_rate"], bins=10, color="pink", edgecolor="black")
    ax2.set_title("Occupancy Distribution")

    return mean_occ, var_occ, fig1, fig2

with gr.Blocks(theme=gr.themes.Default(primary_hue="pink")) as app:
    gr.Markdown("# 🏥 Hospital Bed Occupancy Analysis")

    file = gr.File(label="Upload Hospital Beds CSV")
    analyze_btn = gr.Button("Analyze")

    mean_box = gr.Number(label="Mean Occupancy (%)")
    var_box = gr.Number(label="Variance")

    trend_plot = gr.Plot()
    dist_plot = gr.Plot()

    analyze_btn.click(
        analyze_beds,
        inputs=file,
        outputs=[mean_box, var_box, trend_plot, dist_plot]
    )

app.launch()
