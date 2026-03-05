from django.http import HttpResponse
import json
from pprint import pformat


def dd(*args):
    """Django equivalent of Laravel's dd() function"""
    output = []
    for arg in args:
        if hasattr(arg, '__dict__'):
            output.append(pformat(vars(arg)))
        elif isinstance(arg, (dict, list)):
            output.append(json.dumps(arg, indent=2, default=str))
        else:
            output.append(str(arg))
    
    html = f"""
    <html>
    <head>
        <style>
            body {{ font-family: monospace; padding: 20px; background: #1e1e1e; color: #d4d4d4; }}
            pre {{ background: #252526; padding: 15px; border-radius: 5px; overflow: auto; }}
        </style>
    </head>
    <body>
        <h2>Debug Output</h2>
        {''.join(f'<pre>{out}</pre>' for out in output)}
    </body>
    </html>
    """
    return HttpResponse(html)
