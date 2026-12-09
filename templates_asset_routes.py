from flask import send_from_directory

@app.route('/templates/<path:filename>')
def serve_template_asset(filename):
    return send_from_directory(TEMPLATES_DIR, filename)
