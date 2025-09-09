from flask import request, jsonify
from services.utils import parse_script
from services.ai_generation import generate_ai_image, generate_placeholder_image
from storyboards_store import save_storyboard, get_storyboard

def register_storyboard_routes(app):
    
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

        storyboard_id = save_storyboard(script, storyboard_images, ai_provider)

        return jsonify({
            "storyboard_id": storyboard_id,
            "scenes": storyboard_images,
            "total_scenes": len(scenes),
            "ai_provider_used": ai_provider
        })

    @app.route('/storyboard/<storyboard_id>', methods=['GET'])
    def get_storyboard_route(storyboard_id):
        """
        Retrieve a storyboard by ID from the in-memory store
        """
        storyboard = get_storyboard(storyboard_id)
        if storyboard:
            return jsonify(storyboard)
        else:
            return jsonify({"error": "Storyboard not found"}), 404
