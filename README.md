# PRODIGY_GA_02
Generating images from text prompts using Stable Diffusion - Prodigy InfoTech GenAI Internship Task 2
# Image Generation with Pre-trained Models

## Prodigy InfoTech – Generative AI Internship | Task 2

### Task Description
Utilize pre-trained generative models like DALL-E-mini or Stable Diffusion to create images from text prompts.

### Overview
This project uses the Hugging Face `diffusers` library to load a pre-trained Stable Diffusion model and generate images directly from natural language text prompts.

### Tech Stack
- Python 3.8+
- PyTorch
- Hugging Face Diffusers
- Stable Diffusion v1.5

### Project Structure
### Installation
```bash
git clone https://github.com/your-username/Image-Generation-with-Pretrained-Models.git
cd Image-Generation-with-Pretrained-Models
pip install -r requirements.txt
from image_generation import generate_image
generate_image("a cat astronaut floating in space, oil painting style")
