import pandas as pd
import matplotlib.pyplot as plt
from config import REPORT_PATH, CSV_FILE, LOG_DIR
from pathlib import Path
from datetime import datetime


def saveSession(session_data: dict, header: list):
    df = pd.DataFrame([session_data], columns=header)

    if CSV_FILE.exists():
        df.to_csv(CSV_FILE, mode="a", header=False, index=False)
    else:
        df.to_csv(CSV_FILE, header=True, index=False)

    # update history graph every time session data is saved
    genrateHistoryGraph()


def generateSessionGraphs(session_data: dict):
    try:
        REPORT_PATH.mkdir(parents=True, exist_ok=True)
        print("generating graphs...")

        good = session_data.get("Good Time (s)", 0)
        bad = session_data.get("Bad Time (s)", 0)

        plt.figure(figsize=(6, 6))
        plt.pie(
            [good, bad],
            labels=["Good", "Bad"],
            autopct="%1.1f%%",
            startangle=90,
        )
        plt.title("Posture Distribution")
        filename = f"{datetime.now().strftime('%Y%m%d_%H%M')}_pie.png"
        plt.savefig(REPORT_PATH / filename)
        plt.close()

        plt.figure(figsize=(6, 4))
        plt.bar(["Good", "Bad"], [good, bad], color=["green", "red"])
        plt.ylabel("Time (s)")
        plt.title("Posture Time Comparison")
        filename = f"{datetime.now().strftime('%Y%m%d_%H%M')}_bar.png"
        plt.savefig(REPORT_PATH / filename)
        plt.close()

        print("Graphs generated and saved successfully.")

    except Exception as e:
        print(f"Error occurred while generating graphs: {e}")


def genrateHistoryGraph():
    try:
        LOG_DIR.mkdir(parents=True, exist_ok=True)

        if not CSV_FILE.exists():
            return

        df = pd.read_csv(CSV_FILE)
        if len(df) == 0:
            return

        fig = plt.figure(figsize=(14, 10))
        ax1 = plt.subplot(2, 2, 1)

        df["Sessions"] = range(1, len(df) + 1)

        ax1.plot(
            df["Sessions"],
            df["Good Time (s)"],
            marker="o",
            label="Good Time (s)",
            color="green",
            linewidth=2,
        )
        ax1.grid(True)
        ax1.set_xlabel("Sessions")
        ax1.set_ylabel("Good Time (s)")
        ax1.set_title("Posture Monitoring %")

        ax2 = plt.subplot(2, 2, 2)
        ax2.bar(df["Sessions"], df["Alerts"])
        ax2.set_title("Alerts Triggered per Session")
        ax2.set_xlabel("Sessions")
        ax2.set_ylabel("Alerts")

        ax3 = plt.subplot(2, 1, 2)
        width = 0.35
        sessions = df["Sessions"]
        ax3.bar(sessions - width / 2, df["Good Time (s)"], width, label="Good")
        ax3.bar(sessions + width / 2, df["Bad Time (s)"], width, label="Bad")

        ax3.set_title("Good vs Bad Time")
        ax3.set_xlabel("Sessions")
        ax3.set_ylabel("Time (s)")
        ax3.legend()

        fig.suptitle("Posture Monitoring History", fontsize=18, fontweight="bold")
        summary = (
            f"Sessions: {len(df)}    "
            f"Average Good: {df['Good Percentage'].mean():.1f}%    "
            f"Average Bad: {df['Bad Percentage'].mean():.1f}%    "
            f"Total Alerts: {df['Alerts'].sum()}"
        )
        fig.text(0.5, 0.02, summary, ha="center", va="bottom", fontsize=12)
        plt.tight_layout(rect=[0, 0.05, 1, 0.95])
        plt.savefig(LOG_DIR / "HISTORYREPORT.png", dpi=300, bbox_inches="tight")
        plt.close()

    except Exception as e:
        print(f"Error occurred while generating history graph: {e}")
