from diffusers import StableDiffusionPipeline
import torch

device = "cuda" if torch.cuda.is_available() else "cpu"

print("Using device:", device)

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16 if device == "cuda" else torch.float32
)

pipe = pipe.to(device)

pipe.enable_attention_slicing()

def generate_image(prompt):

    image = pipe(
        prompt,
        negative_prompt="blurry, ugly, distorted, bad anatomy",
        num_inference_steps=10,
        guidance_scale=7
    ).images[0]

    return image