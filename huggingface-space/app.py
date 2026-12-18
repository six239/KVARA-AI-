import os
import tempfile

import spaces
import gradio as gr
import torch
from diffusers import AutoencoderKLWan, WanPipeline
from diffusers.utils import export_to_video

MODEL_ID = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers"

# Load the model when the Space starts. ZeroGPU virtualizes CUDA at startup.
vae = AutoencoderKLWan.from_pretrained(
    MODEL_ID,
    subfolder="vae",
    torch_dtype=torch.float32,
)
pipe = WanPipeline.from_pretrained(
    MODEL_ID,
    vae=vae,
    torch_dtype=torch.bfloat16,
)
pipe.to("cuda")


@spaces.GPU(duration=240)
def generate_video(prompt: str, seed: int):
    prompt = (prompt or "").strip()
    if not prompt:
        raise gr.Error("Enter a description for your video.")

    generator = torch.Generator(device="cuda").manual_seed(int(seed))

    result = pipe(
        prompt=prompt,
        negative_prompt=(
            "blurry, low quality, distorted, flickering, subtitles, watermark, "
            "static image, malformed objects"
        ),
        height=480,
        width=832,
        num_frames=41,
        num_inference_steps=20,
        guidance_scale=5.0,
        generator=generator,
    )

    frames = result.frames[0]
    handle, output_path = tempfile.mkstemp(suffix=".mp4")
    os.close(handle)
    export_to_video(frames, output_path, fps=16)
    return output_path


with gr.Blocks(theme=gr.themes.Soft(primary_hue="violet")) as demo:
    gr.Markdown(
        "# 🎬 KVARA Video Generator\n"
        "Create a short video from a text prompt using Wan 2.1. "
        "Generation may take several minutes and uses your Hugging Face ZeroGPU quota."
    )

    prompt = gr.Textbox(
        label="Describe your video",
        placeholder="A cinematic shot of a small boat crossing a calm lake at sunrise...",
        lines=4,
        max_lines=6,
    )
    seed = gr.Number(label="Seed", value=42, precision=0)
    generate = gr.Button("Generate video", variant="primary")
    output = gr.Video(label="Your generated video")

    generate.click(
        fn=generate_video,
        inputs=[prompt, seed],
        outputs=output,
    )

    gr.Markdown(
        "Free ZeroGPU access has daily limits and queues. "
        "No paid GPU fallback is configured."
    )

demo.queue(max_size=2).launch()
