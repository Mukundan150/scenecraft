import uuid
import time

# In-memory store for storyboards
storyboards = {}

def save_storyboard(script, scenes, ai_provider):
    """Save storyboard to in-memory store"""
    storyboard_id = str(uuid.uuid4())
    storyboards[storyboard_id] = {
        "script": script,
        "scenes": scenes,
        "ai_provider": ai_provider,
        "created_at": time.time()
    }
    return storyboard_id

def get_storyboard(storyboard_id):
    """Get storyboard by ID"""
    return storyboards.get(storyboard_id)

def storyboard_exists(storyboard_id):
    """Check if storyboard exists"""
    return storyboard_id in storyboards
