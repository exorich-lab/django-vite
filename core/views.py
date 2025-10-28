from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods
import json

def home(request):
    """
    Home page view demonstrating Tailwind CSS v4, HTMX, and Alpine.js integration.
    """
    return render(request, 'core/home.html')

@require_http_methods(["GET"])
def hello_api(request):
    """
    Simple API endpoint for HTMX demonstration.
    Returns a JSON response that HTMX can use to update the DOM.
    """
    messages = [
        "🎉 HTMX is working perfectly!",
        "🚀 Dynamic content loaded without page refresh!",
        "✨ Django + HTMX = Amazing combination!",
        "💡 Modern web development made simple!",
    ]
    
    # Simple cycling through messages
    message_index = int(request.GET.get('index', 0)) % len(messages)
    message = messages[message_index]
    
    if request.headers.get('HX-Request'):
        # HTMX request - return just the HTML fragment
        return HttpResponse(f'''
        <div class="p-4 bg-green-50 border border-green-200 rounded-lg">
            <p class="text-green-800 font-medium">{message}</p>
            <button
                hx-get="/api/hello/?index={message_index + 1}"
                hx-target="#htmx-result"
                hx-swap="innerHTML"
                class="mt-2 btn btn-secondary text-sm">
                Load Another Message
            </button>
        </div>
        ''')
    else:
        # Regular request - return JSON
        return HttpResponse(json.dumps({'message': message}), content_type='application/json')
