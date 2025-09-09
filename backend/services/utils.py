def parse_script(script):
    """A simple script parser that splits the script by newlines."""
    return [scene.strip() for scene in script.split('\n') if scene.strip()]
