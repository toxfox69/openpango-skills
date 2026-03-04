import json
import hmac
import hashlib
from skills.github_app import GitHubApp

def test_github_app_initialization():
    app = GitHubApp('secret', 'app-id', 'key')
    assert app.webhook_secret == 'secret'
    assert app.app_id == 'app-id'
    assert app.events_processed == 0

def test_signature_verification():
    app = GitHubApp('my-secret', 'app-id', 'key')
    
    # Create valid signature
    payload = b'{"test": true}'
    sig = 'sha256=' + hmac.new(b'my-secret', payload, hashlib.sha256).hexdigest()
    
    assert app.verify_signature(payload, sig) == True
    assert app.verify_signature(payload, 'sha256=invalid') == False

def test_push_event_handling():
    app = GitHubApp('secret', 'app-id', 'key')
    
    payload = {
        'repository': {'full_name': 'test/repo'},
        'ref': 'refs/heads/main',
        'commits': [{'id': '123'}, {'id': '456'}],
    }
    
    result = app.handle_push(payload)
    assert result['event'] == 'push'
    assert result['repo'] == 'test/repo'
    assert result['commits'] == 2

def test_pr_event_handling():
    app = GitHubApp('secret', 'app-id', 'key')
    
    payload = {
        'action': 'opened',
        'pull_request': {'number': 42},
        'repository': {'full_name': 'test/repo'},
    }
    
    result = app.handle_pull_request(payload)
    assert result['event'] == 'pull_request'
    assert result['pr_number'] == 42
    assert result['action'] == 'opened'

def test_workflow_run_handling():
    app = GitHubApp('secret', 'app-id', 'key')
    
    payload = {
        'action': 'completed',
        'workflow_run': {'name': 'CI', 'conclusion': 'success'},
        'repository': {'full_name': 'test/repo'},
    }
    
    result = app.handle_workflow_run(payload)
    assert result['event'] == 'workflow_run'
    assert result['workflow_name'] == 'CI'
    assert result['conclusion'] == 'success'
