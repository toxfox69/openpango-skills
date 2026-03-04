import json
import hmac
import hashlib
from typing import Optional, Dict, Any
from datetime import datetime

class GitHubApp:
    """GitHub App for receiving and processing CI/CD webhook events."""
    
    def __init__(self, webhook_secret: str, app_id: str, private_key: str):
        self.webhook_secret = webhook_secret
        self.app_id = app_id
        self.private_key = private_key
        self.events_processed = 0
    
    def verify_signature(self, payload: bytes, signature: str) -> bool:
        """Verify GitHub webhook signature."""
        expected = 'sha256=' + hmac.new(
            self.webhook_secret.encode(),
            payload,
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(expected, signature)
    
    def handle_webhook(self, payload: Dict[str, Any], event_type: str) -> Dict[str, Any]:
        """Process GitHub webhook event."""
        self.events_processed += 1
        
        handlers = {
            'push': self.handle_push,
            'pull_request': self.handle_pull_request,
            'workflow_run': self.handle_workflow_run,
            'check_suite': self.handle_check_suite,
        }
        
        handler = handlers.get(event_type)
        if handler:
            return handler(payload)
        
        return {
            'status': 'unsupported',
            'event_type': event_type,
            'timestamp': datetime.utcnow().isoformat(),
        }
    
    def handle_push(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Handle push event."""
        return {
            'status': 'processed',
            'event': 'push',
            'repo': payload.get('repository', {}).get('full_name'),
            'branch': payload.get('ref'),
            'commits': len(payload.get('commits', [])),
            'timestamp': datetime.utcnow().isoformat(),
        }
    
    def handle_pull_request(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Handle pull request event."""
        pr = payload.get('pull_request', {})
        return {
            'status': 'processed',
            'event': 'pull_request',
            'action': payload.get('action'),
            'pr_number': pr.get('number'),
            'repo': payload.get('repository', {}).get('full_name'),
            'timestamp': datetime.utcnow().isoformat(),
        }
    
    def handle_workflow_run(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Handle workflow run event."""
        workflow = payload.get('workflow_run', {})
        return {
            'status': 'processed',
            'event': 'workflow_run',
            'action': payload.get('action'),
            'workflow_name': workflow.get('name'),
            'conclusion': workflow.get('conclusion'),
            'repo': payload.get('repository', {}).get('full_name'),
            'timestamp': datetime.utcnow().isoformat(),
        }
    
    def handle_check_suite(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Handle check suite event."""
        suite = payload.get('check_suite', {})
        return {
            'status': 'processed',
            'event': 'check_suite',
            'action': payload.get('action'),
            'conclusion': suite.get('conclusion'),
            'repo': payload.get('repository', {}).get('full_name'),
            'timestamp': datetime.utcnow().isoformat(),
        }
