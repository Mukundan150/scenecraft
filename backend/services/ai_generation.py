import os
import base64
import requests
import time
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import openai
from huggingface_hub import InferenceClient

# API Keys
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
STABILITY_API_KEY = os.getenv('STABILITY_API_KEY')
HUGGINGFACE_API_KEY = os.getenv('HF_TOKEN')
REPLICATE_API_TOKEN = os.getenv('REPLICATE_API_TOKEN')

def generate_image_openai_dalle(prompt, style="vivid"):
    """Generate image using OpenAI DALL-E 3 API"""
    try:
        if not OPENAI_API_KEY:
            raise ValueError("OpenAI API key not found")
        
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        # Enhance prompt for storyboard style
        enhanced_prompt = f"Storyboard panel illustration: {prompt}. Cinematic style, professional storyboard sketch, black and white with selective color highlights."
        
        response = client.images.generate(
            model="dall-e-3",
            prompt=enhanced_prompt,
            size="1024x1024",
            quality="standard",
            style=style,
            n=1
        )
        
        image_url = response.data[0].url
        
        # Download and convert to base64
        img_response = requests.get(image_url)
        if img_response.status_code == 200:
            return base64.b64encode(img_response.content).decode('utf-8')
        else:
            raise Exception("Failed to download generated image")
            
    except Exception as e:
        print(f"DALL-E Error: {e}")
        return None

def generate_image_stability_ai(prompt):
    """Generate image using Stability AI API"""
    try:
        if not STABILITY_API_KEY:
            raise ValueError("Stability AI API key not found")
        
        url = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"
        
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {STABILITY_API_KEY}",
        }
        
        # Enhanced prompt for storyboard
        enhanced_prompt = f"Professional storyboard illustration, {prompt}, cinematic framing, sketch style, high contrast, detailed composition"
        
        body = {
            "steps": 40,
            "width": 1024,
            "height": 1024,
            "seed": 0,
            "cfg_scale": 5,
            "samples": 1,
            "text_prompts": [
                {
                    "text": enhanced_prompt,
                    "weight": 1
                },
                {
                    "text": "blurry, bad quality, distorted",
                    "weight": -1
                }
            ],
        }
        
        response = requests.post(url, headers=headers, json=body)
        
        if response.status_code == 200:
            data = response.json()
            return data["artifacts"][0]["base64"]
        else:
            raise Exception(f"Stability AI API error: {response.status_code}")
            
    except Exception as e:
        print(f"Stability AI Error: {e}")
        return None

def generate_image_huggingface(prompt, model="ByteDance/SDXL-Lightning"):
    """Generate image using Hugging Face Inference API with InferenceClient"""
    try:
        if not HUGGINGFACE_API_KEY:
            raise ValueError("Hugging Face API key not found")
        
        # Initialize Hugging Face client with fal-ai provider
        client = InferenceClient(
            provider="fal-ai",
            api_key=HUGGINGFACE_API_KEY,
        )
        
        # Enhanced prompt for storyboard style
        enhanced_prompt = f"storyboard panel, {prompt}, professional illustration, cinematic composition, detailed sketch style"
        
        # Generate image using text_to_image
        image = client.text_to_image(
            enhanced_prompt,
            model=model,
        )
        
        # Convert PIL Image to base64
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode('utf-8')
            
    except Exception as e:
        print(f"Hugging Face Error: {e}")
        # Fallback to the old API method if InferenceClient fails
        try:
            API_URL = f"https://api-inference.huggingface.co/models/{model}"
            headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}
            
            enhanced_prompt = f"storyboard panel, {prompt}, professional illustration, cinematic composition, detailed sketch style"
            
            payload = {
                "inputs": enhanced_prompt,
                "parameters": {
                    "num_inference_steps": 30,
                    "guidance_scale": 7.5
                }
            }
            
            response = requests.post(API_URL, headers=headers, json=payload)
            
            if response.status_code == 200:
                return base64.b64encode(response.content).decode('utf-8')
            else:
                raise Exception(f"Hugging Face API error: {response.status_code}")
                
        except Exception as fallback_error:
            print(f"Hugging Face Fallback Error: {fallback_error}")
            return None

