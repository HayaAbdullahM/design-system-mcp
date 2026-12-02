import json
import math
import os
import re
from pathlib import Path

def load_tokens(path):
    """Load a trusted, operator-selected JSON file at startup."""
    with Path(path).open(encoding='utf-8') as source:
        data = json.load(source)
    if not isinstance(data, dict) or set(data) != {'colors', 'spacing', 'typography'}:
        raise ValueError('Expected colors, spacing and typography categories')
    for category, values in data.items():
        if not isinstance(values, dict) or not values:
            raise ValueError(f'{category} must be a nonempty object')
        for name, value in values.items():
            if not isinstance(name, str) or not name.strip():
                raise ValueError('Invalid token name')
            if category == 'colors':
                if not isinstance(value, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
                    raise ValueError(f'Invalid hex color: {name}')
            elif type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                raise ValueError(f'Invalid numeric token: {name}')
    return data

TOKENS = {'colors': {'primary': '#7C3AED', 'surface': '#FFFFFF', 'text': '#171717'}, 'spacing': {'sm': 8, 'md': 16, 'lg': 24}, 'typography': {'body': 16, 'heading': 24}}
if os.environ.get('DESIGN_TOKENS_FILE'):
    TOKENS = load_tokens(os.environ['DESIGN_TOKENS_FILE'])

COMPONENTS = {'button': ['primary', 'secondary'], 'input': ['default', 'error'], 'card': ['default']}

def get_design_tokens(category: str = 'all') -> dict:
    if category == 'all': return TOKENS
    if category not in TOKENS: raise ValueError('Unknown category')
    return TOKENS[category]

def get_components() -> dict:
    return COMPONENTS

def validate_design(component: str, variant: str, color_token: str, spacing_token: str) -> dict:
    errors = []
    if component not in COMPONENTS: errors.append('Unknown component')
    elif variant not in COMPONENTS[component]: errors.append('Unsupported variant')
    if color_token not in TOKENS['colors']: errors.append('Unknown color token')
    if spacing_token not in TOKENS['spacing']: errors.append('Unknown spacing token')
    return {'valid': not errors, 'errors': errors}


def check_contrast(foreground: str, background: str) -> dict:
    """Check WCAG contrast between two registered color tokens."""
    colors = TOKENS['colors']
    def luminance(name):
        if name not in colors:
            raise ValueError('Unknown color token: ' + name)
        value = colors[name].lstrip('#')
        channels = [int(value[i:i+2], 16) / 255 for i in (0, 2, 4)]
        linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return sum(c * w for c, w in zip(linear, (0.2126, 0.7152, 0.0722)))
    a, b = sorted([luminance(foreground), luminance(background)])
    ratio = (b + 0.05) / (a + 0.05)
    return {'ratio': round(ratio, 2), 'aa_normal': ratio >= 4.5, 'aa_large': ratio >= 3, 'aaa_normal': ratio >= 7}

def suggest_spacing(pixels: float) -> dict:
    """Find the closest registered spacing token for a nonnegative size."""
    import math
    if not math.isfinite(pixels) or pixels < 0:
        raise ValueError('Expected a finite nonnegative size')
    name, value = min(TOKENS['spacing'].items(), key=lambda pair: abs(pair[1] - pixels))
    return {'token': name, 'pixels': value, 'difference': abs(value - pixels)}
