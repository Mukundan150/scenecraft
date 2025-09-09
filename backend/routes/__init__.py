def register_routes(app):
    """Register all route blueprints"""
    from .storyboard_routes import register_storyboard_routes
    from .export_routes import register_export_routes
    from .test_routes import register_test_routes
    
    register_storyboard_routes(app)
    register_export_routes(app)
    register_test_routes(app)
