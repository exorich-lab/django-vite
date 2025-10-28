from django import template
from django.conf import settings
from django.templatetags.static import static
import json
import os

register = template.Library()


@register.simple_tag
def vite_asset(path):
    """
    Returns the appropriate URL for a Vite asset.
    In development, it uses the Vite dev server.
    In production, it uses the static file.
    """
    if settings.DEBUG:
        vite_server = getattr(settings, 'VITE_DEV_SERVER', 'http://localhost:5173')
        return f"{vite_server}/{path}"
    else:
        return static(f"dist/{path}")


@register.simple_tag
def vite_hmr_client():
    """
    Returns the Vite HMR client script tag for development.
    """
    if settings.DEBUG:
        vite_server = getattr(settings, 'VITE_DEV_SERVER', 'http://localhost:5173')
        return f'<script type="module" src="{vite_server}/@vite/client"></script>'
    return ""


@register.simple_tag
def vite_js():
    """
    Returns the main JavaScript file tag.
    """
    if settings.DEBUG:
        return vite_asset('src/main.js')
    else:
        # In production, we need to check if the manifest exists
        manifest_path = os.path.join(settings.STATIC_ROOT, 'dist', '.vite', 'manifest.json')
        if os.path.exists(manifest_path):
            with open(manifest_path, 'r') as f:
                manifest = json.load(f)
                main_js = manifest.get('src/main.js', {}).get('file', 'js/main.js')
                return static(f"dist/{main_js}")
        else:
            return static("dist/js/main.js")


@register.simple_tag
def vite_css():
    """
    Returns the CSS file tag.
    """
    if settings.DEBUG:
        return f'<link rel="stylesheet" href="{vite_asset("src/styles/input.css")}">'
    else:
        # In production, we need to check if the manifest exists
        manifest_path = os.path.join(settings.STATIC_ROOT, 'dist', '.vite', 'manifest.json')
        if os.path.exists(manifest_path):
            with open(manifest_path, 'r') as f:
                manifest = json.load(f)
                css_file = manifest.get('src/styles/input.css', {}).get('file', 'css/styles.css')
                return f'<link rel="stylesheet" href="{static(f"dist/{css_file}")}">'
        else:
            return f'<link rel="stylesheet" href="{static("dist/css/styles.css")}">'


@register.inclusion_tag('vite_assets.html')
def vite_assets():
    """
    Returns all necessary Vite assets (JS, CSS, HMR client).
    """
    return {
        'debug': settings.DEBUG,
        'vite_hmr_client': vite_hmr_client(),
        'vite_js': vite_js(),
        'vite_css': vite_css(),
    }