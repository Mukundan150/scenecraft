import os
import io
import uuid
import base64
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pptx import Presentation
from pptx.util import Inches, Pt
import openai
import requests
from dotenv import load_dotenv
from huggingface_hub import InferenceClient
import time
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# API Keys (add these to your .env file)
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
STABILITY_API_KEY = os.getenv('STABILITY_API_KEY')
HUGGINGFACE_API_KEY = os.getenv('HF_TOKEN')  # Using HF_TOKEN as per your provided token
REPLICATE_API_TOKEN = os.getenv('REPLICATE_API_TOKEN')

# In-memory store for storyboards
storyboards = {}

def parse_script(script):
    """A simple script parser that splits the script by newlines."""
    return [scene.strip() for scene in script.split('\n') if scene.strip()]

# AI_SERVICE_URL = "http://localhost:8000/generate_scene"

# ========================================
# AI IMAGE GENERATION FUNCTIONS
# ========================================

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

# def call_ai_service(text):
#     """Calls the AI service to generate an image."""
#     try:
#         response = requests.post(AI_SERVICE_URL, json={'text': text})
#         response.raise_for_status()  # Raise an exception for bad status codes
#         return response.json()['image']
#     except requests.exceptions.RequestException as e:
#         print(f"Error calling AI service: {e}")
#         raise

@app.route('/generate_storyboard', methods=['POST'])
def generate_storyboard():
    """
    Orchestrates the storyboard generation process.
    Expects JSON with 'script' and optional 'ai_provider'.
    Returns a JSON object with the storyboard data and a unique storyboard_id.
    """
    data = request.get_json()
    script = data.get('script')
    ai_provider = data.get('ai_provider', 'auto')  # Default to auto mode
    
    if not script:
        return jsonify({"error": "Missing script"}), 400

    scenes = parse_script(script)
    storyboard_images = []
    
    for i, scene_text in enumerate(scenes):
        try:
            print(f"Generating image {i+1}/{len(scenes)}: {scene_text[:50]}...")
            
            # Try AI generation first
            image_data = generate_ai_image(scene_text, provider=ai_provider)
            
            storyboard_images.append({
                "text": scene_text,
                "image": image_data,
                "scene_number": i + 1
            })
            
        except Exception as e:
            print(f"Error generating scene {i+1}: {e}")
            # Fallback to placeholder if everything fails
            image_data = generate_placeholder_image(scene_text)
            storyboard_images.append({
                "text": scene_text,
                "image": image_data,
                "scene_number": i + 1,
                "error": "AI generation failed, using placeholder"
            })

    storyboard_id = str(uuid.uuid4())
    storyboards[storyboard_id] = {
        "script": script,
        "scenes": storyboard_images,
        "ai_provider": ai_provider,
        "created_at": time.time()
    }

    return jsonify({
        "storyboard_id": storyboard_id,
        "scenes": storyboard_images,
        "total_scenes": len(scenes),
        "ai_provider_used": ai_provider
    })

@app.route('/test_ai', methods=['POST'])
def test_ai_generation():
    """
    Test endpoint for AI image generation
    Expects JSON with 'prompt' and optional 'provider'
    """
    data = request.get_json()
    prompt = data.get('prompt', 'A beautiful sunset over mountains')
    provider = data.get('provider', 'auto')
    
    try:
        image_data = generate_ai_image(prompt, provider=provider)
        return jsonify({
            "success": True,
            "image": image_data,
            "prompt": prompt,
            "provider_used": provider
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "prompt": prompt,
            "provider_attempted": provider
        }), 500

@app.route('/ai_providers', methods=['GET'])
def get_ai_providers():
    """
    Returns available AI providers and their status
    """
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
    
    return jsonify({
        "providers": providers_status,
        "recommendation": "OpenAI for best quality, Hugging Face for free testing"
    })

@app.route('/export_pdf', methods=['GET'])
def export_pdf():
    """
    Exports the storyboard as a PDF file.
    Accepts 'storyboard_id' as a query parameter.
    """
    storyboard_id = request.args.get('storyboard_id')
    if not storyboard_id or storyboard_id not in storyboards:
        return jsonify({"error": "Invalid or missing storyboard_id"}), 400

    data = storyboards[storyboard_id]
    storyboard = data['scenes']
    
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=landscape(letter))

    for panel in storyboard:
        # Decode base64 image
        try:
            img_data = base64.b64decode(panel['image'])
            img = Image.open(io.BytesIO(img_data))
            img_reader = ImageReader(img)
        except Exception:
            img_reader = None

        # Draw image
        if img_reader:
            c.drawImage(img_reader, 50, 250, width=500, height=281, preserveAspectRatio=True, mask='auto')
        # Draw text
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, 200, f"Scene: {panel['text']}")
        c.showPage()

    c.save()
    buffer.seek(0)
    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"storyboard_{storyboard_id}.pdf",
        mimetype='application/pdf'
    )

@app.route('/export_pptx', methods=['GET'])
def export_pptx():
    """
    Exports the storyboard as a PowerPoint file.
    Accepts 'storyboard_id' as a query parameter.
    """
    storyboard_id = request.args.get('storyboard_id')
    if not storyboard_id or storyboard_id not in storyboards:
        return jsonify({"error": "Invalid or missing storyboard_id"}), 400

    data = storyboards[storyboard_id]
    storyboard = data['scenes']

    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    for panel in storyboard:
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank slide
        # Add image
        try:
            img_data = base64.b64decode(panel['image'])
            img_stream = io.BytesIO(img_data)
            slide.shapes.add_picture(img_stream, Inches(1), Inches(1.5), width=Inches(6), height=Inches(3.375))
        except Exception:
            pass
        # Add text
        left = Inches(0.5)
        top = Inches(5)
        width = Inches(12)
        height = Inches(1)
        txBox = slide.shapes.add_textbox(left, top, width, height)
        tf = txBox.text_frame
        tf.text = f"Scene: {panel['text']}"
        for paragraph in tf.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(14)

    buffer = io.BytesIO()
    prs.save(buffer)
    buffer.seek(0)
    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"storyboard_{storyboard_id}.pptx",
        mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation'
    )

@app.route('/storyboard/<storyboard_id>', methods=['GET'])
def get_storyboard(storyboard_id):
    """
    Retrieve a storyboard by ID from the in-memory store
    """
    if storyboard_id in storyboards:
        return jsonify(storyboards[storyboard_id])
    else:
        return jsonify({"error": "Storyboard not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
