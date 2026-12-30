
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import imageio.v2 as imageio
import tempfile
import os

st.set_page_config(
    page_title="ANIMAZ AI STUDIO",
    page_icon="🌋",
    layout="wide"
)

st.title("🎬 ANIMAZ AI STUDIO")
st.subheader("Free Educational Animation Studio")
st.write("Create educational animations without API keys.")

topic = st.selectbox(
    "Select Educational Topic",
    [
        "Volcano Eruption",
        "Solar System",
        "Water Cycle"
    ]
)

duration = st.slider("Video Duration (seconds)", 3, 10, 5)

st.info("Choose a topic and generate your educational animation.")

def volcano_video(path, duration):
    fps = 15
    total = fps * duration

    writer = imageio.get_writer(
        path,
        fps=fps,
        codec="libx264",
        quality=8
    )

    for frame in range(total):
        t = frame / fps

        fig, ax = plt.subplots(figsize=(8, 6))
        ax.set_xlim(-5, 5)
        ax.set_ylim(-1, 6)
        ax.set_facecolor("#101b36")
        fig.patch.set_facecolor("#101b36")

        # Volcano mountain
        x = np.linspace(-5, 5, 300)
        y = 0.35 + 2.8 * np.exp(-(x / 1.7)**2)

        ax.fill_between(
            x, -1, y,
            color="#59463d"
        )

        # Volcano crater
        ax.plot(
            [-0.65, 0, 0.65],
            [2.6, 2.35, 2.6],
            color="orange",
            linewidth=5
        )

        # Eruption particles
        rng = np.random.default_rng(frame)

        for i in range(35):
            px = rng.uniform(-0.5, 0.5)
            py = 2.5 + ((t * 2 + i * 0.17) % 3.2)

            ax.scatter(
                px, py,
                color="orange",
                s=rng.uniform(8, 35)
            )

        # Smoke cloud
        smoke_height = 3.1 + 0.3 * np.sin(t * 3)

        for i in range(12):
            sx = np.sin(t * 2 + i) * 0.55
            sy = smoke_height + i * 0.13

            ax.scatter(
                sx, sy,
                color="#9ba4b4",
                alpha=0.5,
                s=250
            )

        ax.text(
            0, 5.5,
            "VOLCANO ERUPTION",
            color="white",
            fontsize=17,
            ha="center",
            weight="bold"
        )

        ax.text(
            0, -0.6,
            "Educational Science Animation",
            color="white",
            fontsize=10,
            ha="center"
        )

        ax.axis("off")

        fig.canvas.draw()

        image = np.asarray(
            fig.canvas.buffer_rgba()
        )[:, :, :3].copy()

        writer.append_data(image)
        plt.close(fig)

    writer.close()


if st.button("🚀 Generate Animation", type="primary"):

    if topic == "Volcano Eruption":

        with st.spinner("Creating your animation..."):

            with tempfile.NamedTemporaryFile(
                suffix=".mp4",
                delete=False
            ) as temp:
                video_path = temp.name

            try:
                volcano_video(video_path, duration)

                st.success("Animation created successfully!")

                st.video(video_path)

                with open(video_path, "rb") as video:
                    st.download_button(
                        "⬇️ Download Video",
                        video,
                        file_name="volcano_eruption.mp4",
                        mime="video/mp4"
                    )

            except Exception as e:
                st.error(f"Error: {e}")

            finally:
                if os.path.exists(video_path):
                    os.remove(video_path)

    else:
        st.warning(
            "This topic will be added in the next update!"
        )

st.divider()
st.caption("ANIMAZ AI STUDIO | Free Educational Animation")
