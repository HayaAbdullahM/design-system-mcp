TOKENS = {'colors': {'primary': '#7C3AED', 'surface': '#FFFFFF', 'text': '#171717'}, 'spacing': {'sm': 8, 'md': 16, 'lg': 24}, 'typography': {'body': 16, 'heading': 24}}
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
