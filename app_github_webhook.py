from flask import Flask, request, jsonify
import os
from skills.github_app import GitHubApp

app = Flask(__name__)

# Initialize GitHub App
github_app = GitHubApp(
    webhook_secret=os.getenv('GITHUB_WEBHOOK_SECRET', 'dev-secret'),
    app_id=os.getenv('GITHUB_APP_ID', ''),
    private_key=os.getenv('GITHUB_PRIVATE_KEY', ''),
)

@app.route('/webhook/github', methods=['POST'])
def github_webhook():
    """GitHub App webhook endpoint."""
    # Verify signature
    signature = request.headers.get('X-Hub-Signature-256', '')
    payload = request.get_data()
    
    if not github_app.verify_signature(payload, signature):
        return jsonify({'error': 'Invalid signature'}), 401
    
    # Parse event
    event_type = request.headers.get('X-GitHub-Event')
    event_data = request.get_json() or {}
    
    # Handle event
    result = github_app.handle_webhook(event_data, event_type)
    
    return jsonify(result), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'events_processed': github_app.events_processed,
    }), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=False)
