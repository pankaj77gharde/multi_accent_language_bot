import os 
import openai 

# OPENAI_API_KEY = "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"
# os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY
# openai.api_key = OPENAI_API_KEY
# print("env set")


def check_for_openai_keys():
    """Check environment variables for any OpenAI API keys."""
    print("Searching for OpenAI API keys in environment variables...\n")
    
    potential_openai_vars = []
    
    # Look for variables by name or value pattern
    for key, value in os.environ.items():
        # Convert to strings to handle any non-string values
        key_str = str(key).lower()
        value_str = str(value)
        
        # Check for keys that match OpenAI naming patterns
        if ('openai' in key_str and ('key' in key_str or 'api' in key_str)) or 'openai_api_key' in key_str:
            potential_openai_vars.append((key, value_str))
        
        # Check for values that look like OpenAI keys (start with sk-)
        elif value_str.startswith('sk-'):
            potential_openai_vars.append((key, value_str))
    
    # Display results
    if potential_openai_vars:
        print(f"Found {len(potential_openai_vars)} potential OpenAI API keys:")
        for var_name, var_value in potential_openai_vars:
            # Mask the key for security, showing only first 8 chars
            if len(var_value) > 10:
                masked_value = var_value[:8] + '*' * (len(var_value) - 8)
            else:
                masked_value = var_value[:3] + '*' * (len(var_value) - 3)
                
            print(f"  {var_name}: {masked_value}")
    else:
        print("No OpenAI API keys found in environment variables.")
    
    return potential_openai_vars

if __name__ == "__main__":
    check_for_openai_keys()