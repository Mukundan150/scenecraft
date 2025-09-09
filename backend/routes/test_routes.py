from flask import request, jsonify
from services.ai_generation import generate_ai_image, get_ai_providers_status

def register_test_routes(app):
    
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
        return jsonify(get_ai_providers_status())