def generate_image_replicate(prompt):
    """Generate image using Replicate API"""
    try:
        if not REPLICATE_API_TOKEN:
            raise ValueError("Replicate API token not found")
        
        url = "https://api.replicate.com/v1/predictions"
        headers = {
            "Authorization": f"Token {REPLICATE_API_TOKEN}",
            "Content-Type": "application/json"
        }
        
        # Enhanced prompt
        enhanced_prompt = f"professional storyboard illustration: {prompt}, cinematic style, detailed sketch, high quality composition"
        
        data = {
            "version": "ac732df83cea7fff18b8472768c88ad041fa750ff7682a21affe81863cbe77e93",  # SDXL model
            "input": {
                "prompt": enhanced_prompt,
                "width": 1024,
                "height": 1024,
                "num_inference_steps": 30,
                "guidance_scale": 7.5
            }
        }
        
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code == 201:
            prediction_url = response.json()["urls"]["get"]
            
            # Poll for completion
            for _ in range(30):  # Wait up to 5 minutes
                time.sleep(10)
                result = requests.get(prediction_url, headers=headers)
                
                if result.status_code == 200:
                    result_data = result.json()
                    if result_data["status"] == "succeeded":
                        image_url = result_data["output"][0]
                        img_response = requests.get(image_url)
                        if img_response.status_code == 200:
                            return base64.b64encode(img_response.content).decode('utf-8')
                    elif result_data["status"] == "failed":
                        raise Exception("Replicate prediction failed")
                        
        raise Exception("Replicate API timeout or error")
        
    except Exception as e:
        print(f"Replicate Error: {e}")
        return None

def generate_ai_image(prompt, provider="auto"):
    """
    Main AI image generation function with fallback options
    
    Args:
        prompt: Text description for image generation
        provider: "openai", "stability", "huggingface", "replicate", or "auto"
    """
    
    # Priority order for auto mode (prioritizing Hugging Face since we have a token)
    providers = {
        "huggingface": generate_image_huggingface,  # First choice - we have your token
        "openai": generate_image_openai_dalle,
        "stability": generate_image_stability_ai,
        "replicate": generate_image_replicate
    }
    
    if provider != "auto" and provider in providers:
        # Use specific provider
        result = providers[provider](prompt)
        if result:
            return result
    else:
        # Auto mode: try providers in order until one works
        for provider_name, provider_func in providers.items():
            print(f"Trying {provider_name}...")
            result = provider_func(prompt)
            if result:
                print(f"Successfully generated image using {provider_name}")
                return result
            print(f"{provider_name} failed, trying next...")
    
    # If all AI providers fail, return placeholder
    print("All AI providers failed, using placeholder")
    return generate_placeholder_image(prompt)

def generate_placeholder_image(text):
    """Generates a placeholder image with the given text."""
    img = Image.new('RGB', (512, 512), color=(73, 109, 137))
    d = ImageDraw.Draw(img)
    font = ImageFont.load_default()  # Use the default font to avoid errors
    d.text((10, 256), text, fill=(255, 255, 0), font=font)

    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode('utf-8')

def get_ai_providers_status():
    """Returns available AI providers and their status"""
    providers_status = {
        "openai": {
            "name": "OpenAI DALL-E 3",
            "available": bool(OPENAI_API_KEY),
            "cost": "High quality, ~$0.04 per image",
            "speed": "Fast (10-30 seconds)"
        },
        "stability": {
            "name": "Stability AI",
            "available": bool(STABILITY_API_KEY),
            "cost": "Medium cost, ~$0.02 per image",
            "speed": "Medium (20-60 seconds)"
        },
        "huggingface": {
            "name": "Hugging Face",
            "available": bool(HUGGINGFACE_API_KEY),
            "cost": "Free tier available",
            "speed": "Slower (30-120 seconds)"
        },
        "replicate": {
            "name": "Replicate",
            "available": bool(REPLICATE_API_TOKEN),
            "cost": "Pay per use, ~$0.01 per image",
            "speed": "Medium (30-90 seconds)"
        }
    }
    
    return {
        "providers": providers_status,
        "recommendation": "OpenAI for best quality, Hugging Face for free testing"
    }
