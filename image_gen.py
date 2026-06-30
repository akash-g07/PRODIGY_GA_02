"""
Generate images from text prompts using a pre-trained Stable Diffusion model.
"""

import torch
from diffusers import StableDiffusionPipeline

MODEL_ID = "runwayml/stable-diffusion-v1-5"

def load_pipeline():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    pipe = StableDiffusionPipeline.from_pretrained(
        MODEL_ID,
        torch_dtype=torch.float16 if device == "cuda" else torch.float32,
    )
    pipe = pipe.to(device)
    return pipe

def generate_image(prompt, output_path="generated_image.png", steps=50, guidance_scale=7.5):
    pipe = load_pipeline()
    image = pipe(
        prompt,
        num_inference_steps=steps,
        guidance_scale=guidance_scale,
    ).images[0]
    image.save(output_path)
    print(f"Image saved to {output_path}")
    return image

if __name__ == "__main__":
    prompt = "a futuristic city skyline at sunset, digital art"
    generate_image(prompt)
